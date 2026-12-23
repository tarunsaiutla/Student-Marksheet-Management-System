
import tkinter as tk
from tkinter import ttk, messagebox

import database
from analysis import analyze_marks


class MarksPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg="#F4F6F9")
        self.create_gui()

    def create_gui(self):

        tk.Label(
            self,
            text="Student Marks Entry",
            font=("Arial", 22, "bold"),
            bg="#F4F6F9",
            fg="#243B55"
        ).pack(pady=20)

        form = tk.Frame(self, bg="white", padx=30, pady=25)
        form.pack(pady=10)

        self.roll_entry = ttk.Entry(form, width=30)
        self.create_field(form, "Roll Number", self.roll_entry, 0)

        self.entries = {}

        subjects = [
            "Python",
            "Java",
            "DBMS",
            "Mathematics",
            "Statistics"
        ]

        for i, subject in enumerate(subjects, start=1):
            entry = ttk.Entry(form, width=30)
            self.create_field(form, subject + " Marks", entry, i)
            self.entries[subject] = entry

        tk.Button(
            form,
            text="CALCULATE AND SAVE",
            font=("Arial", 12, "bold"),
            bg="#2563EB",
            fg="white",
            padx=15,
            pady=10,
            cursor="hand2",
            command=self.calculate_marks
        ).grid(row=6, column=0, columnspan=2, pady=20)

        self.result_label = tk.Label(
            self,
            text="Enter marks to view student analysis",
            font=("Arial", 12),
            bg="#F4F6F9",
            fg="#243B55",
            justify="left"
        )
        self.result_label.pack(pady=15)

    def create_field(self, parent, label, entry, row):

        tk.Label(
            parent,
            text=label,
            font=("Arial", 11, "bold"),
            bg="white"
        ).grid(row=row, column=0, sticky="w", pady=10)

        entry.grid(row=row, column=1, padx=20, pady=10)

    def calculate_marks(self):

        roll = self.roll_entry.get().strip()

        if not roll:
            messagebox.showwarning(
                "Missing Information",
                "Please enter the Roll Number."
            )
            return

        student = database.get_student(roll)

        if not student:
            messagebox.showerror(
                "Student Not Found",
                "Register this student first."
            )
            return

        try:
            marks = []

            for subject, entry in self.entries.items():

                value = float(entry.get())

                if not 0 <= value <= 100:
                    raise ValueError(
                        subject + " marks must be between 0 and 100."
                    )

                marks.append(value)

            analysis = analyze_marks(marks)

            database.save_marks(
                roll,
                marks,
                analysis["total"],
                analysis["percentage"],
                analysis["grade"],
                analysis["result"]
            )

            report = (
                f"Total: {analysis['total']} / 500\n"
                f"Percentage: {analysis['percentage']:.2f}%\n"
                f"Average: {analysis['average']:.2f}\n"
                f"Grade: {analysis['grade']}\n"
                f"Result: {analysis['result']}\n"
                f"Highest: {analysis['highest_subject']} "
                f"({analysis['highest_marks']})\n"
                f"Lowest: {analysis['lowest_subject']} "
                f"({analysis['lowest_marks']})"
            )

            self.result_label.config(text=report)

            messagebox.showinfo(
                "Success",
                "Marks calculated and saved successfully!"
            )

        except ValueError as error:
            messagebox.showerror("Invalid Marks", str(error))

        except Exception as error:
            messagebox.showerror("Error", str(error))
