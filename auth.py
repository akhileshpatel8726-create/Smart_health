import tkinter as tk
from tkinter import messagebox
from database import get_connection

class LoginWindow:
    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success
        self.root.title("Smart Health Monitoring System - Login")
        self.root.geometry("400x300")
        self.root.config(bg="#e8f0fe")

        tk.Label(root, text="Login", font=("Arial", 18, "bold"), bg="#e8f0fe").pack(pady=20)

        tk.Label(root, text="Username", bg="#e8f0fe").pack()
        self.username_entry = tk.Entry(root, width=30)
        self.username_entry.pack(pady=5)

        tk.Label(root, text="Password", bg="#e8f0fe").pack()
        self.password_entry = tk.Entry(root, width=30, show="*")
        self.password_entry.pack(pady=5)

        tk.Button(root, text="Login", width=20, bg="#4caf50", fg="white", command=self.login).pack(pady=10)
        tk.Button(root, text="Register", width=20, bg="#2196f3", fg="white", command=self.open_register).pack()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()
        conn.close()

        if user:
            messagebox.showinfo("Success", "Login successful")
            self.root.destroy()
            self.on_success()
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def open_register(self):
        reg = tk.Toplevel(self.root)
        reg.title("Register")
        reg.geometry("400x300")
        reg.config(bg="#fff3e0")

        tk.Label(reg, text="Register New User", font=("Arial", 16, "bold"), bg="#fff3e0").pack(pady=15)

        tk.Label(reg, text="Full Name", bg="#fff3e0").pack()
        full_name = tk.Entry(reg, width=30)
        full_name.pack(pady=5)

        tk.Label(reg, text="Username", bg="#fff3e0").pack()
        username = tk.Entry(reg, width=30)
        username.pack(pady=5)

        tk.Label(reg, text="Password", bg="#fff3e0").pack()
        password = tk.Entry(reg, width=30, show="*")
        password.pack(pady=5)

        def register_user():
            try:
                conn = get_connection()
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO users (full_name, username, password) VALUES (?, ?, ?)",
                    (full_name.get(), username.get(), password.get())
                )
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "User registered successfully")
                reg.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Registration failed: {e}")

        tk.Button(reg, text="Register", bg="#ff9800", fg="white", command=register_user).pack(pady=15)