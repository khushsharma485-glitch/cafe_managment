import tkinter as tk
from tkinter import ttk
from datetime import datetime
from tkinter import *
from tkinter import messagebox
import time
import os

root = tk.Tk()
root.withdraw()  


vik = tk.Toplevel()
vik.title("cafe")
vik.wm_minsize(570, 680)
vik.config(bg='skyblue')



file= PhotoImage(file="well.png")
label= tk.Label(vik,image=file,width=570, height=680)    
label.place(x=1,y=1)




progress = ttk.Progressbar(vik, orient="horizontal", length=300, mode="determinate")
progress.place(x=120,y=400)



def main_window():
    vik.destroy()
    os.system("python page.py")
    


def update_progress():
    for i in range(101):
        progress['value'] = i
        vik.update_idletasks()
        time.sleep(0.06)  
    main_window()


vik.after(100, update_progress)
vik.iconbitmap('python.ico') 



root.mainloop()
