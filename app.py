from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)


def get_db():
    conn = sqlite3.connect('clothing_store.db')
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/api/products')
def get_products():
    db = get_db()

    sort_param = request.args.get('sort')

    query = 'SELECT * FROM products'

    if sort_param == 'price_asc':
        query += ' ORDER BY price ASC'

    rows = db.execute(query).fetchall()
    db.close()

    return jsonify([dict(r) for r in rows])


if __name__ == '__main__':
    app.run(debug=True, port=5000)