import sqlite3
import pandas as pd

conn = sqlite3.connect("school.aqlite")

conn.execute("CREATE TABLE IF NOT EXISTS STUDENTS (ID INTEGER PRIMARY KEY, NAME TEXT, AGE INTEGER)")

conn.execute("INSERT INTO STUDENTS (NAME, AGE) VALUES ('Rahim',15)")
conn.execute("INSERT INTO STUDENTS (NAME, AGE) VALUES ('Karim',16)")

conn.commit()

df = pd.read_sql("SELECT * FROM STUDENTS", conn)
print(df)