import sqlite3

def add_item(name, price, stock):
    try:
        conn = sqlite3.connect('grocery.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO items (name, price, stock) VALUES (?, ?, ?)", (name, price, stock))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Failed to add item: {e}")
    

def get_items():
    try:
        conn = sqlite3.connect('grocery.db')
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, price, stock FROM items")
        items = cursor.fetchall()
        conn.close()
        return items
    except Exception as e:
        print(f"Failed to add item: {e}")

    

def update_item(item_id, price, stock):
    try:
        conn = sqlite3.connect('grocery.db')
        cursor = conn.cursor()
        cursor.execute("UPDATE items SET price=?, stock=? WHERE id=?", (price, stock, item_id))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Failed to add item: {e}")  

def delete_item(item_id):
    try:
        conn = sqlite3.connect('grocery.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM items WHERE id=?", (item_id,))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Failed to add item: {e}")    