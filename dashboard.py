
import tkinter as tk
from tkinter import ttk, messagebox
import database

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class DashboardPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg="#F3F6FB")

        self.pack(fill="both", expand=True)

        self.create_dashboard()
        self.refresh()

    def create_dashboard(self):

        # Main heading
        heading = tk.Frame(self, bg="#F3F6FB")
        heading.pack(fill="x", padx=25, pady=(20, 10))

        tk.Label(
            heading,
            text="Student Performance Dashboard",
            font=("Arial", 22, "bold"),
            bg="#F3F6FB",
            fg="#172554"
        ).pack(anchor="w")

        tk.Label(
            heading,
            text="Monitor student records and academic performance",
            font=("Arial", 10),
            bg="#F3F6FB",
            fg="#64748B"
        ).pack(anchor="w", pady=5)

        # Statistics cards
        self.cards_frame = tk.Frame(self, bg="#F3F6FB")
        self.cards_frame.pack(fill="x", padx=20, pady=15)

        self.total_value = self.create_card(
            self.cards_frame, "TOTAL STUDENTS", "0", "#2563EB"
        )

        self.pass_value = self.create_card(
            self.cards_frame, "PASSED STUDENTS", "0", "#16A34A"
        )

        self.fail_value = self.create_card(
            self.cards_frame, "FAILED STUDENTS", "0", "#DC2626"
        )

        self.average_value = self.create_card(
            self.cards_frame, "CLASS AVERAGE", "0%", "#7C3AED"
        )

        # Highest scorer
        self.topper_label = tk.Label(
            self,
            text="Top Performer: No student records available",
            font=("Arial", 11, "bold"),
            bg="#E0E7FF",
            fg="#3730A3",
            padx=15,
            pady=12
        )
        self.topper_label.pack(fill="x", padx=25, pady=8)

        # Lower section
        content = tk.Frame(self, bg="#F3F6FB")
        content.pack(fill="both", expand=True, padx=25, pady=10)

        # Student table
        table_frame = tk.LabelFrame(
            content,
            text="Recent Student Records",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#172554",
            padx=10,
            pady=10
        )
        table_frame.pack(
            side="left", fill="both", expand=True, padx=(0, 10)
        )

        columns = (
            "roll", "name", "percentage", "grade", "result"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        headings = {
            "roll": "Roll Number",
            "name": "Student Name",
            "percentage": "Percentage",
            "grade": "Grade",
            "result": "Result"
        }

        widths = {
            "roll": 90,
            "name": 140,
            "percentage": 90,
            "grade": 65,
            "result": 75
        }

        for column in columns:
            self.tree.heading(column, text=headings[column])
            self.tree.column(
                column,
                width=widths[column],
                anchor="center"
            )

        self.tree.pack(fill="both", expand=True)

        # Chart area
        self.chart_frame = tk.LabelFrame(
            content,
            text="Student Performance Analysis",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#172554",
            padx=10,
            pady=10
        )
        self.chart_frame.pack(
            side="right", fill="both", expand=True
        )

        self.refresh_button = tk.Button(
            self,
            text="↻ Refresh Dashboard",
            font=("Arial", 10, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2",
            command=self.refresh
        )
        self.refresh_button.pack(anchor="e", padx=25, pady=12)

    def create_card(self, parent, title, value, color):

        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        tk.Frame(
            card,
            bg=color,
            height=5
        ).pack(fill="x")

        tk.Label(
            card,
            text=title,
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#64748B"
        ).pack(anchor="w", padx=12, pady=(14, 5))

        value_label = tk.Label(
            card,
            text=value,
            font=("Arial", 23, "bold"),
            bg="white",
            fg=color
        )

        value_label.pack(anchor="w", padx=12, pady=(0, 14))

        return value_label

    def refresh(self):

        try:
            records = database.get_students()

            total = len(records)
            passed = sum(
                1 for record in records if record[7] == "PASS"
            )
            failed = sum(
                1 for record in records if record[7] == "FAIL"
            )

            percentages = [
                float(record[5])
                for record in records
                if record[5] is not None
            ]

            average = (
                sum(percentages) / len(percentages)
                if percentages else 0
            )

            self.total_value.config(text=str(total))
            self.pass_value.config(text=str(passed))
            self.fail_value.config(text=str(failed))
            self.average_value.config(text=f"{average:.2f}%")

            # Find highest scorer
            completed = [
                record for record in records
                if record[5] is not None
            ]

            if completed:
                topper = max(
                    completed,
                    key=lambda record: float(record[5])
                )

                self.topper_label.config(
                    text=(
                        f"Top Performer: {topper[1]}  |  "
                        f"Roll No: {topper[0]}  |  "
                        f"Percentage: {float(topper[5]):.2f}%"
                    )
                )
            else:
                self.topper_label.config(
                    text="Top Performer: No marks entered yet"
                )

            # Update student table
            for item in self.tree.get_children():
                self.tree.delete(item)

            for record in records:
                percentage = (
                    f"{float(record[5]):.2f}%"
                    if record[5] is not None else "Pending"
                )

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        record[0],
                        record[1],
                        percentage,
                        record[6] or "-",
                        record[7] or "Pending"
                    )
                )

            # Update chart
            self.draw_chart(completed)

        except Exception as error:
            messagebox.showerror(
                "Dashboard Error",
                str(error)
            )

    def draw_chart(self, records):

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        if not records:
            tk.Label(
                self.chart_frame,
                text="No marks available to display.\nEnter student marks first.",
                font=("Arial", 12),
                bg="white",
                fg="#64748B"
            ).pack(expand=True)
            return

        # Display top 7 students
        top_records = sorted(
            records,
            key=lambda record: float(record[5]),
            reverse=True
        )[:7]

        names = [
            str(record[1])[:12]
            for record in top_records
        ]

        values = [
            float(record[5])
            for record in top_records
        ]

        figure = Figure(figsize=(5, 3.5), dpi=100)
        axis = figure.add_subplot(111)

        axis.bar(
            names,
            values,
            color="#3B82F6",
            width=0.6
        )

        axis.set_title("Top Student Percentages")
        axis.set_ylabel("Percentage (%)")
        axis.set_ylim(0, 100)
        axis.tick_params(axis="x", rotation=25)
        axis.grid(axis="y", alpha=0.2)

        figure.tight_layout()

        chart = FigureCanvasTkAgg(
            figure,
            master=self.chart_frame
        )

        chart.draw()
        chart.get_tk_widget().pack(
            fill="both",
            expand=True
        )
