
import tkinter as tk
from tkinter import messagebox
import string
import secrets
import pyperclip


# Character options for password
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
symbols = string.punctuation

unwanted_chars = "0O1l"


# Function to generate password
def generate_password():

    try:
        length = int(length_box.get())

        if length < 8:
            messagebox.showerror("Error", "Password must have at least 8 characters.")
            return

        choices = []

        if upper_var.get():
            choices.append(uppercase)

        if lower_var.get():
            choices.append(lowercase)

        if number_var.get():
            choices.append(numbers)

        if symbol_var.get():
            choices.append(symbols)

        if len(choices) < 2:
            messagebox.showerror("Error", "Please select at least two options.")
            return

        # Remove confusing characters if checkbox is selected
        if exclude_var.get():
            choices = [
                ''.join(c for c in group if c not in unwanted_chars)
                for group in choices
            ]

        all_chars = ''.join(choices)

        # Pick one character from each selected option
        password = []

        for group in choices:
            password.append(secrets.choice(group))

        # Add remaining random characters
        while len(password) < length:
            password.append(secrets.choice(all_chars))

        # Mix the characters
        secrets.SystemRandom().shuffle(password)

        final_password = ''.join(password)

        # Show password in the entry box
        password_box.config(state="normal")
        password_box.delete(0, tk.END)
        password_box.insert(0, final_password)
        password_box.config(state="readonly")

        # Check password strength
        check_strength(length, len(choices))

        # Copy password automatically
        try:
            pyperclip.copy(final_password)
            copy_status.config(text="Password copied!", fg="green")
        except pyperclip.PyperclipException:
            copy_status.config(text="Could not copy password.", fg="red")

        # Add password to recent history
        history.insert(0, final_password)

        if history.size() > 5:
            history.delete(5, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid password length.")


# Function to check password strength
def check_strength(length, options):

    if length >= 16 and options >= 3:
        result = "Strong"
        color = "green"

    elif length >= 12 and options >= 2:
        result = "Medium"
        color = "orange"

    else:
        result = "Weak"
        color = "red"

    strength.config(text="Password Strength: " + result, fg=color)


# Copy password manually
def copy_password():

    value = password_box.get()

    if value == "":
        messagebox.showwarning("Warning", "Generate a password first.")
        return

    try:
        pyperclip.copy(value)
        copy_status.config(text="Password copied!", fg="green")

    except pyperclip.PyperclipException:
        messagebox.showerror("Error", "Unable to copy password.")


# Clear recent password history
def clear_history():
    history.delete(0, tk.END)


# Main window
root = tk.Tk()
root.title("My Password Generator")
root.geometry("550x650")
root.configure(bg="#f0f4f8")
root.resizable(False, False)


# Heading
heading = tk.Label(
    root,
    text="RANDOM PASSWORD GENERATOR",
    font=("Arial", 18, "bold"),
    bg="#f0f4f8",
    fg="#1f3c88"
)
heading.pack(pady=20)


# Password length
length_label = tk.Label(
    root,
    text="Password Length:",
    font=("Arial", 11),
    bg="#f0f4f8"
)
length_label.pack()

length_box = tk.Spinbox(
    root,
    from_=8,
    to=64,
    width=10,
    font=("Arial", 12)
)
length_box.delete(0, tk.END)
length_box.insert(0, "16")
length_box.pack(pady=8)


# Character selection
option_label = tk.Label(
    root,
    text="Choose Character Types:",
    font=("Arial", 12, "bold"),
    bg="#f0f4f8"
)
option_label.pack(pady=10)


upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)


tk.Checkbutton(
    root, text="Uppercase Letters (A-Z)",
    variable=upper_var, bg="#f0f4f8"
).pack(anchor="w", padx=150)

tk.Checkbutton(
    root, text="Lowercase Letters (a-z)",
    variable=lower_var, bg="#f0f4f8"
).pack(anchor="w", padx=150)

tk.Checkbutton(
    root, text="Numbers (0-9)",
    variable=number_var, bg="#f0f4f8"
).pack(anchor="w", padx=150)

tk.Checkbutton(
    root, text="Symbols (!@#$...)",
    variable=symbol_var, bg="#f0f4f8"
).pack(anchor="w", padx=150)


# Exclude similar looking characters
exclude_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    root,
    text="Exclude confusing characters (0, O, 1, l)",
    variable=exclude_var,
    bg="#f0f4f8"
).pack(pady=12)


# Generate button
generate_btn = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    bg="#1f3c88",
    fg="white",
    font=("Arial", 12, "bold"),
    width=22
)
generate_btn.pack(pady=12)


# Password output
output_label = tk.Label(
    root,
    text="Generated Password:",
    font=("Arial", 11, "bold"),
    bg="#f0f4f8"
)
output_label.pack(pady=5)


password_box = tk.Entry(
    root,
    width=38,
    font=("Arial", 12),
    justify="center",
    state="readonly"
)
password_box.pack(pady=8)


# Password strength
strength = tk.Label(
    root,
    text="Password Strength: Not Generated",
    font=("Arial", 11, "bold"),
    bg="#f0f4f8"
)
strength.pack(pady=8)


# Copy button
copy_btn = tk.Button(
    root,
    text="Copy to Clipboard",
    command=copy_password,
    bg="#16803c",
    fg="white",
    font=("Arial", 10, "bold"),
    width=20
)
copy_btn.pack(pady=5)


copy_status = tk.Label(
    root,
    text="",
    font=("Arial", 9),
    bg="#f0f4f8"
)
copy_status.pack(pady=5)


# Recent password history
history_label = tk.Label(
    root,
    text="Recent Passwords (Last 5):",
    font=("Arial", 11, "bold"),
    bg="#f0f4f8"
)
history_label.pack(pady=8)


history = tk.Listbox(
    root,
    width=45,
    height=5,
    font=("Arial", 10)
)
history.pack(pady=5)


# Clear history button
clear_btn = tk.Button(
    root,
    text="Clear History",
    command=clear_history
)
clear_btn.pack(pady=5)


# Keep the window running
root.mainloop()
