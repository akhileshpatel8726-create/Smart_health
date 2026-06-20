import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection
from datetime import datetime

class HealthRecordFrame:
    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Health Record Management", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=10)

        tk.Label(form, text="Patient ID", bg="white").grid(row=0, column=0, padx=10, pady=5)
        self.patient_id = tk.Entry(form)
        self.patient_id.grid(row=0, column=1)

        tk.Label(form, text="Weight (kg)", bg="white").grid(row=1, column=0, padx=10, pady=5)
        self.weight = tk.Entry(form)
        self.weight.grid(row=1, column=1)

        tk.Label(form, text="Height (m)", bg="white").grid(row=2, column=0, padx=10, pady=5)
        self.height = tk.Entry(form)
        self.height.grid(row=2, column=1)

        tk.Label(form, text="Blood Pressure", bg="white").grid(row=0, column=2, padx=10, pady=5)
        self.bp = tk.Entry(form)
        self.bp.grid(row=0, column=3)

        tk.Label(form, text="Sugar", bg="white").grid(row=1, column=2, padx=10, pady=5)
        self.sugar = tk.Entry(form)
        self.sugar.grid(row=1, column=3)

        tk.Label(form, text="Heart Rate", bg="white").grid(row=2, column=2, padx=10, pady=5)
        self.heart_rate = tk.Entry(form)
        self.heart_rate.grid(row=2, column=3)

        tk.Label(form, text="Notes", bg="white").grid(row=3, column=0, padx=10, pady=5)
        self.notes = tk.Entry(form, width=50)
        self.notes.grid(row=3, column=1, columnspan=3)

        tk.Button(form, text="Save Record", bg="#4caf50", fg="white", command=self.save_record).grid(row=4, column=1, pady=10)
        tk.Button(form, text="Calculate BMI", bg="#ff9800", fg="white", command=self.calculate_bmi).grid(row=4, column=2, pady=10)

        self.bmi_label = tk.Label(self.frame, text="BMI: --", font=("Arial", 14, "bold"), bg="white", fg="blue")
        self.bmi_label.pack(pady=5)

        self.tree = ttk.Treeview(self.frame, columns=("ID", "Patient ID", "Weight", "Height", "BP", "Sugar", "Heart Rate", "BMI", "Date", "Notes"), show="headings")
        for col in ("ID", "Patient ID", "Weight", "Height", "BP", "Sugar", "Heart Rate", "BMI", "Date", "Notes"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        self.load_records()

    def calculate_bmi(self):
        try:
            weight = float(self.weight.get())
            height = float(self.height.get())
            bmi = weight / (height * height)
            self.bmi_label.config(text=f"BMI: {bmi:.2f}")
            return round(bmi, 2)
        except:
            messagebox.showerror("Error", "Enter valid weight and height")
            return None

    def save_record(self):
        bmi = self.calculate_bmi()
        if bmi is None:
            return

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO health_records
                (patient_id, weight, height, bp, sugar, heart_rate, bmi, record_date, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                self.patient_id.get(),
                self.weight.get(),
                self.height.get(),
                self.bp.get(),
                self.sugar.get(),
                self.heart_rate.get(),
                bmi,
                datetime.now().strftime("%Y-%m-%d"),
                self.notes.get()
            ))
            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Health record saved successfully")
            self.load_records()
        except Exception as e:
            messagebox.showerror("Error", f"Failed: {e}")

    def load_records(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM health_records")
        rows = cur.fetchall()
        conn.close()

        for row in rows:
            self.tree.insert("", "end", values=row)