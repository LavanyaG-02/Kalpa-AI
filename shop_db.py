"""
shop_db.py - the SQLite database for the shop (products, orders, order items).

We use Python's built-in sqlite3 module, so no extra package is needed.
The database file kalpavriksha.db is created automatically in the project folder.
"""

import os
import sqlite3
from flask import g

from shop_data import PRODUCTS

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    icon TEXT NOT NULL,
    unit TEXT NOT NULL,
    price INTEGER NOT NULL,
    stock INTEGER NOT NULL,
    short_text TEXT NOT NULL,
    details TEXT NOT NULL,
    uses TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_no TEXT NOT NULL UNIQUE,
    customer_name TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT NOT NULL,
    pincode TEXT NOT NULL,
    total INTEGER NOT NULL,
    payment_method TEXT,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL REFERENCES orders(id),
    product_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    unit TEXT NOT NULL,
    price INTEGER NOT NULL,
    quantity INTEGER NOT NULL
);
"""


def database_path(app):
    return os.path.join(app.root_path, "kalpavriksha.db")


def get_db(app):
    """One database connection per web request."""
    if "db" not in g:
        g.db = sqlite3.connect(database_path(app))
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    """Create the tables, and add the starting products if the table is empty."""
    connection = sqlite3.connect(database_path(app))
    connection.executescript(SCHEMA)
    count = connection.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    if count == 0:
        connection.executemany(
            "INSERT INTO products (name, category, icon, unit, price, stock, short_text, details, uses) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            PRODUCTS,
        )
    connection.commit()
    connection.close()
