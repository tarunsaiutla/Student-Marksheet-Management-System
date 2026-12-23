
def analyze_marks(marks):

    subjects = [
        "Python",
        "Java",
        "DBMS",
        "Mathematics",
        "Statistics"
    ]

    # Calculate total and percentage
    total = sum(marks)
    percentage = total / len(marks)
    average = percentage

    # Calculate grade
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    # Calculate result
    if all(mark >= 35 for mark in marks):
        result = "PASS"
    else:
        result = "FAIL"

    # Highest and lowest subject
    highest_marks = max(marks)
    lowest_marks = min(marks)

    highest_subject = subjects[marks.index(highest_marks)]
    lowest_subject = subjects[marks.index(lowest_marks)]

    # Prepare analysis
    return {
        "total": total,
        "percentage": percentage,
        "average": average,
        "grade": grade,
        "result": result,
        "highest_subject": highest_subject,
        "highest_marks": highest_marks,
        "lowest_subject": lowest_subject,
        "lowest_marks": lowest_marks
    }
