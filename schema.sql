CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    category VARCHAR(100) NOT NULL,
    assortiment TEXT NOT NULL,
    price INTEGER NOT NULL,
    image_url TEXT
);

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(32)
);

CREATE INDEX IF NOT EXISTS ix_users_email ON users (email);

INSERT INTO products (category, assortiment, price, image_url) VALUES ('drinks', 'Вода Сенежская минеральная газированная 0.5л', 40, 'https://catalog-images.x5static.net/product/1181344-main/800x800.jpeg'),('drinks', 'Вода Сенежская природная негазированная 3л', 94, 'https://catalog-images.x5static.net/product/1619744-main/800x800.jpeg'),('drinks', 'Напиток Coca-Cola газированный 1л', 150, 'https://catalog-images.x5static.net/product/1157233-main/800x800.jpeg'),('drinks', 'Холодный чай Lipton Зеленый 1.5л', 220, 'https://catalog-images.x5static.net/product/1176073-main/800x800.jpeg'),('drinks', 'Нектар J7 вишневый 0.97л', 180, 'https://catalog-images.x5static.net/product/1163347-main/800x800.jpeg'),('drinks', 'Напиток сокосодержащий Добрый из манго 1л', 190, 'https://catalog-images.x5static.net/product/1212437-main/800x800.jpeg'),('ready_made', 'Блины с ветчиной и сыром С Пылу с Жару 360г', 170, 'https://catalog-images.x5static.net/product/1170911-main/800x800.jpeg'),('ready_made', 'Паэлья Испанское блюдо 4 Сезона 600г', 708, 'https://catalog-images.x5static.net/product/1157084-main/800x800.jpeg'),('ready_made', 'Крылья куриные запеченные замороженные Мираторг 400г', 450, 'https://catalog-images.x5static.net/product/1597583-main/800x800.jpeg'), ('ready_made', 'Салат оливье 500г', 250, 'https://catalog-images.x5static.net/product/1582125-main/800x800.jpeg'),('vegetables', 'Картофель мытый 2.5кг', 200, 'https://catalog-images.x5static.net/product/1162528-main/800x800.jpeg'),('vegetables', 'Огурцы короткоплодные 450г', 135, 'https://catalog-images.x5static.net/product/1161674-main/800x800.jpeg'),('vegetables', 'Яблоки Кубанские', 190, 'https://catalog-images.x5static.net/product/1597583-main/800x800.jpeg'),('vegetables', 'Питахайя', 300, 'https://catalog-images.x5static.net/product/1575322-main/800x800.jpeg')
--TRUNCATE TABLE products
