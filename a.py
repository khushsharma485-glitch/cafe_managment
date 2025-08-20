import tkinter as tk
from datetime import datetime
import pymysql as sql
from  tkinter import *
from tkinter import messagebox

def update_time():
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    time_label.config(text=time)
    time_label.after(1000, update_time)

def connect_db():
    try:
        conn = sql.connect(host='localhost',user='root',password='',database='cafe')
        return conn
    except sql.connect.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return None

def log():
    username = entry.get()
    time= datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if not username:
        messagebox.showwarning("Input Error", "Please enter a username")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO time (username,time) VALUES (%s, %s)", (username , time))
            conn.commit()
            messagebox.showinfo("Success", "Interaction logged successfully")
        except sql.connect.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            cursor.close()
            conn.close()


root = tk.Tk()
root.title("Date and Time Display with MySQL")
root.geometry("400x200")


file= PhotoImage(file="lllll.png")
label= tk.Label(root,image=file,width=600, height=800)
label.place(x=1,y=1)


time_label = tk.Label(root, font=("Helvetica", 24), fg="blue")
time_label.pack(pady=10)


label = tk.Label(root, text="Username:")
label.pack(pady=5)
entry = tk.Entry(root, width=30)
entry.pack(pady=5)


button = tk.Button(root, text="Log Interaction", command=log)
button.pack(pady=10)

update_time()

root.wm_minsize(600,800)
root.mainloop()
