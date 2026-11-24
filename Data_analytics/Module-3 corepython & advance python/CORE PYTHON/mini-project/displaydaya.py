import sqlite3

con=sqlite3.connect("mydatabase.db")

conn=con.cursor()

# dislpay the all records
conn.execute(
    "SELECT * FROM user"
    
)