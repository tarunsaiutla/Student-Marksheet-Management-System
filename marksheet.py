
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

import database


def generate_marksheet(roll):

    student = database.get_student(roll)
    marks_data = database.get_marks(roll)

    if not student:
        raise ValueError("Student not found.")

    if not marks_data:
        raise ValueError("Marks not entered for this student.")

    os.makedirs("reports", exist_ok=True)

    filename = os.path.join(
        "reports",
        f"Marksheet_{roll}.pdf"
    )

    document = SimpleDocTemplate(
        filename,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    heading = ParagraphStyle(
        "Heading",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#243B55")
    )

    elements = []

    elements.append(
        Paragraph("STUDENT MARKSHEET", heading)
    )

    elements.append(Spacer(1, 25))

    student_info = [
        ["Roll Number", student[0]],
        ["Student Name", student[1]],
        ["Course", student[2]],
        ["Semester", student[3]]
    ]

    info_table = Table(student_info, colWidths=[150, 300])

    info_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 10)
    ]))

    elements.append(info_table)
    elements.append(Spacer(1, 25))

    subjects = [
        "Python",
        "Java",
        "DBMS",
        "Mathematics",
        "Statistics"
    ]

    table_data = [["Subject", "Marks", "Maximum Marks"]]

    for subject, mark in zip(subjects, marks_data[1:6]):
        table_data.append([subject, mark, 100])

    table_data.append(["TOTAL", marks_data[6], 500])

    marks_table = Table(
        table_data,
        colWidths=[200, 125, 125]
    )

    marks_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B55")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("PADDING", (0, 0), (-1, -1), 10),
        ("BACKGROUND", (0, -1), (-1, -1), colors.lightgrey)
    ]))

    elements.append(marks_table)
    elements.append(Spacer(1, 25))

    summary = [
        ["Percentage", f"{marks_data[7]:.2f}%"],
        ["Grade", marks_data[8]],
        ["Result", marks_data[9]]
    ]

    summary_table = Table(summary, colWidths=[200, 250])

    summary_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 10)
    ]))

    elements.append(summary_table)

    document.build(elements)

    return os.path.abspath(filename)
