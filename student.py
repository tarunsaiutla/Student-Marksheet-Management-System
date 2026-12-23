
import tkinter as tk
from tkinter import ttk, messagebox
import database


class StudentPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg="#F4F6F9")

        self.create_gui()

    def create_gui(self):

        title = tk.Label(
            self,
            text="Student Registration",
            font=("Arial", 22, "bold"),
            bg="#F4F6F9",
            fg="#243B55"
        )
        title.pack(pady=20)

        form = tk.Frame(self, bg="white", padx=30, pady=25)
        form.pack(pady=10)

        self.entries = {}

        fields = [
            "Roll Number",
            "Student Name",
            "Course",
            "Semester"
        ]

        for i, field in enumerate(fields):

            label = tk.Label(
                form,
                text=field,
                font=("Arial", 12, "bold"),
                bg="white"
            )
            label.grid(row=i, column=0, sticky="w", pady=12)

            entry = ttk.Entry(form, width=35, font=("Arial", 12))
            entry.grid(row=i, column=1, padx=20, pady=12)

            self.entries[field] = entry

        save_button = tk.Button(
            form,
            text="REGISTER STUDENT",
            font=("Arial", 12, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.register_student
        )
        save_button.grid(
            row=4,
            column=0,
            columnspan=2,
            pady=25
        )

    def register_student(self):

        roll = self.entries["Roll Number"].get().strip()
        name = self.entries["Student Name"].get().strip()
        course = self.entries["Course"].get().strip()
        semester = self.entries["Semester"].get().strip()

        if not all([roll, name, course, semester]):
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        try:
            database.add_student(roll, name, course, semester)

            messagebox.showinfo(
                "Success",
                "Student registered successfully!"
            )

            for entry in self.entries.values():
                entry.delete(0, tk.END)

        except Exception as e:
            messagebox.showerror(
                "Registration Error",
                str(e)
            )
