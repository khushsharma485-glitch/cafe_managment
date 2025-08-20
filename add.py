import tkinter as tk
import pymysql as sql
from tkinter import messagebox
from  tkinter import *
import os


vin = tk.Tk()
vin.title("add")


conn =sql.connect(host='localhost',user='root',password='',port=3306, database='cafe')
conn
cur =conn.cursor()
print(conn)
print(cur)

file= PhotoImage(file="haring1.png")
label= tk.Label(vin,image=file,width=800, height=600)
label.place(x=1,y=1)


def fun():
     EmpId=en.get()
     Name=en1.get()    
     Phone=en2.get()
     Gender=en3.get()
     Address=en4.get()
     cmd=f"insert into employee values('{en.get()}','{en1.get()}','{en2.get()}','{en3.get()}', '{en4.get()}')"
     cur.execute(cmd)
     conn.commit() 
     employee = cur.execute(cmd)


def out():
    rs=messagebox.askquestion("","Do You Want To Close")
    if rs == 'yes':
        vin.destroy()
        os.system("python menu.py")
     
       
lb=tk.Label(vin,text='ADD EMPLOYE RECORD',fg='black',height=2, width=30)
lb.place(x=200,y=10)

lb1=tk.Label(vin,text='Personal Details',fg='black',height=2, width=20)
lb1.place(x=10,y=70)

lb2=tk.Label(vin,text='Emp ID',fg='black',height=2, width=20,bg='#D3B7B7')
lb2.place(x=10,y=110)

en=tk.Entry(vin, width=20, bg='#D3B7B7',fg='black')
en.place(x=200,y=110)

lb3=tk.Label(vin,text='Name',fg='black',height=2, width=20,bg='#D3B7B7')
lb3.place(x=10,y=150)

en1=tk.Entry(vin, width=20, bg='#D3B7B7',fg='black')
en1.place(x=200,y=150)


lb4=tk.Label(vin,text='Phone',fg='black',height=2, width=20,bg='#D3B7B7')
lb4.place(x=10,y=190)


en2=tk.Entry(vin, width=20, bg='#D3B7B7',fg='black')
en2.place(x=200,y=190)


lb5=tk.Label(vin,text='Gender',fg='black',height=2, width=20,bg='#D3B7B7')
lb5.place(x=10,y=230)

en3=tk.Entry(vin, width=20, bg='#D3B7B7',fg='black')
en3.place(x=200,y=230)


lb6=tk.Label(vin,text='Address',fg='black',height=2, width=20,bg='#D3B7B7')
lb6.place(x=10,y=270)

en4=tk.Entry(vin, width=20, bg='#D3B7B7',fg='black')
en4.place(x=200,y=270)


cb1=IntVar()
select=Checkbutton(vin,text='I accept all terms and condition',offvalue=0,variable=cb1)
select.place(x=50,y=355)


lb7=tk.Label(vin,text='Terms&Condition',fg='black',height=2, width=20,bg='#D3B7B7')
lb7.place(x=30,y=310)

def submit():
    if cb1.get()==0:
        messagebox.showwarning("Warning","Accept terms and condition")
    else:
        fun()    
bt=tk.Button(vin,text ='Add' , bg='black', height=2, width=30, fg='white',command=submit )
bt.place(x=20,y=400)


bt=tk.Button(vin,text ='Cancel' , bg='black', height=2, width=30, fg='white',command=out)
bt.place(x=400,y=400)


vin.iconbitmap('python.ico')  
vin.wm_minsize(800, 600)
vin.resizable(1,1)
vin.mainloop()
