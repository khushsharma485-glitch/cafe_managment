import tkinter as  tk
import pymysql as sql
from tkinter import messagebox
from  tkinter import *
from tkinter import ttk
import os


conn =sql.connect(host='localhost',user='root',password='',port=3306, database='cafe')
conn
cur =conn.cursor()
print(conn)
print(cur)

tim= tk.Tk()



file= PhotoImage(file="lllll.png")
label= tk.Label(tim,image=file,width=600, height=800)
label.place(x=1,y=1)


lab1 = tk.Label(text='WELCOME TO KHUSH CAFE', fg='black', font=100, bg='#D3B7B7')
lab1.place(x=200, y=7)

lab2 = tk.Label(text='we believe in creating a warm and welcoming space where friends, family', fg='black', font=100, bg='#D3B7B7')
lab2.place(x=60, y=50)


lab3 = tk.Label(text='colleagues can come together to enjoy great coffee, delicious food and breakfast', fg='black', font=100, bg='#D3B7B7')
lab3.place(x=20, y=100)


lab4 = tk.Label(text='Founded in [2002] our cafe has always been driven by passion for excellence & dream', fg='black', font=100, bg='#D3B7B7')
lab4.place(x=1, y=150)


lab5 = tk.Label(text='We started with a simple dream – to serve the best coffee in town from since local spot', fg='black', font=100, bg='#D3B7B7')
lab5.place(x=1, y=200)


lab1 = tk.Label(text='grown into a beloved local spot known for our atmosphere .', fg='black', font=100, bg='#D3B7B7')
lab1.place(x=90, y=250)



def back():
    d=messagebox.askquestion("","Do You Want To Go Back")
    if d == 'yes':
        tim.destroy()
        os.system("python menu.py")


btn2 = tk.Button(tim, text='Back', fg='black', font=('bold', 15), bg='#D3B7B7',command=back)
btn2.place(x=250, y=320)


tim.title("MyApp")
tim.iconbitmap('python.ico')  
tim.wm_minsize(600,800)
tim.mainloop()