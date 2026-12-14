import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_groq import ChatGroq

from agent.prompts import GUARDIAN_SYSTEM_PROMPT
from agent.tools import (
    get_device_status,
    get_sensor_history,
    search_maintenance_knowledge,
    create_maintenance_ticket,
)


load_dotenv()


@tool
def device_status(device_id: str):
    """Get the latest sensor reading for an IoT device."""
    return get_device_status(device_id)


@tool
def sensor_history(device_id: str, limit: int = 5):
    """Get recent sensor readings for an IoT device."""
    return get_sensor_history(device_id, limit)


@tool
def maintenance_knowledge(query: str):
    """Search the EdgeSense maintenance knowledge base."""
    return search_maintenance_knowledge(query)


@tool
def maintenance_ticket(
    device_id: str,
    issue: str,
    priority: str = "MEDIUM",
):
    """Create an OPEN maintenance ticket."""
    return create_maintenance_ticket(
        device_id,
        issue,
        priority,
    )


def create_guardian_agent(model_name=None, provider="openai"):
    """Create and return the Guardian AI agent."""

    if model_name is None:
        model_name = os.getenv(
            "GUARDIAN_PRIMARY_MODEL",
            "gpt-6-luna",
        )

    if provider == "groq":
        model = ChatGroq(
            model=model_name,
            api_key=os.getenv("GROQ_API_KEY"),
        )
    else:
        model = ChatOpenAI(
            model=model_name,
        )

    tools = [
        device_status,
        sensor_history,
        maintenance_knowledge,
        maintenance_ticket,
    ]

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=GUARDIAN_SYSTEM_PROMPT,
    )

    return agent
