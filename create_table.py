import sqlite3

# Connect to the database (or create if not exists)
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Create the 'sales' table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        amount INTEGER,
        year INTEGER
    )
''')

# 25 sample records
sample_data = [
    ("Alice", 200, 2023), ("Bob", 300, 2023), ("Charlie", 150, 2022),
    ("David", 400, 2022), ("Eve", 250, 2023), ("Frank", 180, 2021),
    ("Grace", 220, 2023), ("Heidi", 310, 2023), ("Ivan", 270, 2022),
    ("Judy", 330, 2023), ("Ken", 290, 2021), ("Leo", 310, 2023),
    ("Mallory", 175, 2023), ("Niaj", 260, 2022), ("Olivia", 290, 2022),
    ("Peggy", 210, 2023), ("Quinn", 190, 2022), ("Rupert", 400, 2023),
    ("Sybil", 350, 2021), ("Trent", 370, 2022), ("Uma", 230, 2023),
    ("Victor", 215, 2023), ("Wendy", 180, 2022), ("Xavier", 290, 2023),
    ("Yvonne", 260, 2021)
]

# Insert data into the table
cursor.executemany("INSERT INTO sales (name, amount, year) VALUES (?, ?, ?)", sample_data)

# Commit and close
conn.commit()
conn.close()

print("✅ 25 sample records inserted into 'sales' table.")
