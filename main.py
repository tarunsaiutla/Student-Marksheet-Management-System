
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import os
import sys
import subprocess

import database
from dashboard import DashboardPage
from student import StudentPage
from marks import MarksPage
from marksheet import generate_marksheet


class StudentMarksheetApp:

    def __init__(self, root):
        self.root = root

        self.root.title("Student Marksheet Management System")
        self.root.geometry("1150x750")
        self.root.minsize(950, 600)
        self.root.configure(bg="#F4F6F9")

        database.create_tables()

        self.create_header()
        self.create_tabs()

    def create_header(self):
        header = tk.Frame(self.root, bg="#243B55", height=75)
        header.pack(fill="x")

        tk.Label(
            header,
            text="STUDENT MARKSHEET MANAGEMENT SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#243B55",
            fg="white"
        ).pack(pady=20)

    def create_tabs(self):

        # Bottom buttons
        bottom = tk.Frame(self.root, bg="#F4F6F9")
        bottom.pack(side="bottom", fill="x", padx=15, pady=10)

        tk.Button(
            bottom,
            text="VIEW STUDENT RECORDS",
            command=self.view_records,
            bg="#2563EB",
            fg="white",
            padx=12,
            pady=8
        ).pack(side="left", padx=5)

        tk.Button(
            bottom,
            text="GENERATE MARKSHEET",
            command=self.generate_pdf,
            bg="#16A34A",
            fg="white",
            padx=12,
            pady=8
        ).pack(side="left", padx=5)

        tk.Button(
            bottom,
            text="EXIT",
            command=self.root.destroy,
            bg="#DC2626",
            fg="white",
            padx=20,
            pady=8
        ).pack(side="right", padx=5)

        # Notebook tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        self.dashboard = DashboardPage(notebook)
        self.student_page = StudentPage(notebook)
        self.marks_page = MarksPage(notebook)

        notebook.add(self.dashboard, text="Dashboard")
        notebook.add(self.student_page, text="Student Registration")
        notebook.add(self.marks_page, text="Marks Entry")

        notebook.bind(
            "<<NotebookTabChanged>>",
            self.refresh_dashboard
        )

    def refresh_dashboard(self, event=None):
        self.dashboard.refresh()

    def view_records(self):

        window = tk.Toplevel(self.root)
        window.title("Student Records")
        window.geometry("1000x500")

        columns = (
            "Roll", "Name", "Course", "Semester",
            "Total", "Percentage", "Grade", "Result"
        )

        tree = ttk.Treeview(
            window,
            columns=columns,
            show="headings"
        )

        for column in columns:
            tree.heading(column, text=column)
            tree.column(column, width=115)

        tree.pack(fill="both", expand=True, padx=10, pady=10)

        for row in database.get_students():
            tree.insert("", "end", values=row)

    def generate_pdf(self):

        roll = simpledialog.askstring(
            "Generate Marksheet",
            "Enter student Roll Number:"
        )

        if not roll:
            return

        try:
            path = generate_marksheet(roll)

            messagebox.showinfo(
                "Success",
                f"Marksheet generated:\n{path}"
            )

            if sys.platform == "win32":
                os.startfile(path)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", path])
            else:
                subprocess.Popen(["xdg-open", path])

        except Exception as error:
            messagebox.showerror("Error", str(error))


if __name__ == "__main__":

    root = tk.Tk()
    app = StudentMarksheetApp(root)
    root.mainloop()
