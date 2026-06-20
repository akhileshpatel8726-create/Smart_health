import tkinter as tk
from tkinter import ttk
from patients import PatientFrame
from doctors import DoctorFrame
from appointments import AppointmentFrame
from health_records import HealthRecordFrame
from reports import ReportsFrame
from database import get_connection

class Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Health Monitoring System")
        self.root.geometry("1100x650")

        top_frame = tk.Frame(root, bg="#1976d2", height=60)
        top_frame.pack(fill="x")

        tk.Label(top_frame, text="Smart Health Monitoring System Dashboard",
                 bg="#1976d2", fg="white", font=("Arial", 18, "bold")).pack(pady=15)

        stats_frame = tk.Frame(root, bg="#f5f5f5", height=80)
        stats_frame.pack(fill="x")

        self.patient_count = tk.Label(stats_frame, text="Patients: 0", font=("Arial", 12, "bold"), bg="#f5f5f5")
        self.patient_count.pack(side="left", padx=30, pady=20)

        self.doctor_count = tk.Label(stats_frame, text="Doctors: 0", font=("Arial", 12, "bold"), bg="#f5f5f5")
        self.doctor_count.pack(side="left", padx=30)

        self.appointment_count = tk.Label(stats_frame, text="Appointments: 0", font=("Arial", 12, "bold"), bg="#f5f5f5")
        self.appointment_count.pack(side="left", padx=30)

        button_frame = tk.Frame(root, bg="#eeeeee", height=50)
        button_frame.pack(fill="x")

        tk.Button(button_frame, text="Patients", width=18, command=self.open_patients).pack(side="left", padx=10, pady=10)
        tk.Button(button_frame, text="Doctors", width=18, command=self.open_doctors).pack(side="left", padx=10)
        tk.Button(button_frame, text="Appointments", width=18, command=self.open_appointments).pack(side="left", padx=10)
        tk.Button(button_frame, text="Health Records", width=18, command=self.open_health_records).pack(side="left", padx=10)
        tk.Button(button_frame, text="Reports", width=18, command=self.open_reports).pack(side="left", padx=10)

        self.main_frame = tk.Frame(root, bg="white")
        self.main_frame.pack(fill="both", expand=True)

        self.refresh_counts()

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def refresh_counts(self):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) FROM patients")
        p = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM doctors")
        d = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM appointments")
        a = cur.fetchone()[0]

        conn.close()

        self.patient_count.config(text=f"Patients: {p}")
        self.doctor_count.config(text=f"Doctors: {d}")
        self.appointment_count.config(text=f"Appointments: {a}")

    def open_patients(self):
        self.clear_main_frame()
        PatientFrame(self.main_frame, self.refresh_counts)

    def open_doctors(self):
        self.clear_main_frame()
        DoctorFrame(self.main_frame, self.refresh_counts)

    def open_appointments(self):
        self.clear_main_frame()
        AppointmentFrame(self.main_frame, self.refresh_counts)

    def open_health_records(self):
        self.clear_main_frame()
        HealthRecordFrame(self.main_frame)

    def open_reports(self):
        self.clear_main_frame()
        ReportsFrame(self.main_frame)