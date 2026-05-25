import sqlite3


def send_sms(location):
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT contact1, contact2, contact3
    FROM users
    ORDER BY id DESC
    LIMIT 1
    """)

    contacts = cursor.fetchone()

    conn.close()

    if contacts:
        for number in contacts:
            print(f"Sending SOS to {number}")
            print(f"Location: {location}")
    else:
        print("No emergency contacts found")