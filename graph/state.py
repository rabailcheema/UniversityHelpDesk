from typing import TypedDict
from models.response_models import HelpDeskResponse


class HelpDeskState(TypedDict, total=False):
    query: str

    destination: str              # Stage 2 compatibility
    destinations: list[str]       # Stage 3

    response: HelpDeskResponse | None        # Stage 2
    final_response: HelpDeskResponse | None  # Stage 3

    student_data: dict | None
    academic_data: dict | None
    finance_data: dict | None
    hostel_data: dict | None