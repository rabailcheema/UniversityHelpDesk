import json
from models.response_models import HelpDeskResponse
from langgraph.graph import StateGraph, START, END
from graph.state import HelpDeskState
from config.llm import llm

workflow = StateGraph(HelpDeskState)

#Imports

from agents.router import create_router
from agents.student_agent import create_student_agent
from agents.academic_agent import create_academic_agent
from agents.finance_agent import create_finance_agent
from agents.hostel_agent import create_hostel_agent
from agents.aggregator_agent import create_aggregator_agent

# Instance of agents

router = create_router()

student_agent = create_student_agent()
academic_agent = create_academic_agent()
finance_agent = create_finance_agent()
hostel_agent = create_hostel_agent()

aggregator_agent = create_aggregator_agent()

def planner_node(state: HelpDeskState):

    result = router.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["query"]
                }
            ]
        }
    )

    plan = result["structured_response"]

    return {
        "destinations": plan.destinations
    }


def executor_node(state: HelpDeskState):

    destinations = state["destinations"]

    updates = {}

    agent_map = {
        "student": student_agent,
        "academic": academic_agent,
        "finance": finance_agent,
        "hostel": hostel_agent,
    }

    field_map = {
        "student": "student_data",
        "academic": "academic_data",
        "finance": "finance_data",
        "hostel": "hostel_data",
    }

    task_map = {
        "student": f"""
Retrieve ONLY the student profile information requested in this query.

User request:
{state["query"]}

If a student ID is provided, use it to retrieve the student's profile.
Do not answer questions about fees, courses, or hostel affairs.
""",

        "academic": f"""
Retrieve ONLY the academic or course information requested in this query.

User request:
{state["query"]}

If a course code is provided, use it to retrieve the relevant course information.
Do not answer questions about student profiles, fees, or hostel affairs.
""",

        "finance": f"""
Retrieve ONLY the financial and fee information requested in this query.

User request:
{state["query"]}

If a student ID is provided, use it to retrieve the student's fee information.
Do not answer questions about student profiles, courses, or hostel affairs.
""",

        "hostel": f"""
Retrieve ONLY the hostel information requested in this query.

User request:
{state["query"]}

If a student ID is provided, use it to retrieve the student's hostel information.
Do not answer questions about student profiles, courses, or fees.
"""
    }

    for destination in destinations:

        agent = agent_map[destination]
        task = task_map[destination]

        print("DESTINATION:", destination)
        print("TASK:", task)

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": task
                    }
                ]
            }
        )

        messages = result.get("messages", [])

        if messages:
            updates[field_map[destination]] = messages[-1].content
        else:
            updates[field_map[destination]] = "No response returned."

    return updates

def aggregator_node(state: HelpDeskState):

    import json

    prompt = f"""
You are the final response generator for Crescent Valley University's help desk.

Combine the information retrieved by the specialist agents into one concise and accurate response.

USER REQUEST:
{state["query"]}

STUDENT DATA:
{state.get("student_data", "Not requested or unavailable.")}

ACADEMIC DATA:
{state.get("academic_data", "Not requested or unavailable.")}

FINANCE DATA:
{state.get("finance_data", "Not requested or unavailable.")}

HOSTEL DATA:
{state.get("hostel_data", "Not requested or unavailable.")}

Return ONLY valid JSON in exactly this format:

{{
    "success": true,
    "category": "Student Profile",
    "message": "Your combined response here.",
    "recommended_action": null
}}

Rules:
- success must be a boolean: true or false.
- category must be a string.
- message must be a clear response to the user's request.
- recommended_action should be a string if the user needs to take an action, otherwise null.
- Do not invent information.
- Do not mention internal agents or routing.
"""

    json_llm = llm.bind(
        response_format={"type": "json_object"},
        reasoning_format="hidden",
    )

    response = json_llm.invoke(prompt)

    data = json.loads(response.content)

    return {
        "final_response": HelpDeskResponse.model_validate(data)
    }

workflow.add_node("planner", planner_node)

workflow.add_node( "executor", executor_node)

workflow.add_node("aggregator", aggregator_node)

workflow.add_edge(START, "planner")
workflow.add_edge("planner", "executor")
workflow.add_edge("executor", "aggregator")
workflow.add_edge("aggregator", END)

graph = workflow.compile()
