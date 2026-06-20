import tkinter as tk
from database import init_db
from auth import LoginWindow
from dashboard import Dashboard

def open_dashboard():
    root = tk.Tk()
    Dashboard(root)
    root.mainloop()

if __name__ == "__main__":
    init_db()
    login_root = tk.Tk()
    LoginWindow(login_root, open_dashboard)
    login_root.mainloop()