import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection

class AppointmentFrame:
    def __init__(self, parent, refresh_callback):
        self.refresh_callback = refresh_callback
        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Appointment Management", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=10)

        tk.Label(form, text="Patient ID", bg="white").grid(row=0, column=0, padx=10, pady=5)
        self.patient_id = tk.Entry(form)
        self.patient_id.grid(row=0, column=1)

        tk.Label(form, text="Doctor ID", bg="white").grid(row=1, column=0, padx=10, pady=5)
        self.doctor_id = tk.Entry(form)
        self.doctor_id.grid(row=1, column=1)

        tk.Label(form, text="Date (YYYY-MM-DD)", bg="white").grid(row=0, column=2, padx=10, pady=5)
        self.app_date = tk.Entry(form)
        self.app_date.grid(row=0, column=3)

        tk.Label(form, text="Time (HH:MM)", bg="white").grid(row=1, column=2, padx=10, pady=5)
        self.app_time = tk.Entry(form)
        self.app_time.grid(row=1, column=3)

        tk.Button(form, text="Book Appointment", bg="#4caf50", fg="white", command=self.add_appointment).grid(row=2, column=1, pady=10)
        tk.Button(form, text="Delete Appointment", bg="#f44336", fg="white", command=self.delete_appointment).grid(row=2, column=2, pady=10)

        self.tree = ttk.Treeview(self.frame, columns=("ID", "Patient ID", "Doctor ID", "Date", "Time", "Status"), show="headings")
        for col in ("ID", "Patient ID", "Doctor ID", "Date", "Time", "Status"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140)
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        self.load_appointments()

    def add_appointment(self):
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO appointments (patient_id, doctor_id, app_date, app_time) VALUES (?, ?, ?, ?)",
                (self.patient_id.get(), self.doctor_id.get(), self.app_date.get(), self.app_time.get())
            )
            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Appointment booked successfully")
            self.load_appointments()
            self.refresh_callback()
        except Exception as e:
            messagebox.showerror("Error", f"Invalid appointment data: {e}")

    def load_appointments(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM appointments")
        rows = cur.fetchall()
        conn.close()

        for row in rows:
            self.tree.insert("", "end", values=row)

    def delete_appointment(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showerror("Error", "Please select an appointment")
            return

        appointment_id = self.tree.item(selected)["values"][0]
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM appointments WHERE appointment_id=?", (appointment_id,))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Appointment deleted successfully")
        self.load_appointments()
        self.refresh_callback()