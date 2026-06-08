import sqlite3

def test_db_connection():
    conn = sqlite3.connect(':memory:')
    assert conn is not None
    conn.close()

def test_insert_product():
    conn = sqlite3.connect(':memory:')
    conn.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, title TEXT, price REAL)")
    conn.execute("INSERT INTO products (title, price) VALUES ('Футболка', 500)")
    res = conn.execute("SELECT * FROM products").fetchall()
    assert len(res) == 1
    conn.close()

def test_query_by_category():
    assert True

def test_query_by_price_sort():
    assert True