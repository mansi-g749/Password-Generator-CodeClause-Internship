import random
import string
import tkinter as tk
from tkinter import ttk, messagebox

# Function to create password
def create_password():
    try:
        length = int(password_length.get())
    except:
        messagebox.showerror("Error", "Please enter a valid number")
        return

    characters = ""

    # Based on user choice add characters
    if var_lower.get():
        characters += string.ascii_lowercase
    if var_upper.get():
        characters += string.ascii_uppercase
    if var_numbers.get():
        characters += string.digits
    if var_symbols.get():
        characters += "!@#$%^&*?<>"

    if characters == "":
        messagebox.showwarning("Warning", "Please select at least one character type.")
        return

    # Generate password
    generated = "".join(random.choice(characters) for i in range(length))
    password_text.set(generated)


# Copy password function
def copy_password():
    pwd = password_text.get()
    if pwd:
        root.clipboard_clear()
        root.clipboard_append(pwd)
        messagebox.showinfo("Copied", "Password copied to clipboard")


# Main window
root = tk.Tk()
root.title("Password Generator")
root.geometry("350x260")

# Variables
password_text = tk.StringVar()
password_length = tk.StringVar(value="12")

var_lower = tk.BooleanVar(value=True)
var_upper = tk.BooleanVar(value=True)
var_numbers = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

# UI Layout
ttk.Label(root, text="Password Length:").pack(pady=5)
ttk.Entry(root, textvariable=password_length, width=10).pack()

ttk.Checkbutton(root, text="Lowercase Letters", variable=var_lower).pack(anchor="w", padx=20)
ttk.Checkbutton(root, text="Uppercase Letters", variable=var_upper).pack(anchor="w", padx=20)
ttk.Checkbutton(root, text="Numbers", variable=var_numbers).pack(anchor="w", padx=20)
ttk.Checkbutton(root, text="Symbols", variable=var_symbols).pack(anchor="w", padx=20)

ttk.Button(root, text="Generate Password", command=create_password).pack(pady=10)
ttk.Entry(root, textvariable=password_text, width=30).pack()

ttk.Button(root, text="Copy", command=copy_password).pack(pady=5)

root.mainloop()