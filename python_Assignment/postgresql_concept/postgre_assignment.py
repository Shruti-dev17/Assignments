
# Connecting database assignment with python
import psycopg2
import os 
from dotenv import load_dotenv
load_dotenv()
def connect():
    return psycopg2.connect(dbname=os.getenv("DB_NAME"),
                        user=os.getenv("DB_USER"),
                        password=os.getenv("DB_PASS"),
                        host=os.getenv("DB_HOST"),
                        port=os.getenv("DB_PORT"))
conn= connect()
cursor=conn.cursor()

# Creating Table demo

def create():
    conn= connect()
    cursor=conn.cursor()
    cursor.execute('''CREATE TABLE demo(Name text,age int,id int);''')
    print(" Table Successfully Created")
    conn.commit()
    conn.close()

# create()
#table already created

# Inserting value in table demo
def insert():
    conn= connect()
    cursor=conn.cursor()
    cursor.execute('''INSERT INTO demo(Name,age,id) VALUES('jay',22,1);''')
    print("Data Successfully Inserted")
    conn.commit()
    conn.close()

insert()

# Inserting user input in table demo  
def insert_input():
    conn= connect()
    cursor=conn.cursor()
    Name= input("Enter name: ")
    age= int(input("Enter age: "))
    id= int(input("Enter id: "))
    query=('''INSERT INTO demo(Name,age,id) VALUES(%s,%s,%s);''')
    cursor.execute(query,(Name,age,id))
    print("Data Successfully Inserted \n")
    conn.commit()
    conn.close()

insert_input()

def extract():
    conn= connect()
    cursor=conn.cursor()
    # using SELECT to extract all data
    cursor.execute('''SELECT * FROM demo;''')
    print(cursor.fetchall())

    # using SELECT  and WHERE to extract data of i>1
    cursor.execute('''SELECT * FROM demo where id>1;''')
    print(cursor.fetchall())

    # using TRUNCATE to delete all contents of table
    cursor.execute('''TRUNCATE TABLE demo;''')
    print("Data removed successfully")

    conn.commit()
    conn.close()

extract()





