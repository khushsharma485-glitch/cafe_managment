
import tkinter as tk
import pymysql as sql
from tkinter import *
from tkinter import messagebox
import os

lim = tk.Tk()
#lim.config(bg='gray')



file= PhotoImage(file="mmm.png")
label= tk.Label(lim,image=file,width=680, height=800)
label.place(x=1,y=1)   


def demo():
    lim.destroy()
    os.system("python delete.py")


def dem():
    lim.destroy()
    os.system("python add.py")  


def fun():
    lim.destroy()
    os.system("python detail.py") 


def funn():
    lim.destroy()
    os.system("python booking.py")    


def his():
    lim.destroy()
    os.system("python his.py")        


my_menu = Menu(lim)
lim.config(menu=my_menu)

file_menu = Menu(my_menu)
my_menu.add_cascade(label="EMPLOYEE", menu=file_menu)
file_menu.add_cascade(label="ADD EMPLOYEE", command=dem)
file_menu.add_cascade(label="DELETE EMPLOYEE", command=demo)
file_menu.add_cascade(label="EMPLOYEE DETAIL", command=fun)

edit_menu = Menu(my_menu)
my_menu.add_cascade(label="SERVICE", menu=edit_menu)
edit_menu.add_cascade(label="ONLINE BOOKING", command=funn)
edit_menu.add_cascade(label="BOOK TABLE",command=funn)
edit_menu.add_cascade(label="ANNIVERSARY", command=funn)
edit_menu.add_cascade(label="RETIREMENT FUNCTION", command=funn)



edit_menu = Menu(my_menu)
my_menu.add_cascade(label="ABOUT", menu=edit_menu)
edit_menu.add_cascade(label="OUR HISTORY", command=his)



lim.wm_minsize(680, 800)
lim.resizable(1,1)
lim.mainloop()