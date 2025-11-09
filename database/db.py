import sqlite3

def init_db():
    try:
        conn = sqlite3.connect('grocery.db')
        cursor = conn.cursor()

        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL,
                email TEXT NOT NULL,
                mobile TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)

        # Create items table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price INTEGER NOT NULL,
                stock INTEGER NOT NULL
            )
        """)

        # Seed admin account
        cursor.execute("""
            INSERT OR IGNORE INTO users (username, password, email, mobile, role)
            VALUES ('admin', 'admin@123', 'admin@store.com', '6391346034', 'admin')
        """)

        # Seed default grocery items
        cursor.execute("""
            INSERT OR IGNORE INTO items (id, name, price, stock) VALUES
            (1, 'Rice', 50, 100),
            (2, 'Milk', 30, 50),
            (3, 'Eggs', 6, 200)
        """)

        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Database initialization error: {e}")
