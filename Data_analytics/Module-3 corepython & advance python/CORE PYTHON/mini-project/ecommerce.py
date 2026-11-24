import sqlite3

cur = sqlite3.connect('ecoomerce_db')
conn=cur.cursor()
# print("Database created successfully.")

cur.execute(
            """create table if not exists product  (
                pid integer primary key autoincrement,
                pname text not null,
                pprice real not null           )""" 
)      
cur.execute(
            """create table if not exists category  (
                cid integer primary key autoincrement,
                cname text not null,
                foreign key (cid) references product(pid) )""" 
)
cur.execute(
            """create table if not exists subcategory    (
                sid integer primary key autoincrement,
                sname text not null,
                foreign key (sid) references category(cid) )""" 
)
cur.execute(
            """create table if not exists user  (
                uid integer primary key autoincrement,
                uname text not null,
                ordername  text not null,
                pid integer,
                cid integer,
                sid integer,
                foreign key (pid) references product(pid),
                foreign key (cid) references category(cid),
                foreign key (sid) references subcategory(sid)
                )   
                """ 
)

print("Table created successfully.")
cur.commit()
cur.close()