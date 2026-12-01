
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


def get_student_by_id(student_id: int) -> dict | None:
    """Find a student using their ID."""
    for student in STUDENTS:
        if student["id"] == student_id:
            return student
    return None


def update_student(student_id: int, name: str, mark: float) -> dict | None:
    """Update an existing student record."""
    if not isinstance(name, str) or len(name.strip()) < MIN_NAME_LENGTH:
        raise ValueError("Invalid student name")

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")

    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    student = get_student_by_id(student_id)

    if student is None:
        return None

    student["name"] = name.strip()
    student["mark"] = mark

    return student


def delete_student(student_id: int) -> bool:
    """Delete a student using their ID."""
    student = get_student_by_id(student_id)

    if student is None:
        return False

    STUDENTS.remove(student)
    return True


def calculate_grade(mark: float) -> str:
    """Calculate student grade based on marks."""

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")

    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    if mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"
