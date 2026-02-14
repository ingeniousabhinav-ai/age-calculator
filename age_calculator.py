import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def calculate_age():
    try:
        dob_str = entry_dob.get()
        dob = datetime.strptime(dob_str, "%d/%m/%Y")
        today = datetime.today()

        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1
            days += 30

        if months < 0:
            years -= 1
            months += 12

        result_label.config(
            text=f"Age: {years} Years, {months} Months, {days} Days"
        )

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter date in DD/MM/YYYY format")

# Create main window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x250")
root.resizable(False, False)

# Title
title_label = tk.Label(root, text="Age Calculator", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# DOB Label
dob_label = tk.Label(root, text="Enter Date of Birth (DD/MM/YYYY):")
dob_label.pack()

# Entry
entry_dob = tk.Entry(root, width=25)
entry_dob.pack(pady=5)

# Button
calc_button = tk.Button(root, text="Calculate Age", command=calculate_age)
calc_button.pack(pady=10)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Run
root.mainloop()
