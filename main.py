import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        birth_date = date(year, month, day)
        today = date.today()

        # Calculate age
        age = today.year - birth_date.year

        # Adjust if birthday hasn't occurred yet this year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        result_label.config(text=f"Your Age is: {age} years")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers!")

# Create window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")

# Labels and Entries
tk.Label(root, text="Enter Birth Day:").pack()
entry_day = tk.Entry(root)
entry_day.pack()

tk.Label(root, text="Enter Birth Month:").pack()
entry_month = tk.Entry(root)
entry_month.pack()

tk.Label(root, text="Enter Birth Year:").pack()
entry_year = tk.Entry(root)
entry_year.pack()

# Button
tk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=10)

# Result Label
result_label = tk.Label(root, text="")
result_label.pack()

# Run app
root.mainloop()
