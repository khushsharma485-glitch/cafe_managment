import tkinter as  tk
import pymysql as sql
from tkinter import messagebox
from  tkinter import *
from tkinter import ttk
from tkcalendar import Calendar
import os


conn =sql.connect(host='localhost',user='root',password='',port=3306, database='cafe')
conn
cur =conn.cursor()
print(conn)
print(cur)

sim= tk.Tk()


file= PhotoImage(file="open1.png")
label= tk.Label(sim,image=file,width=810, height=500)
label.place(x=1,y=1)




def fun():
    Name=en1.get()    
    Phone=en2.get()
    Gender=en3.get()
    date=en4.get()
    cmd=f"insert into booking values('{en1.get()}','{en2.get()}','{en3.get()}','{en4.get()}')"
    cur.execute(cmd)
    conn.commit() 
    booking = cur.execute(cmd)



def out():
    rs=messagebox.askquestion("","Do You Want To Close")
    if rs == 'yes':
        sim.destroy()
        os.system("python menu.py")    



lb3=tk.Label(sim,text='Name',fg='black',height=2, width=20,bg='#D3B7B7')
lb3.place(x=10,y=150)

en1=tk.Entry(sim, width=20, bg='#D3B7B7',fg='black')
en1.place(x=200,y=150)


lb4=tk.Label(sim,text='Phone',fg='black',height=2, width=20,bg='#D3B7B7')
lb4.place(x=10,y=190)


en2=tk.Entry(sim, width=20, bg='#D3B7B7',fg='black')
en2.place(x=200,y=190)


lb5=tk.Label(sim,text='Gender',fg='black',height=2, width=20,bg='#D3B7B7')
lb5.place(x=10,y=230)

en3=tk.Entry(sim, width=20, bg='#D3B7B7',fg='black')
en3.place(x=200,y=230)



lb6=tk.Label(sim,text='date',fg='black',height=2, width=20,bg='#D3B7B7')
lb6.place(x=10,y=280)

en4=tk.Entry(sim, width=20, bg='#D3B7B7',fg='black')
en4.place(x=200,y=280)


bt=tk.Button(sim,text ='Submit' , bg='black', height=2, width=30, fg='white',command=fun )
bt.place(x=20,y=400)


bt=tk.Button(sim,text ='Cancel' , bg='black', height=2, width=30, fg='white',command=out)
bt.place(x=400,y=400)



sim.title("MyApp")
sim.iconbitmap('python.ico')  
sim.wm_minsize(810,500)
sim.mainloop()