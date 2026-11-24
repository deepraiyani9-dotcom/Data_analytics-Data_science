import sqlite3
import pandas as pd
conn=sqlite3.connect("mydatabase.db")
cur=conn.cursor()

select="select * from user"

df=pd.read_sql(select, conn)
print(df)
conn.commit()
conn.close()
