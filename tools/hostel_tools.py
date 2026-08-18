from langchain.tools import tool
from utils.data_loaders import load_hostels

# Load data once
hostels = load_hostels()


# Internal Helper Functions

def _find_hostel(student_id: str):
    """
    Internal helper to find hostel information.
    """

    student_id = student_id.upper()

    for hostel in hostels:
        if hostel["student_id"] == student_id:
            return hostel

    return None


# LangChain Tools

# Tool 1: Check Hostel Status

@tool
def check_hostel_status(student_id: str):
    """
    Check a student's hostel application status.
    """

    hostel = _find_hostel(student_id)

    if hostel is None:
        return {
            "success": False,
            "error": "No hostel application found."
        }

    return {
        "success": True,
        "student_id": hostel["student_id"],
        "student_name": hostel["student_name"],
        "status": hostel["status"]
    }

# Tool 2: Get Hostel Details

@tool
def get_hostel_details(student_id: str):
    """
    Retrieve hostel building and room details.
    """

    hostel = _find_hostel(student_id)

    if hostel is None:
        return {
            "success": False,
            "error": "No hostel information found."
        }

    return {
        "success": True,
        "data": hostel
    }

# Tool 3: List Allocated Students

def list_allocated_students():
    allocated = []

    for hostel in hostels:
        if hostel["status"] == "Allocated":
            allocated.append(hostel)

    return allocated

# List of LangChain Tools
hostel_tools = [
    check_hostel_status,
    get_hostel_details,
]