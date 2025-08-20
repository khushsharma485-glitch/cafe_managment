import tkinter as tk
from tkinter import ttk

# Function to simulate progress
def start_progress():
    progress['value'] = 5
    root.update_idletasks()
    for i in range(101):
        progress['value'] = i
        root.update_idletasks()
        root.after(50)  # Adjust the delay to control the speed of the progress bar


root = tk.Tk()
root.title("Progress Bar Example")
root.geometry("300x200")


progress = ttk.Progressbar(root, orient="horizontal", length=200, mode="determinate")
progress.pack(pady=20)


start_button = tk.Button(root, text="Start Progress")
start_button.pack(pady=10)


root.mainloop()
