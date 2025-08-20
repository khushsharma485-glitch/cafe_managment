import tkinter as  tk
import pymysql as sql
from tkinter import messagebox
from  tkinter import *
from tkinter import ttk
from tkcalendar import Calendar
import os


sim= tk.Tk()




def on_date_selected(event):
    selected_date = cal.selection_get()
    print(f"Selected date: {selected_date}")
    date_label.config(text=f"Selected Date: {selected_date}")




cal = Calendar(sim, selectmode='day', year=2024, month=12, day=22)
cal.pack(pady=20)


cal.bind("<<CalendarSelected>>", on_date_selected)


date_label = tk.Label(sim, text="Selected Date: None", font=("Helvetica", 14))
date_label.pack(pady=20)





sim.title("MyApp")
sim.iconbitmap('python.ico')  
sim.wm_minsize(810,500)
sim.mainloop()