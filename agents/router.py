import json

from config.llm import llm
from models.router_models import ExecutionPlan
from langchain_core.runnables import RunnableLambda


ROUTER_PROMPT = """
You are the routing agent for Crescent Valley University.

Your ONLY responsibility is to decide which specialist agents are required.

Available specialists:
- student
- academic
- finance
- hostel
- faq

Determine ALL specialists required to answer the user's request.

Return ONLY a valid JSON object in this exact format:

{
    "destinations": ["student", "finance"]
}

Examples:

User: What is my hostel status?
Output:
{"destinations": ["hostel"]}

User: Show my profile.
Output:
{"destinations": ["student"]}

User: Can I register for CS401?
Output:
{"destinations": ["academic"]}

User: Show my profile and fee balance.
Output:
{"destinations": ["student", "finance"]}

User: Can I register for CS401 and what is my hostel status?
Output:
{"destinations": ["academic", "hostel"]}

User: Show my profile, fee balance and hostel status.
Output:
{"destinations": ["student", "finance", "hostel"]}

Never answer the user.
Return only the JSON object.
"""


def create_router():

    json_llm = llm.bind(
        response_format={"type": "json_object"},
        reasoning_format="hidden",
    )

    def router(messages):
        result = json_llm.invoke(
            [
                {
                    "role": "system",
                    "content": ROUTER_PROMPT,
                },
                *messages["messages"],
            ]
        )

        data = json.loads(result.content)

        return {
            "structured_response": ExecutionPlan.model_validate(data)
        }

    return RunnableLambda(router)
  