# University HelpDesk AI

An AI-powered University HelpDesk built using **LangChain**, **LangGraph**, and **Groq**. The system helps students retrieve academic, financial, hostel, and general university information through specialized tools and a multi-agent architecture.

The project progressively evolves from a single tool-using agent into a graph-based multi-agent system capable of handling complex, multi-domain requests.

---

## Features

- Student Profile Lookup
- Course & Academic Information
- Fee Balance & Payment Status
- Hostel Information
- University FAQs
- Domain-Specific Tools
- Structured Responses using Pydantic
- PII Redaction using LangChain PIIMiddleware
- Query Planning
- Specialist Agents
- Multi-Domain Query Routing
- Shared Graph State
- Planner → Executor → Aggregator Architecture

---

## Technology Stack

- Python 3.11+
- LangChain
- LangGraph
- Groq API
- Qwen 3.6 27B
- Pydantic
- python-dotenv
- JSON-based synthetic dataset

---

## Project Structure

UniversityHelpDesk/
│
├── agents/
│   ├── router.py
│   ├── student_agent.py
│   ├── academic_agent.py
│   ├── finance_agent.py
│   └── hostel_agent.py
│
├── config/
│   └── llm.py
│
├── data/
│
├── graph/
│   ├── state.py
│   └── supervisor_graph.py
│
├── middleware/
│
├── models/
│   ├── router_models.py
│   └── response_models.py
│
├── tools/
│
├── utils/
│
├── notebooks/
│   ├── stage1_langchain.ipynb
│   ├── stage2_langgraph.ipynb
│   └── stage3_deep_agents.ipynb
│
├── .env
├── requirements.txt
└── README.md

---

# Project Overview

University HelpDesk AI was developed progressively across three stages.

Stage 1
LangChain Agent + Tools
        ↓
Stage 2
LangGraph + Routing
        ↓
Stage 3
Multi-Agent Collaboration

Each stage builds on the architecture developed in the previous stage.

---

# Stage 1 — LangChain Foundations

Stage 1 establishes the core HelpDesk functionality using a single LangChain agent.

## Implemented

- Single LangChain agent
- Multiple domain-specific tools
- Tool calling
- Pydantic structured responses
- Modular tool architecture
- JSON knowledge base
- LangChain PIIMiddleware
- Email redaction
- Groq LLM integration

## Supported Domains

- Student profiles
- Course information
- Fee information
- Hostel information
- Frequently asked questions

## Example Query

Show me the profile of student S001.

The agent identifies the appropriate tool, retrieves the relevant information, and returns a structured response.

---

# Stage 2 — LangGraph Workflow

Stage 2 introduces LangGraph and moves the system from a single-agent workflow to a graph-based architecture.

## Implemented

- LangGraph StateGraph
- Shared graph state
- Query routing
- Conditional edges
- Specialist nodes
- Domain-based query classification
- Supervisor-style workflow

The routing layer identifies the specialist domain required for a request:

- student
- academic
- finance
- hostel

This stage provides the foundation for the multi-agent architecture developed in Stage 3.

---

# Stage 3 — Deep Multi-Agent Collaboration

Stage 3 extends the Stage 2 architecture into a multi-agent system capable of handling requests that require information from multiple university domains.

## Architecture

User Query
     │
     ▼
  Planner
     │
     ▼
Execution Plan
     │
     ▼
  Executor
     │
 ┌───┼───────────────┐
 ▼   ▼       ▼       ▼
Student Academic Finance Hostel
 Agent   Agent   Agent   Agent
   │       │       │       │
   └───────┴───────┴───────┘
               │
               ▼
          Aggregator
               │
               ▼
       Structured Response

---

## Planner

The Planner analyzes the user's request and identifies all specialist domains required to answer it.

Example:

User:
Show me the profile of student S001, their fee balance, and hostel status.

Planner:
["student", "finance", "hostel"]

The Planner does not answer the user. It creates an execution plan for the Executor.

---

## Executor

The Executor receives the destinations selected by the Planner and delegates domain-specific tasks to the appropriate specialist agents.

For example:

Planner
   ↓
["student", "finance", "hostel"]
   ↓
Executor
   ├── Student Agent
   ├── Finance Agent
   └── Hostel Agent

Each specialist receives a task focused on its own domain.

---

## Specialist Agents

| Agent | Responsibility |
|---|---|
| Student Agent | Student profile information |
| Academic Agent | Courses, prerequisites, registration |
| Finance Agent | Fees, payments, balances |
| Hostel Agent | Hostel status and allocation |

Each specialist uses domain-specific tools to retrieve relevant information from the university dataset.

---

## Aggregator

The Aggregator receives the results produced by the specialist agents and combines them into a single final response.

This separates information retrieval from final response generation.

Information Retrieval
        ↓
Specialist Agents
        ↓
Information Aggregation
        ↓
Final Response

The final output is validated using the HelpDeskResponse Pydantic model.

---

# Structured Response

Final responses follow the Pydantic model:

class HelpDeskResponse(BaseModel):
    success: bool
    category: str
    message: str
    recommended_action: Optional[str] = None

This provides a consistent response format across the system.

---

# Multi-Domain Query Handling

One of the main goals of Stage 3 is to handle queries that require multiple specialists.

## Example

Show me the profile of student S001, their fee balance, and hostel status.

The Planner identifies:

student
finance
hostel

The Executor delegates the appropriate tasks.

The specialist agents retrieve the relevant information.

The Aggregator combines the results.

## Example Final Response

Student: Ali Ahmed
Program: BS Computer Science
Semester: 7
CGPA: 2.3
Advisor: Dr. Sarah Khan

Fee Balance: 71,894
Total Fee: 190,000
Paid: 118,106
Due Date: 2026-09-15

Hostel Status: Pending

---

# Testing & Validation

Stage 3 was validated using single-domain and multi-domain queries.

| Test | Domains | Status |
|---|---|---|
| Student profile | Student | Passed |
| Course registration + hostel status | Academic + Hostel | Passed |
| Profile + fee balance + hostel | Student + Finance + Hostel | Passed |

## Final End-to-End Test

Query:

Show me the profile of student S001, their fee balance, and hostel status.

The system successfully:

1. Identified three required domains.
2. Delegated tasks to three specialist agents.
3. Retrieved the relevant information.
4. Aggregated the results.
5. Returned a valid structured HelpDeskResponse.

---

# Dataset

This project uses a synthetic university dataset created for development and demonstration purposes.

The dataset contains representative information for:

- Student records
- Course catalog
- Fee information
- Hostel records
- University FAQs

The data is stored as JSON files to simplify development.

The architecture is designed so that the data layer could later be replaced with a production database or university API.

No real student records are used in this project.

---

# Example Queries

## Student

Show me the profile of student S001.

## Academic

Tell me about CS301.

## Finance

Check the fee balance for student S001.

## Hostel

What is the hostel status of student S001?

## Multi-Domain

Can I register for CS401 and what is the hostel status of student S001?

## Complex Multi-Domain

Show me the profile of student S001, their fee balance, and hostel status.

---

# Privacy & Middleware

The project uses LangChain PIIMiddleware to redact sensitive information such as email addresses before information is returned to the user.

This demonstrates how privacy-related processing can be integrated into the agent workflow.

---

# Development Progress

| Stage | Focus | Status |
|---|---|---|
| Stage 1 | LangChain + Tools | Completed |
| Stage 2 | LangGraph + Routing | Completed |
| Stage 3 | Multi-Agent Collaboration | Completed |

---

# Future Improvements

- Persistent conversation memory
- User authentication and identity-aware queries
- Parallel specialist execution
- Human-in-the-loop escalation
- Database/API integration
- Additional university departments
- Production deployment
- Evaluation and observability

---

# Project Summary

University HelpDesk AI demonstrates the progressive development of an AI-powered university support system:

LangChain
   ↓
LangGraph
   ↓
Multi-Agent System

The final system can plan complex requests, delegate tasks to specialist agents, retrieve information using domain-specific tools, and aggregate the results into a structured response.
---

## Author

**Rabail Inshra**

University HelpDesk AI  
A multi-stage project exploring LangChain, LangGraph, tool calling, structured outputs, and multi-agent collaboration.

---