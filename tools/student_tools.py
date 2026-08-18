from langchain.tools import tool
from utils.data_loaders import load_students

students = load_students()

# Helper function to find a student by ID
def _find_student(student_id: str):
    """
    Internal helper function to find a student by ID.
    Not exposed as a LangChain tool.
    """

    student_id = student_id.upper()

    for student in students:
        if student["student_id"] == student_id:
            return student

    return None

# Tool 1: Get Student Profile 

@tool
def get_student_profile(student_id: str):
    """
    Retrieve the complete profile of a student using their student ID.
    """

    student = _find_student(student_id)

    if student is None:
        return {
            "success": False,
            "error": "Student not found."
        }

    return student

# Tool 2: Get Registered Courses

@tool
def get_registered_courses(student_id: str):
    """
    Retrieve all registered courses for a student.
    """

    student = _find_student(student_id)

    if student is None:
        return {
            "success": False,
            "error": "Student not found."
        }

    return {
        "student_id": student["student_id"],
        "registered_courses": student["registered_courses"]
    }

# Tool 3: Get Student Program

@tool
def get_student_program(student_id: str):
    """
    Retrieve the academic program of a student.
    """

    student = _find_student(student_id)

    if student is None:
        return {
            "success": False,
            "error": "Student not found."
        }

    return {
        "success": True,
        "student_id": student["student_id"],
        "student_name": student["name"],
        "program": student["program"]
    }

student_tools = [
    get_student_profile,
    get_registered_courses,
    get_student_program,
]