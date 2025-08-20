import tkinter as tk
from tkcalendar import Calendar
from datetime import datetime
from  tkinter import *
import pymysql as sql
from tkinter import messagebox
import os

def connect_db():
    try:
        conn = sql.connect(
            host='localhost',
            user='root',
            password='',
            database='cafe'
        )
        return conn
    except sql.connect.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return None




def log_date():
    date = cal.selection_get()
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO date (date) VALUES (%s)", (date,))
            conn.commit()
            messagebox.showinfo("Success", "Date logged successfully")
        except sql.connect.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            cursor.close()
            conn.close()


def back():
    d=messagebox.askquestion("","Do You Want To Go Back")
    if d == 'yes':
        root.destroy()
        os.system("python booking.py")            


root = tk.Tk()
root.title("Calendar with MySQL")
root.geometry("400x400")


file= PhotoImage(file="lllll.png")
label= tk.Label(root,image=file,width=600, height=800)
label.place(x=1,y=1)

cal = Calendar(root, selectmode='day', year=2024, month=12, day=22)
cal.pack(pady=20)


log_button = tk.Button(root, text="submit", fg='black', font=('bold', 15), bg='#D3B7B7', command=log_date)
log_button.pack(pady=10)


log_button1 = tk.Button(root, text="Back", fg='black', font=('bold', 15), bg='#D3B7B7', command=back)
log_button1.pack(pady=10)


root.wm_minsize(600,800)
root.mainloop()