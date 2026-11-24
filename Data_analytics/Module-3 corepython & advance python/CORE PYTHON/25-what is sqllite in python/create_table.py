import sqlite3

# run code for make table in database
conn = sqlite3.connect('mydatabase.db')
cur = conn.cursor()
cur.execute("""
            create table if not exists country (
                cid integer primary key autoincrement,
                cname text ,
                created_at text
                )
            """)
cur.execute("""
            create table if not exists state (
                sid integer primary key autoincrement,
                sname text ,
                cid integer references country(cid)
            )
            """)
cur.execute("""
            create table if not exists city (
                cityid integer primary key autoincrement,
                cname text ,
                sid integer references state(sid)
            )
            """)
cur.execute("""
            create table if not exists user (
                uid integer primary key autoincrement,
                uname text ,
                cid integer,
                sid integer,
                cityid integer,
                foreign key (cid) references country(cid),
                foreign key (sid) references state(sid),
                foreign key (cityid) references city(cityid)
                    )
            """
)


print("Table created successfully.")
conn.commit()
conn.close()