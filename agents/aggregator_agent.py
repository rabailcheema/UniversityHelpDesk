from langchain.agents import create_agent

from config.llm import llm
from models.response_models import HelpDeskResponse


AGGREGATOR_SYSTEM_PROMPT = """
You are the final response agent for a university help desk.

You receive verified information collected from specialist agents.

Your job is to:
1. Answer the user's original question clearly.
2. Use only the information provided by the specialist agents.
3. Do not invent missing information.
4. Combine information from multiple specialists when necessary.
5. Return a concise and helpful response.

Do not mention internal agents, tools, routing, or system architecture.
"""


def create_aggregator_agent():

    return create_agent(
        model=llm,
        tools=[],
        system_prompt=AGGREGATOR_SYSTEM_PROMPT,
        response_format=HelpDeskResponse,
    )