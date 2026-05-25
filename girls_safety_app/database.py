import sqlite3


def create_database():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        contact1 TEXT,
        contact2 TEXT,
        contact3 TEXT
    )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully")


if __name__ == "__main__":
    create_database()