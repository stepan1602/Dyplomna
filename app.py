from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "clothing_store.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            store TEXT,
            url TEXT,
            price REAL,
            oldPrice REAL,
            cat TEXT,
            gender TEXT,
            image TEXT,
            isNew BOOLEAN,
            discount BOOLEAN,
            discount_text TEXT,
            colors TEXT,
            sizes TEXT,
            desc TEXT
        )
    """)

    conn.commit()
    conn.close()

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return jsonify({"success": False, "message": "Заповніть усі поля"}), 400

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()

    if user:
        db.close()
        return jsonify({"success": False, "message": "Користувач вже існує"}), 400

    hashed_password = generate_password_hash(password)
    db.execute("INSERT INTO users(username, email, password) VALUES(?,?,?)", (username, email, hashed_password))
    db.commit()
    db.close()

    return jsonify({"success": True, "message": "Реєстрація успішна!"})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    db.close()

    if not user:
        return jsonify({"success": False, "message": "Користувача не знайдено"}), 401

    if not check_password_hash(user["password"], password):
        return jsonify({"success": False, "message": "Невірний пароль"}), 401

    return jsonify({
        "success": True,
        "message": "Вхід успішний!",
        "user": {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"]
        }
    })

@app.route('/api/products')
def get_products():
    db = get_db()
    sort_param = request.args.get('sort')
    query = "SELECT * FROM products"

    if sort_param == "price_asc":
        query += " ORDER BY price ASC"
    elif sort_param == "price_desc":
        query += " ORDER BY price DESC"

    rows = db.execute(query).fetchall()
    db.close()
    return jsonify([dict(row) for row in rows])

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)