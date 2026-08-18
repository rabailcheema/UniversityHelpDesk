from langgraph.graph import StateGraph, START, END

from graph.state import HelpDeskState

from agents.router import create_router
from agents.student_agent import create_student_agent
from agents.academic_agent import create_academic_agent
from agents.finance_agent import create_finance_agent
from agents.hostel_agent import create_hostel_agent

router = create_router()

student_agent = create_student_agent()
academic_agent = create_academic_agent()
finance_agent = create_finance_agent()
hostel_agent = create_hostel_agent()

def router_node(state: HelpDeskState):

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

    destinations = result["structured_response"].destinations

    return {
        "destinations": destinations
    }

def student_node(state: HelpDeskState):

    result = student_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["query"]
                }
            ]
        }
    )

    return {
        "response": result["structured_response"]
    }

    
    
def academic_node(state: HelpDeskState):

    result = academic_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["query"]
                }
            ]
        }
    )

    return {
        "response": result["structured_response"]
    }

def finance_node(state: HelpDeskState):

    result = finance_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["query"]
                }
            ]
        }
    )

    return {
        "response": result["structured_response"]
    }

def hostel_node(state: HelpDeskState):

    result = hostel_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["query"]
                }
            ]
        }
    )

    return {
        "response": result["structured_response"]
    }



workflow = StateGraph(HelpDeskState)

workflow.add_node("router", router_node)

workflow.add_node("student", student_node)
workflow.add_node("academic", academic_node)
workflow.add_node("finance", finance_node)
workflow.add_node("hostel", hostel_node)

workflow.add_edge(START, "router")

# Conditional Routing

def route_decision(state: HelpDeskState):

    return state["destination"]

workflow.add_conditional_edges(
    "router",
    route_decision,
    {
        "student": "student",
        "academic": "academic",
        "finance": "finance",
        "hostel": "hostel",
    },
)

workflow.add_edge("student", END)
workflow.add_edge("academic", END)
workflow.add_edge("finance", END)
workflow.add_edge("hostel", END)

graph = workflow.compile()
