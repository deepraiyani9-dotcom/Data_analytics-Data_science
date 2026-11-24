import sqlite3

conn = sqlite3.connect('mydatabase.db')
cur = conn.cursor()
# print("Database created successfully.")
# insertcountry=[
#     (1,'india',15/08/1947),
#     (2,'uttarpradesh',4/07/1776),
#     (3,'california',1535-01-01),
#     (4,'kingdom',14/07/1789)
# ]
# cur.executemany(
#             """
#             insert or ignore into country values(?,?,?)
#             """ 
# , insertcountry)

# insertstate=[
#     (1,'gujarat',1),
#     (2,'uttarpradesh',1),
#     (3,'california',2),
#     (4,'kingdom',3)
# ]
# cur.executemany(
#             """
#             insert or ignore into state values(?,?,?)
#             """ 
# , insertstate)

# insertcity=[
#     (1,'rajkot',1),
#     (2,'ahemdabad',1),
#     (3,'mirzapur gaddi',2),
#     (4,'agra',2),
#     (5,'Los Angeles',3),
#     (6,'London',4),
# ]
# cur.executemany(
#             """
#             insert or ignore into city values(?,?,?)
#             """ 
# , insertcity)

# insertuser=[
#     (1,'deep',1,1,1),
#     (2,'hetvee',1,2,2),
#     (3,'divlo',2,3,3),
#     (4,'jay',2,4,4),
#     (5,'heet',3,5,5),
#     (6,'kriya',4,6,6),
# ]
# cur.executemany(
#             """
#             insert or ignore into user values(?,?,?,?,?)
#             """ 
# , insertuser)



conn.commit()
print("Records inserted successfully.")
conn.close()    