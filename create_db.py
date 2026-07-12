import sqlite3

conn = sqlite3.connect("database/survey.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    age_group TEXT,
    gender TEXT,
    occupation TEXT,

    hobby TEXT,
    sleep_hours TEXT,
    exercise TEXT,
    phone_type TEXT,

    state TEXT,
    district TEXT,
    city TEXT,
    pincode TEXT,

    ip_address TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT UNIQUE,
    password TEXT
)
""")

cursor.execute("""
INSERT OR IGNORE INTO admins(username,password)
VALUES('admin','admin123')
""")

conn.commit()
conn.close()

print("Database Created Successfully")