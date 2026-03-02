import sqlite3

def create_tables():
    conobj=sqlite3.connect(database="bank.sqlite")
    curobj=conobj.cursor()
    query="""create table if not exists accounts( 
    acn integer primary key autoincrement,
    name text,
    email text,
    aadhar text,
    mobile text,
    bal float,
    opendate datetime,
    pass text
    
    )
    """
    curobj.execute(query)
    conobj.commit()
    conobj.close()
    print("Table created or exists")