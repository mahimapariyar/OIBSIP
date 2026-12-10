
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import math
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# Connect to database and create table
def connect_db():

    con = sqlite3.connect("bmi_records.db")
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS bmi_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            age INTEGER,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            record_date TEXT NOT NULL
        )
    """)

    con.commit()
    return con


# Calculate BMI
def calculate_bmi(weight, height):
    return weight / (height * height)


# Find BMI category
def get_category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


# Calculate BMI and save details
def save_record():

    name = name_entry.get().strip()

    try:
        age = int(age_entry.get())
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if not name:
            messagebox.showerror("Error", "Please enter your name.")
            return

        if age < 1 or age > 120:
            messagebox.showerror("Error", "Please enter a valid age.")
            return

        if not math.isfinite(weight) or not math.isfinite(height):
            messagebox.showerror("Error", "Enter valid numbers.")
            return

        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Weight and height must be greater than zero.")
            return

        # Calculate BMI and category
        bmi = calculate_bmi(weight, height)
        category = get_category(bmi)

        # Save data in database
        con = connect_db()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO bmi_history
            (username, age, weight, height, bmi, category, record_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            name,
            age,
            weight,
            height,
            bmi,
            category,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        con.commit()
        con.close()

        # Display result
        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}",
            fg=category_colors[category]
        )

        load_history()

        messagebox.showinfo("Success", "BMI record saved!")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid age, weight and height."
        )

    except sqlite3.Error as e:
        messagebox.showerror("Database Error", str(e))


# Show previous BMI records
def load_history():

    name = name_entry.get().strip()

    # Remove old table entries
    for item in history_table.get_children():
        history_table.delete(item)

    if not name:
        return

    try:
        con = connect_db()
        cur = con.cursor()

        cur.execute("""
            SELECT age, weight, height, bmi, category, record_date
            FROM bmi_history
            WHERE username = ?
            ORDER BY id DESC
        """, (name,))

        records = cur.fetchall()
        con.close()

        # Add records to table
        for row in records:
            history_table.insert("", tk.END, values=row)

    except sqlite3.Error as e:
        messagebox.showerror("Database Error", str(e))


# Show BMI graph
def show_chart():

    name = name_entry.get().strip()

    if not name:
        messagebox.showerror("Error", "Please enter your name first.")
        return

    try:
        con = connect_db()
        cur = con.cursor()

        cur.execute("""
            SELECT record_date, bmi
            FROM bmi_history
            WHERE username = ?
            ORDER BY id
        """, (name,))

        records = cur.fetchall()
        con.close()

        if not records:
            messagebox.showinfo("Information", "No BMI records found.")
            return

        dates = [row[0] for row in records]
        bmi_values = [row[1] for row in records]

        # Open a new window for graph
        chart = tk.Toplevel(root)
        chart.title("My BMI Trend")
        chart.geometry("650x400")

        fig = Figure(figsize=(7, 4), dpi=100)
        ax = fig.add_subplot(111)

        ax.plot(dates, bmi_values, marker="o")

        ax.set_title("BMI History of " + name)
        ax.set_xlabel("Date")
        ax.set_ylabel("BMI")
        ax.grid(True)

        fig.autofmt_xdate()

        canvas = FigureCanvasTkAgg(fig, master=chart)
        canvas.draw()

        canvas.get_tk_widget().pack(
            fill=tk.BOTH,
            expand=True
        )

    except sqlite3.Error as e:
        messagebox.showerror("Database Error", str(e))


# Main window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("800x700")
root.configure(bg="white")


# Colors for BMI categories
category_colors = {
    "Underweight": "blue",
    "Normal": "green",
    "Overweight": "orange",
    "Obese": "red"
}


# Application heading
title = tk.Label(
    root,
    text="BMI CALCULATOR",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#383a42"
)
title.pack(pady=15)


# Input section
form = tk.Frame(root, bg="white")
form.pack(pady=10)


# Name
tk.Label(form, text="Name:", bg="white").grid(
    row=0, column=0, padx=10, pady=8, sticky="w"
)

name_entry = tk.Entry(form, width=25)
name_entry.grid(row=0, column=1, padx=10, pady=8)


# Age
tk.Label(form, text="Age:", bg="white").grid(
    row=1, column=0, padx=10, pady=8, sticky="w"
)

age_entry = tk.Entry(form, width=25)
age_entry.grid(row=1, column=1, padx=10, pady=8)


# Weight
tk.Label(form, text="Weight (kg):", bg="white").grid(
    row=2, column=0, padx=10, pady=8, sticky="w"
)

weight_entry = tk.Entry(form, width=25)
weight_entry.grid(row=2, column=1, padx=10, pady=8)


# Height
tk.Label(form, text="Height (m):", bg="white").grid(
    row=3, column=0, padx=10, pady=8, sticky="w"
)

height_entry = tk.Entry(form, width=25)
height_entry.grid(row=3, column=1, padx=10, pady=8)


# Calculate button
calculate_btn = tk.Button(
    root,
    text="Calculate & Save",
    command=save_record,
    bg="#1f3c88",
    fg="white",
    font=("Arial", 11, "bold")
)
calculate_btn.pack(pady=10)


# Display BMI result
result_label = tk.Label(
    root,
    text="Enter your details to calculate BMI",
    font=("Arial", 14, "bold"),
    bg="#f0f4f8"
)
result_label.pack(pady=10)


# History and graph buttons
buttons = tk.Frame(root, bg="#f0f4f8")
buttons.pack(pady=5)


history_btn = tk.Button(
    buttons,
    text="View History",
    command=load_history
)
history_btn.grid(row=0, column=0, padx=8)


chart_btn = tk.Button(
    buttons,
    text="Show BMI Trend",
    command=show_chart
)
chart_btn.grid(row=0, column=1, padx=8)


# BMI history table
history_table = ttk.Treeview(
    root,
    columns=(
        "Age",
        "Weight",
        "Height",
        "BMI",
        "Category",
        "Date"
    ),
    show="headings",
    height=10
)


for col in ("Age", "Weight", "Height", "BMI", "Category", "Date"):

    history_table.heading(col, text=col)
    history_table.column(col, width=120)


history_table.pack(
    padx=15,
    pady=15,
    fill=tk.BOTH,
    expand=True
)


# Start the application
root.mainloop()
