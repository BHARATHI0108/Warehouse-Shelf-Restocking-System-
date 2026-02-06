import sqlite3
from inventory_db import DB_NAME

def add_stock(pid, name, qty):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO products (id, name, stock)
        VALUES (?, ?, ?)
        ON CONFLICT(id)
        DO UPDATE SET stock = stock + ?
    """, (pid, name, qty, qty))

    conn.commit()
    conn.close()

def sell_stock(pid, qty):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT stock FROM products WHERE id = ?", (pid,))
    row = cursor.fetchone()

    if row is None:
        conn.close()
        return "Product not found"

    current_stock = row[0]

    if current_stock < qty:
        conn.close()
        return "Not enough stock"

    cursor.execute("""
        UPDATE products
        SET stock = stock - ?
        WHERE id = ?
    """, (qty, pid))

    conn.commit()
    conn.close()

    return "Stock updated"


def get_inventory():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()

    conn.close()
    return data
