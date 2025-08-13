import sqlite3

connection=sqlite3.connect("retail.db")

cursor=connection.cursor()

create_order_table="""
CREATE TABLE ORDERS(Order_ID VARCHAR(25),
    Product_name VARCHAR(25),
    qty INT,
    rate INT, 
    Store_ID int);
"""
cursor.execute(create_order_table)

create_store_table="""
CREATE TABLE STORE(
    Store_ID INT,
    Store_Name VARCHAR(50),
    Location VARCHAR(100)
);

"""
cursor.execute(create_store_table)

cursor.execute('''INSERT INTO ORDERS (Order_ID, Product_name, qty, rate, Store_id)
VALUES
    ('ORD001', 'Laptop', 2, 1500, 101),
    ('ORD002', 'Smartphone', 5, 2000, 102),
    ('ORD003', 'Headphones', 3, 450, 103),
    ('ORD004', 'Keyboard', 10, 500, 101),
    ('ORD005', 'Mouse', 7, 350, 104);
''')

cursor.execute('''
INSERT INTO STORE (Store_ID, Store_Name, Location)
VALUES
    (101, 'TechWorld', 'Bangkok'),
    (102, 'GadgetStore', 'Chiang Mai'),
    (103, 'ElectroMart', 'Bangkok'),
    (104, 'SmartBuy', 'Phuket');

''')

print("The inserted records are")
data=cursor.execute('''Select * from ORDERS''')
for row in data:
    print(row)

data=cursor.execute('''Select * from STORE''')
for row in data:
    print(row)

connection.commit()
connection.close()