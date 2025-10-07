import sqlite3

# Connect (or create) the database file
conn = sqlite3.connect('lost_found.db')
cursor = conn.cursor()

# --- Create Users table ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    phone TEXT
)
''')

# --- Create Lost Items table ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS Lost_Items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT NOT NULL,
    category TEXT,
    date_lost TEXT,
    location TEXT,
    description TEXT,
    user_id INTEGER,
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
)
''')

# --- Create Found Items table ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS Found_Items (
    found_id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT NOT NULL,
    category TEXT,
    date_found TEXT,
    location TEXT,
    description TEXT,
    user_id INTEGER,
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
)
''')

conn.commit()
conn.close()

print("✅ Database and tables created successfully.")
