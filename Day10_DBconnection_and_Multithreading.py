#CRUD operation for EMPLOYEE MANAGEMENT SYSTEM

import mysql.connector
db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Levon@12345",
    database = "frontend"
)

if db.is_connected():
    print("database is connected successfully")
    cursor = db.cursor()
    #Insertion data in the table
    query1 = "INSERT INTO employeeinformation (ename,eage,edept) VALUES (%s,%s,%s)"
    value = ("melvin",26,"accounts")
    cursor.execute(query1,value)
    db.commit()
    #Updatation data in the table
    query2 = "UPDATE employeeinformation SET ename = %s WHERE edept = %s"
    update = ("melvin raj","accounts")
    cursor.execute(query2,update)
    db.commit()
    #deletion data in the table
    query3 = "Delete from employeeinformation WHERE eage = %s "
    delete = (22,)
    cursor.execute(query3,delete)
    db.commit()
    #Read all data from Table 
    cursor.execute("SELECT * FROM employeeinformation")
    table = cursor.fetchall()
    for row in table:
        print(row)
    cursor.close()

# Multithreading
# Create three functions for studying, exercising and playing. Execute them using three threads.

import threading
import time

def studying():
    print("Started Studying")
    time.sleep(3)
    print("Finished Studying")

def exercising():
    print("Started Exercising")
    time.sleep(5)
    print("Finished Exercising")
    


def playing():
    print("Started Playing")
    time.sleep(8)
    print("Finished Playing")

t1 = threading.Thread(target=studying)
t2 = threading.Thread(target=exercising)
t3 = threading.Thread(target=playing)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()


# Create three threads to simulate downloading three different files.

def download(file,duration):
    print(f"Downloading {file}...")
    time.sleep(duration)
    print(f"{file} download completed!")

d1 = threading.Thread(target=download,args=("document.txt",2))
d2 = threading.Thread(target=download,args=("video.mp4",5))
d3 = threading.Thread(target=download,args=("image.jpg",8))

d1.start()
d2.start()
d3.start()

d1.join()
d2.join()
d3.join()