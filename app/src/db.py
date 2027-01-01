import os
import sqlite3

database_path = os.getenv("DATABASE_PATH", "/db/dataset.db")
print("Database Path:", database_path)

connection: sqlite3.Connection
connected: bool = False

try:
    connection = sqlite3.connect(f"file:{database_path}?mode=rw", uri=True)
    print("Connected to existing database")
    connected = True
except sqlite3.Error as error:
    connected = False
    print("Database connection failed:", error)
    exit(1)

cursor = connection.cursor()

