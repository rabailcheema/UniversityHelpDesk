from langchain.tools import tool
from utils.data_loaders import load_faqs

# Load FAQ data once
faqs = load_faqs()

# Tool 1: Search FAQ by Question or Keyword
@tool
def search_faq(query: str):
    """
    Search FAQs using question text and keywords.
    """

    query = query.lower()

    matches = []

    for faq in faqs:

        # Search in question
        if query in faq["question"].lower():
            matches.append(faq)
            continue

        # Search in keywords
        for keyword in faq["keywords"]:
            if query in keyword.lower():
                matches.append(faq)
                break

    if matches:
        return {
            "success": True,
            "total_results": len(matches),
            "results": matches
        }

    return {
        "success": False,
        "error": "No matching FAQ found."
    }


def list_all_faqs():
    """
    Return all FAQs.
    """

    return {
        "success": True,
        "total_faqs": len(faqs),
        "results": faqs
    }

faq_tools = [
    search_faq,
]