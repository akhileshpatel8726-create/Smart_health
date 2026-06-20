import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection

class PatientFrame:
    def __init__(self, parent, refresh_callback):
        self.refresh_callback = refresh_callback
        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Patient Management", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=10)

        tk.Label(form, text="Name", bg="white").grid(row=0, column=0, padx=10, pady=5)
        self.name = tk.Entry(form)
        self.name.grid(row=0, column=1)

        tk.Label(form, text="Age", bg="white").grid(row=1, column=0, padx=10, pady=5)
        self.age = tk.Entry(form)
        self.age.grid(row=1, column=1)

        tk.Label(form, text="Gender", bg="white").grid(row=2, column=0, padx=10, pady=5)
        self.gender = ttk.Combobox(form, values=["Male", "Female", "Other"])
        self.gender.grid(row=2, column=1)

        tk.Label(form, text="Phone", bg="white").grid(row=0, column=2, padx=10, pady=5)
        self.phone = tk.Entry(form)
        self.phone.grid(row=0, column=3)

        tk.Label(form, text="Address", bg="white").grid(row=1, column=2, padx=10, pady=5)
        self.address = tk.Entry(form)
        self.address.grid(row=1, column=3)

        tk.Button(form, text="Add Patient", bg="#4caf50", fg="white", command=self.add_patient).grid(row=3, column=1, pady=10)
        tk.Button(form, text="Delete Patient", bg="#f44336", fg="white", command=self.delete_patient).grid(row=3, column=2, pady=10)

        self.tree = ttk.Treeview(self.frame, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
        for col in ("ID", "Name", "Age", "Gender", "Phone", "Address"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        self.load_patients()

    def add_patient(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO patients (name, age, gender, phone, address) VALUES (?, ?, ?, ?, ?)",
            (self.name.get(), self.age.get(), self.gender.get(), self.phone.get(), self.address.get())
        )
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Patient added successfully")
        self.load_patients()
        self.refresh_callback()

    def load_patients(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM patients")
        rows = cur.fetchall()
        conn.close()

        for row in rows:
            self.tree.insert("", "end", values=row)

    def delete_patient(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a patient")
            return

        patient_id = self.tree.item(selected)["values"][0]
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM patients WHERE patient_id=?", (patient_id,))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Patient deleted successfully")
        self.load_patients()
        self.refresh_callback()