import tkinter as tk
from tkinter import messagebox
import mysql.connector
from PIL import Image, ImageTk
import first_window  # to open the next search window after login


def show_login_page():
    login_root = tk.Tk()
    login_root.title("Login Page")

    screen_width = login_root.winfo_screenwidth()
    screen_height = login_root.winfo_screenheight()
    login_root.geometry(f"{screen_width}x{screen_height}+0+0")

    # Load background image
    bg_image = Image.open("C:/Users/ADMIN/Desktop/bibiloseek/assets/sanj4.png")
    bg_image = bg_image.resize((screen_width, screen_height))
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(login_root, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    # Create simple login form
    tk.Label(login_root, text="Username:", font=("Helvetica", 20, "bold"), bg="lightblue").pack(pady=20)
    username_entry = tk.Entry(login_root, font=("Helvetica", 18))
    username_entry.pack(pady=10)

    tk.Label(login_root, text="Password:", font=("Helvetica", 20, "bold"), bg="lightblue").pack(pady=20)
    password_entry = tk.Entry(login_root, font=("Helvetica", 18), show="*")
    password_entry.pack(pady=10)

    def verify_login():
        username = username_entry.get()
        password = password_entry.get()
        if username == "admin" and password == "admin":  # Example check
            messagebox.showinfo("Success", "Login successful!")
            login_root.destroy()
            first_window.show_first_page()  # Move to main library window
        else:
            messagebox.showerror("Invalid", "Incorrect username or password")

    login_button = tk.Button(login_root, text="Login", font=("Helvetica", 18, "bold"), bg="green", fg="white",
                             command=verify_login)
    login_button.pack(pady=40)

    login_root.mainloop()
