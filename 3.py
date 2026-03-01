from tkinter import *
import pymysql
connection = pymysql.connect(
    host="localhost",
    user="root",
    password=""
)
cursor= connection.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS logindb")
cursor.execute("USE logindb")

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
     id      int auto_increment,
             name    varchar(100),
             address varchar(100),
             primary key(id)
)
""")
main = Tk()
main.title("Login")
main.geometry("200x200")

def login():
 User = ent1.get()
 PassWord =ent2.get()
 if User=="admin"and PassWord =="123":
  lab.config(text="Login success")
 elif User !="admin" and PassWord=="123":
  lab.config(text="The UserName is not correct")
 elif User=="admin"and PassWord !="123":
  lab.config(text="Your Password is not correct ")
 else: 
  User != "admin"and PassWord != "123"
  lab.config(text="Something Wrong ")


Label(main,text="Username").pack()
ent1 = Entry(main)
ent1.pack()
Label(main,text="Password").pack()
ent2 = Entry(main)
ent2.pack()
btn = Button(main,text="Login",command=login )
btn.pack(pady=20)
lab = Label(main,text=" ")
lab.pack()

main.mainloop()