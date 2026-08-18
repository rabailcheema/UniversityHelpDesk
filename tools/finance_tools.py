from langchain.tools import tool
from utils.data_loaders import load_fees

# Load data once
fees = load_fees()


# Internal Helper Function (Not LangChain Tools)


def _find_fee(student_id: str):
    """
    Internal helper to find a student's fee record.
    """

    student_id = student_id.upper()

    for fee in fees:
        if fee["student_id"] == student_id:
            return fee

    return None


# LangChain Tools

# Tool 1: Check Fee Balance

@tool
def check_fee_balance(student_id: str):
    """
    Return the student's complete financial record.

    Includes:
    - Total fee
    - Amount paid
    - Outstanding balance
    - Due date
    - Late fee
    - Payment status

    Use this tool whenever the user asks about fees, dues, balances, or payments.
    """

    fee = _find_fee(student_id)

    if fee is None:
        return {
            "success": False,
            "error": "Fee record not found."
        }

    return {
        "success": True,
        "student_id": fee["student_id"],
        "student_name": fee["student_name"],
        "program": fee["program"],
        "semester": fee["semester"],
        "total_fee": fee["total_fee"],
        "paid": fee["paid"],
        "balance": fee["balance"],
        "late_fee": fee["late_fee"],
        "due_date": fee["due_date"],
        "status": fee["status"]
    }

# Tool 2: Get Payment Status

@tool
def get_payment_status(student_id: str):
    """
        
Return ONLY the student's payment status.

Examples:
- Paid
- Partial
- Pending

Do not use this tool if the user asks for fee balance,
amount due,
total fee,
late fee,
or due date.

    """

    fee = _find_fee(student_id)

    if fee is None:
        return {
            "success": False,
            "error": "Fee record not found."
        }

    return {
        "success": True,
        "student_id": fee["student_id"],
        "student_name": fee["student_name"],
        "status": fee["status"]
    }


# Tool 3: List Students with Pending Fees
def list_students_with_pending_fees():
    """
    Internal helper. Not exposed as a LangChain tool.
    """

    pending = []

    for fee in fees:
        if fee["status"] != "Paid":
            pending.append(fee)

    return pending


finance_tools = [
    check_fee_balance,
    get_payment_status,
]