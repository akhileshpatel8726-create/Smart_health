import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection

class DoctorFrame:
    def __init__(self, parent, refresh_callback):
        self.refresh_callback = refresh_callback
        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Doctor Management", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=10)

        tk.Label(form, text="Name", bg="white").grid(row=0, column=0, padx=10, pady=5)
        self.name = tk.Entry(form)
        self.name.grid(row=0, column=1)

        tk.Label(form, text="Specialization", bg="white").grid(row=1, column=0, padx=10, pady=5)
        self.specialization = tk.Entry(form)
        self.specialization.grid(row=1, column=1)

        tk.Label(form, text="Phone", bg="white").grid(row=0, column=2, padx=10, pady=5)
        self.phone = tk.Entry(form)
        self.phone.grid(row=0, column=3)

        tk.Button(form, text="Add Doctor", bg="#4caf50", fg="white", command=self.add_doctor).grid(row=2, column=1, pady=10)
        tk.Button(form, text="Delete Doctor", bg="#f44336", fg="white", command=self.delete_doctor).grid(row=2, column=2, pady=10)

        self.tree = ttk.Treeview(self.frame, columns=("ID", "Name", "Specialization", "Phone"), show="headings")
        for col in ("ID", "Name", "Specialization", "Phone"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180)
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        self.load_doctors()

    def add_doctor(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO doctors (name, specialization, phone) VALUES (?, ?, ?)",
            (self.name.get(), self.specialization.get(), self.phone.get())
        )
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Doctor added successfully")
        self.load_doctors()
        self.refresh_callback()

    def load_doctors(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM doctors")
        rows = cur.fetchall()
        conn.close()

        for row in rows:
            self.tree.insert("", "end", values=row)

    def delete_doctor(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a doctor")
            return

        doctor_id = self.tree.item(selected)["values"][0]
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM doctors WHERE doctor_id=?", (doctor_id,))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Doctor deleted successfully")
        self.load_doctors()
        self.refresh_callback()