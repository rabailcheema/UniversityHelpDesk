from langchain.tools import tool
from utils.data_loaders import load_courses

# Load course data once
courses = load_courses()

# Internal helper function to find a course by code

def _find_course(course_code: str):
    """
    Internal helper to find a course by code.
    """

    course_code = course_code.upper()

    for course in courses:
        if course["course_code"] == course_code:
            return course

    return None

# LangChain tools for academic information

#Tool 1: Search Course by Code

@tool
def search_course(course_code: str):
    """
    Search for a university course by its exact course code.

    Examples:
    - CS101
    - CS201
    - CS301
    - EE101
    - BT201
    """

    course = _find_course(course_code)

    if course is None:
        return {
            "success": False,
            "error": "Course not found."
        }

    return {
        "success": True,
        "data": course
    }

# Tool 2: Search Course by Name

@tool
def search_course_by_name(course_name: str):
    """
    Search for a course using its title.
    Example: Operating Systems
    """

    course_name = course_name.lower()

    for course in courses:
        if course_name in course["title"].lower():
            return {
                "success": True,
                "data": course
            }

    return {
        "success": False,
        "error": "Course not found."
    }

# Tool 3: Get Courses by Department

@tool
def get_courses_by_department(department: str):
    """
    Return all courses offered by a department.
    Example:
    Computer Science
    Business
    Biotechnology
    """

    department = department.lower()

    department_courses = []

    for course in courses:
        if department in course["department"].lower():
            department_courses.append(course)

    if department_courses:
        return {
            "success": True,
            "department": department.title(),
            "total_courses": len(department_courses),
            "courses": department_courses
        }

    return {
        "success": False,
        "error": "No courses found for this department."
    }

# Tool 4: Get Course Prerequisite
@tool
def get_course_prerequisite(course_code: str):
    """
    Return prerequisite information for a course.
    """

    course = _find_course(course_code)

    if course is None:
        return {
            "success": False,
            "error": "Course not found."
        }

    return {
        "success": True,
        "course_code": course["course_code"],
        "course_title": course["title"],
        "prerequisite": course["prerequisite"]
    }

# Tool 5: Get Available Courses
@tool
def get_available_courses():
    """
    Return all courses that currently have available seats.
    """

    available = []

    for course in courses:
        if course["available_seats"] > 0:
            available.append(course)

    return {
        "success": True,
        "total_available_courses": len(available),
        "courses": available
    }


def get_courses_by_semester(semester: str):
    """
    Return courses offered in a semester.
    Example:
    Fall
    Spring
    """

    semester = semester.lower()

    semester_courses = []

    for course in courses:
        if course["semester_offered"].lower() == semester:
            semester_courses.append(course)

    if semester_courses:
        return {
            "success": True,
            "semester": semester.title(),
            "total_courses": len(semester_courses),
            "courses": semester_courses
        }

    return {
        "success": False,
        "error": "No courses found for this semester."
    }

academic_tools = [
    search_course,
    search_course_by_name,
    get_courses_by_department,
    get_course_prerequisite,
    get_available_courses,
]