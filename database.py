import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs(

id INTEGER PRIMARY KEY AUTOINCREMENT,

employee TEXT,

login_hour INTEGER,

download_count INTEGER,

failed_login INTEGER,

unknown_device INTEGER,

usb INTEGER,

risk_score INTEGER,

risk_level TEXT

)

""")

conn.commit()

conn.close()

print("Database Created Successfully")