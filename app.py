import re

from flask import Flask, flash, redirect, render_template, request, session, url_for
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from werkzeug.security import check_password_hash, generate_password_hash

from config import settings
from database import SyncSession
from models import products_table, users_table

app = Flask(__name__)
app.config.update(
    SECRET_KEY=settings.SECRET_KEY,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)


def get_products(category=None):
    stmt = select(
        products_table.c.id,
        products_table.c.assortiment,
        products_table.c.price,
        products_table.c.image_url,
    )
    if category:
        stmt = stmt.where(products_table.c.category == category)
    stmt = stmt.order_by(products_table.c.id)
    with SyncSession() as db:
        return [dict(row._mapping) for row in db.execute(stmt)]


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    with SyncSession() as db:
        row = db.execute(
            select(users_table).where(users_table.c.id == user_id)
        ).mappings().first()
        if row is None:
            session.clear()
            return None
        return dict(row)


@app.context_processor
def inject_user():
    try:
        return {"logged_user": current_user()}
    except SQLAlchemyError:
        app.logger.exception("Не удалось загрузить текущего пользователя")
        return {"logged_user": None}


@app.route("/")
@app.route("/main")
def main():
    return render_template("main.html")


@app.route("/catalog")
def catalog():
    try:
        products, db_error = get_products(), None
    except SQLAlchemyError:
        app.logger.exception("Не удалось загрузить каталог")
        products, db_error = [], "Не удалось загрузить каталог. Проверьте подключение к БД."
    return render_template("catalog.html", products=products, db_error=db_error)


@app.route("/drinks")
@app.route("/catalog/drinks")
def drinks():
    try:
        products, db_error = get_products("drinks"), None
    except SQLAlchemyError:
        app.logger.exception("Не удалось загрузить напитки")
        products, db_error = [], "Не удалось загрузить раздел."
    return render_template("drinks.html", products=products, db_error=db_error)


@app.route("/ready-made food")
@app.route("/catalog/ready-made food")
def ready_made_food():
    try:
        products, db_error = get_products("ready_made"), None
    except SQLAlchemyError:
        app.logger.exception("Не удалось загрузить готовую еду")
        products, db_error = [], "Не удалось загрузить раздел."
    return render_template("ready-made food.html", products=products, db_error=db_error)


@app.route("/vegetables and fruits")
@app.route("/catalog/vegetables and fruits")
def vegetables_and_fruits():
    try:
        products, db_error = get_products("vegetables"), None
    except SQLAlchemyError:
        app.logger.exception("Не удалось загрузить овощи и фрукты")
        products, db_error = [], "Не удалось загрузить раздел."
    return render_template("vegetables and fruits.html", products=products, db_error=db_error)


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user_id"):
        return redirect(url_for("profile"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        password_repeat = request.form.get("password_repeat", "")

        if not name or len(name) > 120:
            flash("Введите имя (не более 120 символов).", "error")
        elif not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
            flash("Введите корректный email.", "error")
        elif len(password) < 6:
            flash("Пароль должен содержать минимум 6 символов.", "error")
        elif password != password_repeat:
            flash("Пароли не совпадают.", "error")
        else:
            try:
                with SyncSession.begin() as db:
                    db.execute(
                        users_table.insert().values(
                            name=name,
                            email=email,
                            password_hash=generate_password_hash(password),
                        )
                    )
                flash("Регистрация прошла успешно. Теперь войдите в аккаунт.", "success")
                return redirect(url_for("login"))
            except IntegrityError:
                flash("Пользователь с таким email уже зарегистрирован.", "error")
            except SQLAlchemyError:
                app.logger.exception("Ошибка регистрации")
                flash("Не удалось создать аккаунт. Проверьте подключение к БД.", "error")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("profile"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        try:
            with SyncSession() as db:
                user = db.execute(
                    select(users_table).where(users_table.c.email == email)
                ).mappings().first()

            if user and check_password_hash(user["password_hash"], password):
                session.clear()
                session["user_id"] = user["id"]
                flash("Вы успешно вошли в аккаунт.", "success")
                return redirect(url_for("profile"))

            flash("Неверный email или пароль.", "error")
        except SQLAlchemyError:
            app.logger.exception("Ошибка входа")
            flash("Не удалось выполнить вход. Проверьте подключение к БД.", "error")

    return render_template("login.html")


@app.route("/profile", methods=["GET", "POST"])
def profile():
    user = current_user()
    if not user:
        flash("Сначала войдите в аккаунт.", "error")
        return redirect(url_for("login"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip() or None
        if not name or len(name) > 120:
            flash("Имя обязательно и должно быть не длиннее 120 символов.", "error")
        elif phone and len(phone) > 32:
            flash("Телефон слишком длинный.", "error")
        else:
            try:
                with SyncSession.begin() as db:
                    db.execute(
                        update(users_table)
                        .where(users_table.c.id == user["id"])
                        .values(name=name, phone=phone)
                    )
                flash("Данные профиля сохранены.", "success")
                return redirect(url_for("profile"))
            except SQLAlchemyError:
                app.logger.exception("Ошибка обновления профиля")
                flash("Не удалось сохранить изменения.", "error")

        user = current_user()

    return render_template("profile.html", user=user)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("Вы вышли из аккаунта.", "success")
    return redirect(url_for("main"))


if __name__ == "__main__":
    app.run(debug=True)

### 12312321321szdflikoasiihfiusa FADSKFHKASDGFAFGAbgafjvwjhdA