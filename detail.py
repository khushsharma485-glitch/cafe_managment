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

pin = tk.Tk()


file= PhotoImage(file="image.png")
label= tk.Label(pin,image=file,width=700, height=700)
label.place(x=1,y=1)
pin.title("signup")
pin.config(bg='pink')

pin.title("MyApp")
pin.iconbitmap('python.ico')

trv = ttk.Treeview(pin, columns=(1,2,3,4,5),height=15,  show="headings")

trv.column(1, anchor=CENTER, stretch=NO, width=100)
trv.column(2, anchor=CENTER, stretch=NO, width=100)
trv.column(3, anchor=CENTER, stretch=NO, width=100)
trv.column(4, anchor=CENTER, stretch=NO, width=100)
trv.column(5, anchor=CENTER, stretch=NO, width=100)

trv.heading(1, text="EmpId")
trv.heading(2, text="Name")
trv.heading(3, text="Phone")
trv.heading(4, text="Gender")
trv.heading(5, text="Adress")


def back():
    d=messagebox.askquestion("","Do You Want To Go Back")
    if d == 'yes':
        pin.destroy()
        os.system("python menu.py")


def search():
    EmpId=ent.get()
    if EmpId =="":
        messagebox.showwarning("","plaese enter ID")
    s=messagebox.askquestion("","Do You Want Search") 
    if s == 'yes': 
        cmd=f"select * from employee where EmpId='{EmpId}'"
        cur.execute(cmd)
        employee = cur.fetchall()
        for i in employee:
            trv.insert('','end',value=(i[0],i[1],i[2],i[3],i[4]))
        conn.commit()



btn = tk.Button(pin, text="SEARCH RECORDS", bg='pink', height=5, width=20, fg='black',command=search)
btn.place(x=520,y=200)


btn = tk.Button(pin, text="BACK", bg='pink', height=5, width=20, fg='black',command=back)
btn.place(x=520,y=350)

label_password = tk.Label(pin, text="ENTER ID")
label_password.place(x=520,y=80)

ent = tk.Entry(pin)
ent.place(x=520,y=110)
 
 

trv.place(x=0,y=300)
trv.grid(row=0, column=0)
pin.title("MyApp")
pin.iconbitmap('python.ico')  
pin.wm_minsize(700,500)
pin.mainloop()