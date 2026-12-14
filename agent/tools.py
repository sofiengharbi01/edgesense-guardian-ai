import json
import time
from pathlib import Path

from iot.device_manager import DeviceManager


BASE_DIR = Path(__file__).resolve().parent.parent


# Shared DeviceManager instance.
device_manager = DeviceManager()


def get_device_status(device_id: str):
    """
    Get the latest sensor reading for an IoT device.

    Args:
        device_id: The unique device identifier.

    Returns:
        A dictionary containing the latest sensor reading,
        or an error message if the device does not exist.
    """

    reading = device_manager.get_device_status(device_id)

    if reading is None:
        return {
            "error": f"Device '{device_id}' does not exist."
        }

    # Advance the simulation so the next reading
    # represents the next 30-second time step.
    device_manager.advance_time()

    return reading


def get_sensor_history(device_id: str, limit: int = 5):
    """
    Get recent sensor readings for an IoT device.

    Args:
        device_id: The unique device identifier.
        limit: Maximum number of recent readings to return.

    Returns:
        A dictionary containing the device history,
        or an error message if the device does not exist.
    """

    history = device_manager.get_sensor_history(
        device_id,
        limit=limit
    )

    if history is None:
        return {
            "error": f"Device '{device_id}' does not exist."
        }

    return {
        "device_id": device_id.upper(),
        "readings": history,
        "count": len(history)
    }

def search_maintenance_knowledge(query: str):
    """
    Search the EdgeSense maintenance knowledge base.

    Args:
        query: Keywords or question related to maintenance.

    Returns:
        Relevant sections from the maintenance knowledge base.
    """

    knowledge_dir = BASE_DIR / "knowledge"

    files = [
        knowledge_dir / "maintenance_rules.txt",
        knowledge_dir / "device_manual.txt",
    ]

    query_words = query.lower().split()

    results = []

    for file_path in files:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        paragraphs = content.split("\n\n")

        for paragraph in paragraphs:
            paragraph_lower = paragraph.lower()

            if any(word in paragraph_lower for word in query_words):
                results.append({
                    "source": file_path.name,
                    "content": paragraph.strip()
                })

    if not results:
        return {
            "query": query,
            "results": [],
            "message": "No relevant maintenance knowledge found."
        }

    return {
        "query": query,
        "results": results,
        "count": len(results)
    }

def create_maintenance_ticket(
    device_id: str,
    issue: str,
    priority: str = "MEDIUM"
):
    """
    Create a maintenance ticket for an IoT device.

    Creating a ticket does not mean that the device
    has been physically repaired.

    Args:
        device_id: Unique device identifier.
        issue: Description of the suspected issue.
        priority: Ticket priority.

    Returns:
        The created ticket or an error message.
    """

    device_id = device_id.upper()

    if device_id not in device_manager.devices:
        return {
            "error": f"Device '{device_id}' does not exist."
        }

    allowed_priorities = {
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL",
    }

    priority = priority.upper()

    if priority not in allowed_priorities:
        return {
            "error": (
                f"Invalid priority '{priority}'. "
                f"Allowed values: "
                f"{', '.join(sorted(allowed_priorities))}."
            )
        }

    tickets_file = BASE_DIR / "database" / "tickets.json"

    with open(tickets_file, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    ticket_id = f"TICKET_{len(tickets) + 1:04d}"

    ticket = {
        "ticket_id": ticket_id,
        "device_id": device_id,
        "issue": issue,
        "priority": priority,
        "status": "OPEN",
        "created_at": time.strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
    }

    tickets.append(ticket)

    with open(
        tickets_file,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            tickets,
            file,
            indent=2,
            ensure_ascii=False
        )

    return ticket
