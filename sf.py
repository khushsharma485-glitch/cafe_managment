import tkinter as tk

def sum():
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result = num1 + num2
        result_label.config(text=f"Result: {result}")
    


root = tk.Tk()
root.title("Sum Calculator")
root.geometry("300x200")

label1 = tk.Label(root, text="Enter first number:")
label1.pack(pady=5)
entry1 = tk.Entry(root, width=20)
entry1.pack(pady=5)

label2 = tk.Label(root, text="Enter second number:")
label2.pack(pady=5)
entry2 = tk.Entry(root, width=20)
entry2.pack(pady=5)


calculate_button = tk.Button(root, text="Calculate Sum", command=sum)
calculate_button.pack(pady=10)

result_label = tk.Label(root, text="Result: ")
result_label.pack(pady=10)


root.mainloop()
