
from constants import MIN_MARK, MAX_MARK, MIN_NAME_LENGTH

STUDENTS = []
NEXT_STUDENT_ID = 1


def get_all_students() -> list:
    """Return all student records."""
    return STUDENTS


def create_student(name: str, mark: float) -> dict:
    """Create and store a new student record."""
    global NEXT_STUDENT_ID

    if not isinstance(name, str) or len(name.strip()) < MIN_NAME_LENGTH:
        raise ValueError("Invalid student name")

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")

    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    student = {
        "id": NEXT_STUDENT_ID,
        "name": name.strip(),
        "mark": mark
    }

    STUDENTS.append(student)
    NEXT_STUDENT_ID += 1

    return student
