from sqlalchemy import Table, Column, Integer, String, MetaData

metadata_obj = MetaData()

products_table = Table(
    "products",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("category", String, nullable=False),
    Column("assortiment", String, nullable=False),
    Column("price", Integer, nullable=False),
    Column("image_url", String),
)

users_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("name", String(120), nullable=False),
    Column("email", String(255), nullable=False, unique=True, index=True),
    Column("password_hash", String(255), nullable=False),
    Column("phone", String(32)),
)
