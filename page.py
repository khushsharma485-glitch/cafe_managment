import tkinter as tk
import pymysql as sql
from tkinter import *
from tkinter import messagebox
import os

dim = tk.Tk()
dim.config(bg='#F6E6E6')


file= PhotoImage(file="image.png")
label= tk.Label(dim,image=file,width=700, height=700)
label.place(x=1,y=1)



def db_connect():
    conn = sql.connect(host='localhost', user='root', password='', port=3306, database='cafe')
    cur = conn.cursor()
    return conn, cur

def cancel():
    b = messagebox.askquestion("warning", "Do You Want to close")
    if b == 'yes':
        dim.destroy()
        

def reference():
    username = e.get()
    password = en1.get()
    cmd = f"select * from cafe1 where username='{username}'"
    conn,cur = db_connect()
    cafe1 = cur.execute(cmd)
    if cafe1:
        cmd = f"select * from cafe1 where username='{username}' and password='{password}'"
        cafe1 = cur.execute(cmd)
        if cafe1:
            messagebox.showinfo("", "login successful")
            return afterlogin()
        else:
            messagebox.showwarning("", "incorrect password")
    else:
        messagebox.showwarning("", "not registered account")

def afterlogin():
    username = e.get()
    password = en1.get()
    if username == "" or password == "":
        messagebox.showwarning("", "please fill all field")
    else:
        #messagebox.showinfo("success", "successfully login")
        dim.destroy()
        os.system("python menu.py")



lab2 = tk.Label(text='Username', fg='black', font=('bold', 17), bg='#D3B7B7')
lab2.place(x=400, y=30)

e = tk.Entry(dim, width=15, fg='black', font=('bold', 17), bg='#D3B7B7')
e.place(x=520, y=30)

lab3 = tk.Label(text='Password', font=('bold', 17), bg='#D3B7B7')
lab3.place(x=400, y=100)

en1 = tk.Entry(dim, width=15, fg='black', font=('bold', 17), bg='#D3B7B7', show='*')
en1.place(x=520, y=100)

btn1 = tk.Button(dim, text='Login', fg='black', font=('bold', 15), bg='#D3B7B7',command=reference)
btn1.place(x=400, y=150)

btn2 = tk.Button(dim, text='Cancel', fg='black', font=('bold', 15), bg='#D3B7B7',command=cancel)
btn2.place(x=520, y=150)



dim.wm_minsize(700, 800)
dim.resizable(1,1)
dim.mainloop()

