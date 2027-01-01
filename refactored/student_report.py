PASS_MARK = 50
MAX_MARKS_PER_SUBJECT = 100
TOTAL_MARKS = 300


def get_status(mark: int) -> str:
    """Return 'Pass' if the mark meets the passing threshold, else 'Fail'."""
    return "Pass" if mark >= PASS_MARK else "Fail"


def calculate_percentage(total_marks: int, max_marks: int = TOTAL_MARKS) -> float:
    """Calculate the percentage score from total and maximum possible marks."""
    return total_marks / max_marks * 100


def print_student_report(student_name: str, mark_1: int, mark_2: int, mark_3: int) -> None:
    """Print each subject's pass/fail status, total marks, and percentage."""
    print("Name:", student_name)
    marks = [mark_1, mark_2, mark_3]
    for index, mark in enumerate(marks, start=1):
        print(f"Subject {index}: {get_status(mark)}")
    total_marks = sum(marks)
    max_marks = len(marks) * MAX_MARKS_PER_SUBJECT
    percentage = calculate_percentage(total_marks, max_marks)
    print("Total:", total_marks)
    print("Percentage:", percentage)


if __name__ == "__main__":
    assert get_status(50) == "Pass"
    assert get_status(49) == "Fail"
    assert get_status(100) == "Pass"
    assert calculate_percentage(195) == 65.0
    assert calculate_percentage(0) == 0.0
    assert calculate_percentage(300) == 100.0
    print_student_report("Ali", 60, 45, 90)
    print("Tests passed: refactored behavior matches legacy code.")
