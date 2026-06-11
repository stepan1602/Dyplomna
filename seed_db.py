import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "clothing_store.db")

products_data = [
    ("Шорти Staff ca gray", "Staff", "https://www.staff-clothes.com/product/smb0240/", 820, 900, "jeans", "men",
     "https://static.staff-clothes.com/uploads/media/image_product/0004/68/0d4766bddf964fbdbebc2917a701b697.jpeg",
     False, True, "-30%", "dark gray", "S,M,L,XL,XXL", "Легкі та водночас міцні шорти з прорізними кишенями."),

    ("Поло Staff white", "Staff",
     "https://www.staff-clothes.com/polo-staff-white/hh0447/?utm_source=google&utm_source=google&utm_medium=cpc&utm_campaign=21503419348&utm_content=&utm_term=&device=c&placement=&gad_source=1&gad_campaignid=21499468058&gbraid=0AAAAA9m3CS1YEtwTUdOg5iUf8i2L7rzeV&gclid=Cj0KCQjwlqTRBhCBARIsANrkrxjHXwFbiEO56bf5gK63_5f-GJggI8dSUmNgVKYfqvJ2wLl_pndpTYoaAtQKEALw_wcB&utm_history=W3sidXRtX3NvdXJjZSI6Imdvb2dsZSIsInV0bV9jYW1wYWlnbiI6IjIxNTAzNDE5MzQ4IiwidXRtX21lZGl1bSI6ImNwYyIsInRpbWVzdGFtcCI6MTc4MTEzNzE0NH1d",
     600, None, "tshirts",
     "men",
     "https://static.staff-clothes.com/uploads/media/image_product/0004/64/423aec0d90904ff29ae353988d47f11c.jpeg",
     False, True, "-20%", "white", "S,M,XL",
     "Стильна поло завжди актуальна в будь-якому сезоні. Виріб прямого напівстислого силуету відмінно комбінується з будь-яким стилем одягу. "),

    ("Демісезонна куртка Staff dyn black", "Staff",
     "https://www.staff-clothes.com/product/lbl0380/?utm_source=google&utm_source=google&utm_medium=cpc&utm_campaign=21464912624&utm_content=&utm_term=&device=c&placement=&gad_source=1&gad_campaignid=21496717437&gbraid=0AAAAA9m3CS2VCawewlByoEDTtYfitWjdN&gclid=Cj0KCQjwlqTRBhCBARIsANrkrxjP-8ZGQ5z0Y05cJOQeWNBXMWlA9qWkF82hF1tVkP9GXX0EV6xQ444aAgBIEALw_wcB&utm_history=W3sidXRtX3NvdXJjZSI6Imdvb2dsZSIsInV0bV9jYW1wYWlnbiI6IjIxNTAzNDE5MzQ4IiwidXRtX21lZGl1bSI6ImNwYyIsInRpbWVzdGFtcCI6MTc4MTEzNzE0NH0seyJ1dG1fc291cmNlIjoiZ29vZ2xlIiwidXRtX2NhbXBhaWduIjoiMjE0NjQ5MTI2MjQiLCJ1dG1fbWVkaXVtIjoiY3BjIiwidGltZXN0YW1wIjoxNzgxMTM3MjY5fV0%3D",
     1410, 1790,
     "jackets", "men",
     "https://github.com/vlavadenko/temp_img_host/blob/main/products/staff_jacket_da_gray.jpg?raw=true", False, True,
     "-21%", "gray", "XS,S,M,L,XL,XXL", "Практична та тепла куртка на осінь/весну."),

    ("Куртка Staff my gray", "Staff", "https://www.staff-clothes.com/ua/kurtka-staff-my-gray-cw0120/", 1210, 1530,
     "jackets", "men",
     "https://static.staff-clothes.com/uploads/media/image_product/0004/43/826aa6e211794f33a0ed17e1a615f83f.jpeg",
     False, True, "-21%", "black", "S,M,L,XL,XXL",
     "Модель куртки прямого крою, що поєднує в собі класичний вуличний силует."),

    ("Літній комплект футболка + шорти", "Staff", "https://www.staff-clothes.com/product/fot0926/", 1390, None,
     "tshirts", "men",
     "https://static.staff-clothes.com/uploads/media/image_product/0004/68/033ef65a71ce4f8199c219703d96bc26.jpeg",
     False, False, None, "молочний", "34,36,38,40,42",
     "Літній комплект побудований на трендових архітектурних лініях."),

    ("Базова футболка Loose Fit", "H&M", "https://www2.hm.com/uk_ua/productpage.0970819001.html", 299, 499, "tshirts",
     "unisex", "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=400&q=80", False,
     True, "-40%", "білий,чорний", "S,M,L", "М'яка бавовняна футболка."),

    ("Скіні джинси Slim Fit", "H&M", "https://www2.hm.com/uk_ua/productpage.1023456001.html", 899, 1299, "jeans",
     "women", "https://images.unsplash.com/photo-1541099649105-f69ad21f3246?auto=format&fit=crop&w=400&q=80", False,
     True, "-30%", "чорний", "S,M,L", "Облягаючі джинси класичного крою."),

    ("Джинсова куртка", "H&M", "https://www2.hm.com/uk_ua/productpage.0897654002.html", 1699, 1999, "jackets", "unisex",
     "https://images.unsplash.com/photo-1576871337622-98d48d1cf531?auto=format&fit=crop&w=400&q=80", False, True,
     "-15%", "синій", "S,M,L", "Класична джинсова куртка."),

    ("Базовий худі Classic", "H&M", "https://www2.hm.com/uk_ua/productpage.0555666777.html", 699, 999, "hoodies", "men",
     "https://images.unsplash.com/photo-1556821840-3a63f95609a7?auto=format&fit=crop&w=400&q=80", False, True, "-30%",
     "сірий", "S,M,L", "М'яке флісове худі."),

    ("Шапка-біні Soft", "H&M", "https://www2.hm.com/uk_ua/productpage.0444555666.html", 299, 449, "accessories",
     "unisex", "https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?auto=format&fit=crop&w=400&q=80", False,
     True, "-33%", "кремовий", "One Size", "В'язана шапка."),

    ("Футболка з принтом Street", "Bershka",
     "https://www.bershka.com/ua/%D1%84%D1%83%D1%82%D0%B1%D0%BE%D0%BB%D0%BA%D0%B0-%D0%B2%D1%96%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE-%D0%BA%D1%80%D0%BE%D1%8E-%D0%B7-%D0%BF%D1%80%D0%B8%D0%BD%D1%82%D0%BE%D0%BC-c0p226927146.html?colorId=251",
     699,
     None, "tshirts", "men",
     "https://static.bershka.net/assets/public/ebb0/5b8c/ff104af1aa00/1229c07762a8/02279538251-a4o/02279538251-a4o.jpg?ts=1779348629135&w=750&f=auto",
     True, False, None,
     "чорний", "S,M,L", "Стильна футболка з принтом."),

    # ОСЬ ТУТ БУЛА ПОМИЛКА: Після 1899 тепер стоїть None (стара ціна)
    ("Мом-джинси Vintage", "Bershka",
     "https://www.bershka.com/ua/%D0%B4%D0%B6%D0%B8%D0%BD%D1%81%D0%B8-slouchy-%D1%96%D0%B7-%D0%BD%D0%B8%D0%B7%D1%8C%D0%BA%D0%BE%D1%8E-%D0%BF%D0%BE%D1%81%D0%B0%D0%B4%D0%BA%D0%BE%D1%8E-c0p211505091.html?colorId=428",
     1899,
     None, "jeans", "women",
     "https://static.bershka.net/assets/public/8753/a4dd/8f084cf6bb35/bad64305e07a/01067231428-a4o/01067231428-a4o.jpg?ts=1773065539013&w=750&f=auto",
     False, True, "", "блакитний", "36,38,40", "Трендові мом-джинси."),

    ("Косуха Faux Leather", "Bershka", "https://www.bershka.com/ua/faux-leather-biker-jacket-c0p11223344.html", 1999,
     2799, "jackets", "women",
     "data:image/jpeg;base64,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",
     False, True,
     "-28%", "чорний", "S,M,L", "Куртка-косуха з еко-шкіри."),

    ("Кросівки Chunky Platform", "Bershka", "https://www.bershka.com/ua/chunky-platform-sneakers-c0p556677.html", 2499,
     None, "sneakers", "women",
     "https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?auto=format&fit=crop&w=400&q=80", True, False, None,
     "чорний", "37,38,39", "Масивні кросівки на платформі."),

    ("Оверсайз футболка NYC", "Zara", "https://www.zara.com/ua/uk/oversized-t-shirt-nyc-p01234567.html", 599, 799,
     "tshirts", "women", "https://images.unsplash.com/photo-1562157873-818bc0726f68?auto=format&fit=crop&w=400&q=80",
     False, True, "-25%", "білий", "S,M,L", "Трендова оверсайз-футболка."),

    ("Бомбер Oversized", "Zara", "https://www.zara.com/ua/uk/oversized-bomber-jacket-p02345678.html", 2499, 3499,
     "jackets", "unisex", "https://images.unsplash.com/photo-1551028719-00167b16eac5?auto=format&fit=crop&w=400&q=80",
     False, True, "-28%", "чорний", "M,L", "Стильний оверсайз бомбер."),

    ("Літня Мінісукня", "Zara", "https://www.zara.com/ua/uk/floral-mini-dress-p05555666.html", 999, 1399, "dresses",
     "women",
     "https://static.zara.net/assets/public/6b78/9da9/6f4147b0ae04/5430510c8484/03921095712-a1/03921095712-a1.jpg?ts=1781076428191&w=302",
     False,
     True, "-28%", "рожевий", "S,M", "Легка літня мінісукня."),

    ("Класичні кросівки White", "Zara", "https://www.zara.com/ua/uk/white-classic-sneakers-p09999888.html", 1899, 2599,
     "sneakers", "unisex", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=400&q=80",
     False, True, "-26%", "білий", "38,39,40", "Мінімалістичні білі кросівки."),

    ("Футболка з вишивкою Floral", "Mango", "https://shop.mango.com/ua/women/t-shirts/floral-tshirt_12345678.html", 799,
     None, "tshirts", "women",
     "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?auto=format&fit=crop&w=400&q=80", True, False, None,
     "рожевий", "S,M", "Ніжна футболка з квітковою вишивкою."),

    ("Пуховик Short Down", "Mango", "https://shop.mango.com/ua/women/jackets/short-down-jacket_98765432.html", 3999,
     5499, "jackets", "women",
     "https://images.unsplash.com/photo-1544022613-e87ca75a3736?auto=format&fit=crop&w=400&q=80", False, True, "-27%",
     "бежевий", "S,M", "Тепла коротка куртка-пуховик."),

    ("Сукня-сорочка", "Mango", "https://shop.mango.com/ua/women/dresses/shirt-dress_11223344.html", 1799, None,
     "dresses", "women", "https://images.unsplash.com/photo-1539008835657-9e8e9680c956?auto=format&fit=crop&w=400&q=80",
     True, False, None, "бежевий", "M,L", "Сукня-сорочка з поясом."),

    ("Сонячні окуляри Square", "Mango", "https://shop.mango.com/ua/women/sunglasses/square-sunglasses_55667788.html",
     549, 799, "accessories", "women",
     "https://images.unsplash.com/photo-1511499767150-a48a237f0083?auto=format&fit=crop&w=400&q=80", False, True,
     "-31%", "чорний", "One Size", "Окуляри UV-400."),

    ("Джинси карго", "Cropp", "https://www.cropp.com/ua/uk/cargo-jeans-1234a-99x", 1199, None, "jeans", "women",
     "https://images.unsplash.com/photo-1584370848010-d7fe6bc767ec?auto=format&fit=crop&w=400&q=80", True, False, None,
     "хакі", "S,M,L", "Джинси карго з кишенями."),

    ("Рвані джинси Urban", "Cropp", "https://www.cropp.com/ua/uk/ripped-jeans-5678b-55x", 799, 1099, "jeans", "unisex",
     "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?auto=format&fit=crop&w=400&q=80", False, True,
     "-27%", "синій", "S,M,L", "Молодіжні рвані джинси."),

    ("Оверсайз худі Cozy", "Cropp", "https://www.cropp.com/ua/uk/oversized-hoodie-8888z-22x", 999, None, "hoodies",
     "women", "https://images.unsplash.com/photo-1614252339460-e1b1806fb573?auto=format&fit=crop&w=400&q=80", True,
     False, None, "рожевий", "S,M", "Трендовий оверсайз худі."),

    ("Кепка Dad Hat Cotton", "Cropp", "https://www.cropp.com/ua/uk/dad-hat-cotton-3333c-00x", 399, None, "accessories",
     "unisex", "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRYoXWytcRmkb7Zjy2S2lpf-_jIHlpWJbCgIA&s", True,
     False, None, "синій", "One Size", "Класична кепка.")
]


def seed_database():
    if not os.path.exists(DB_PATH):
        print(f"")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM products")

    cursor.executemany("""
        INSERT INTO products (name, store, url, price, oldPrice, cat, gender, image, isNew, discount, discount_text, colors, sizes, desc)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, products_data)

    conn.commit()
    conn.close()
    print(f"Успішно записано {len(products_data)} товарів у базу даних")


if __name__ == "__main__":
    seed_database()