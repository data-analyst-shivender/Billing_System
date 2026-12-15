import sqlite3

def create_schema():
    conobj=sqlite3.connect(database='Item_list.sqlite')
    curobj=conobj.cursor()
    query='create table if not exists Restro(Items text primary key,Prices float)'
    curobj.execute(query)
    conobj.commit()
    conobj.close()
    print('Table created & exists')
