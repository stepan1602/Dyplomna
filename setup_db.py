import sqlite3

conn = sqlite3.connect('clothing_store.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    store TEXT NOT NULL,
    url TEXT,
    price INTEGER,
    oldPrice INTEGER,
    cat TEXT,
    image TEXT,
    discount_text TEXT
)
''')

cursor.execute('DELETE FROM products')

products_data = [
    ('Куртка Staff fr dark gray', 'Staff', 'https://www.staff-clothes.com/ua/kurtka-staff-fr-dark-gray-cw0143/', 1600, 2270, 'jackets', 'https://github.com/vlavadenko/temp_img_host/blob/main/products/staff_jacket_fr_dark_gray.jpg?raw=true', '-30%'),
    ('Поло Staff white', 'Staff', 'https://www.staff-clothes.com/ua/polo-staff-white-ts0045/', 440, 550, 'tshirts', 'https://github.com/vlavadenko/temp_img_host/blob/main/products/staff_polo_white.jpg?raw=true', '-20%'),
    ('Демісезонна куртка Staff da gray', 'Staff', 'https://www.staff-clothes.com/ua/demisezonna-kurtka-staff-da-gray-cw0098/', 1410, 1790, 'jackets', 'https://github.com/vlavadenko/temp_img_host/blob/main/products/staff_jacket_da_gray.jpg?raw=true', '-21%'),
    ('Куртка Staff my gray', 'Staff', 'https://www.staff-clothes.com/ua/kurtka-staff-my-gray-cw0120/', 1430, 1810, 'jackets', 'https://github.com/vlavadenko/temp_img_host/blob/main/products/staff_jacket_my_gray.jpg?raw=true', '-21%')
]

cursor.executemany('''
INSERT INTO products (name, store, url, price, oldPrice, cat, image, discount_text)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
''', products_data)

conn.commit()
conn.close()
print("Базу заповнено! Тепер праворуч у Database натисни кнопку 'Refresh' (дві стрілки)")