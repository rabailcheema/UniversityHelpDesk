from typing import Any, Optional
from pydantic import BaseModel

class HelpDeskResponse(BaseModel):
    success: bool
    category: str
    message: str
    recommended_action: Optional[str] = None

# Student response model

class StudentResponse(BaseModel):
    student_id: str
    name: str
    email: str
    phone: str
    program: str
    semester: int
    year_of_admission: int
    cgpa: float
    advisor: str
    registered_courses: list[str]
    hostel_status: str

# Course response model

class CourseResponse(BaseModel):
    course_code: str
    title: str
    department: str
    credits: int
    faculty: str
    available_seats: int
    semester_offered: str
    prerequisite: Optional[str] = None

# Fee response model

class FeeResponse(BaseModel):
    student_id: str
    student_name: str
    program: str
    semester: int
    total_fee: int
    paid: int
    balance: int
    status: str

# Hostel response model

class HostelResponse(BaseModel):
    student_id: str
    student_name: str
    building: Optional[str] = None
    room: Optional[str] = None
    status: str

# FAQ response model

class FAQResponse(BaseModel):
    question: str
    keywords: list[str]
    answer: str