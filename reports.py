import tkinter as tk
from tkinter import messagebox
from database import get_connection
import csv

class ReportsFrame:
    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Reports Generation", font=("Arial", 16, "bold"), bg="white").pack(pady=20)

        tk.Button(self.frame, text="Export Patients to CSV", width=25, bg="#2196f3", fg="white", command=self.export_patients).pack(pady=10)
        tk.Button(self.frame, text="Export Doctors to CSV", width=25, bg="#4caf50", fg="white", command=self.export_doctors).pack(pady=10)
        tk.Button(self.frame, text="Export Appointments to CSV", width=25, bg="#ff9800", fg="white", command=self.export_appointments).pack(pady=10)
        tk.Button(self.frame, text="Export Health Records to CSV", width=25, bg="#9c27b0", fg="white", command=self.export_records).pack(pady=10)

    def export_table(self, table_name, file_name):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(f"SELECT * FROM {table_name}")
        rows = cur.fetchall()
        headers = [desc[0] for desc in cur.description]
        conn.close()

        with open(file_name, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)

        messagebox.showinfo("Success", f"{file_name} exported successfully")

    def export_patients(self):
        self.export_table("patients", "patients_report.csv")

    def export_doctors(self):
        self.export_table("doctors", "doctors_report.csv")

    def export_appointments(self):
        self.export_table("appointments", "appointments_report.csv")

    def export_records(self):
        self.export_table("health_records", "health_records_report.csv")