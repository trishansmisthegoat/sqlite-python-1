import sqlite3
import pandas as pd
database = "mydatabase.db"
conn = sqlite3.connent(database)
print("opened database successfully")
tables = pd,read_sql("""
       select * 
       from sp ;
""", conn)
print(tables)
