import sqlite3

con=sqlite3.connect("mydatabase.db")

print("Database created successfully.")

conn=con.cursor()

conn.execute(
            """create table if not exists employee  (
                empid integer primary key autoincrement,
                empname text not null,
                empdepartment text not null           )
        """)
conn.execute("""
            create table if not exists department  (
            deptid integer primary key autoincrement,
            deptname text not null,
            foreign key (deptid) references employee(empid)
            )
"""
)
conn.execute("""
            create table if not exists salary  (
            salid integer primary key autoincrement,
            empid integer,
            salary real,
            foreign key (empid) references employee(empid)
            )
"""
)
print("Table created successfully.")
con.commit()
con.close()