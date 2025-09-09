# Import required modules
import tkinter as tk
import random
import string
import tkinter.font as tkFont

# Create the main application window
root = tk.Tk()
root.title("Passwortgenerator")  # Set window title
root.geometry("400x300")         # Set window size
root.option_add("*Font", tkFont.Font(family="Arial", size=64))  # Set default font

# Variable to store password length
len_var = tk.IntVar(value=8)

# Add label and spinbox for password length selection
tk.Label(root, text="Länge:").pack(pady=(10, 0))
tk.Spinbox(root, from_=4, to=32, textvariable=len_var, width=5).pack()

# Entry widget to display generated password
out = tk.Entry(root, width=25, justify="center")
out.pack(pady=8)

# Function to generate password
def gen():
    n = int(len_var.get())  # Get desired password length
    zeichen = string.ascii_letters + string.digits  # Allowed characters
    pwd = ""
    for i in range(n):
        pwd += random.choice(zeichen)  # Add random character
    out.delete(0, "end")  # Clear previous password
    out.insert(0, pwd)     # Display new password

# Function to copy password to clipboard
def copy():
    root.clipboard_clear()           # Clear clipboard
    root.clipboard_append(out.get()) # Copy password

# Buttons for generating and copying password
tk.Button(root, text="Generieren", command=gen).pack(pady=4)
tk.Button(root, text="Kopieren", command=copy).pack()

# Start the Tkinter event loop
root.mainloop()
