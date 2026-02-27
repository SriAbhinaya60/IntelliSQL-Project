import sqlite3

# Connect to SQLite and create the database file
connection = sqlite3.connect("student.db")
cursor = connection.cursor()

# Create a sample table
table_info = """
CREATE TABLE STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), 
SECTION VARCHAR(25), MARKS INT);
"""
cursor.execute(table_info)

# Insert sample data
records = [
    ('Bhargav', 'Data Science', 'A', 90),
    ('Sudheer', 'Data Science', 'B', 100),
    ('Ankit', 'DevOps', 'C', 86),
    ('Vikram', 'Data Science', 'A', 50),
    ('Deepak', 'DevOps', 'A', 35)
]

cursor.executemany('INSERT INTO STUDENT VALUES (?,?,?,?)', records)

# Save and close
print("Database initialized with sample records.")
connection.commit()
connection.close()