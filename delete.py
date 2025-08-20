import tkinter as tk
import pymysql as sql
from tkinter import *
from tkinter import messagebox
import os

kim = tk.Tk()
#kim.iconbitmap('python.ico')
kim.config(bg='#F6E6E6')

file= PhotoImage(file="deleteimage.png")
label= tk.Label(kim,image=file,width=900, height=750)
label.place(x=0,y=0)




conn =sql.connect(host='localhost',user='root',password='',port=3306, database='cafe')
conn
cur =conn.cursor()
print(conn)
print(cur)

def back():
    d=messagebox.askquestion("","Do You Want To Go Back")
    if d == 'yes':
        kim.destroy()
        os.system("python menu.py")


def delete():
    EmpId=e.get() 
    a=messagebox.askquestion("","Do You Want To delete employee")
    if a == 'yes':
        cmd=f"delete from employee where EmpId='{EmpId}'" 
        cur.execute(cmd)
        conn.commit()      

 
label_username = tk.Label(kim, text="DELETE RECORDS")
label_username.place(x=100,y=10)

label_password = tk.Label(kim, text="ENTER ID")
label_password.place(x=20,y=70)
e = tk.Entry(kim)
e.place(x=100,y=70)

button_register = tk.Button(kim, text="DELETE", bg='#D3B7B7', height=5, width=10, fg='black',command=delete)
button_register.place(x=20,y=160)


button_register1 = tk.Button(kim, text="BACK", bg='#D3B7B7', height=5, width=10, fg='black',command=back)
button_register1.place(x=150,y=160)


kim.wm_minsize(900, 754)
kim.resizable(1,1)
kim.mainloop()

