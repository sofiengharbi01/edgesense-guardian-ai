import json
from pathlib import Path

from agent.tools import (
    get_device_status,
    get_sensor_history,
    search_maintenance_knowledge,
    create_maintenance_ticket,
    device_manager,
)


def main():
    tickets_file = Path(__file__).resolve().parent.parent / "database" / "tickets.json"

    with open(tickets_file, "w", encoding="utf-8") as file:
        json.dump([], file, indent=2)

    print("========================================")
    print("Testing get_device_status")
    print("========================================")

    result = get_device_status("MOTOR_07")

    print(result)
    print()

    assert result["device_id"] == "MOTOR_07"
    assert "temperature_c" in result
    assert "vibration_mm_s" in result
    assert "battery_percent" in result
    assert "rssi_dbm" in result

    print("Valid device test passed!")
    print()


    print("========================================")
    print("Testing unknown device")
    print("========================================")

    result = get_device_status("MOTOR_99")

    print(result)
    print()

    assert "error" in result

    print("Unknown device test passed!")
    print()


    print("========================================")
    print("Testing sensor history")
    print("========================================")

    # Generate several readings for MOTOR_07.
    get_device_status("MOTOR_07")

    device_manager.advance_time()

    get_device_status("MOTOR_07")

    device_manager.advance_time()

    get_device_status("MOTOR_07")

    history = get_sensor_history("MOTOR_07")

    print(history)
    print()

    assert history["device_id"] == "MOTOR_07"
    assert history["count"] == 4
    assert len(history["readings"]) == 4

    print("History test passed!")
    print()


    print("========================================")
    print("Testing history limit")
    print("========================================")

    limited_history = get_sensor_history(
        "MOTOR_07",
        limit=2
    )

    print(limited_history)
    print()

    assert limited_history["count"] == 2
    assert len(limited_history["readings"]) == 2

    print("History limit test passed!")
    print()


    print("========================================")
    print("Testing unknown device history")
    print("========================================")

    result = get_sensor_history("MOTOR_99")

    print(result)
    print()

    assert "error" in result

    print("Unknown history test passed!")
    print()

    print("========================================")
    print("Testing maintenance knowledge")
    print("========================================")

    knowledge = search_maintenance_knowledge(
        "high temperature motor"
    )

    print(knowledge)
    print()

    assert "results" in knowledge
    assert knowledge["count"] > 0

    print("Maintenance knowledge test passed!")
    print()


    print("========================================")
    print("Testing unknown knowledge query")
    print("========================================")

    knowledge = search_maintenance_knowledge(
        "quantum banana engine"
    )

    print(knowledge)
    print()

    assert knowledge["results"] == []

    print("Unknown knowledge query test passed!")
    print()

    print("========================================")
    print("Testing maintenance ticket")
    print("========================================")

    ticket = create_maintenance_ticket(
        "MOTOR_07",
        "High temperature and vibration detected.",
        "CRITICAL"
    )

    print(ticket)
    print()

    assert ticket["ticket_id"] == "TICKET_0001"
    assert ticket["device_id"] == "MOTOR_07"
    assert ticket["priority"] == "CRITICAL"
    assert ticket["status"] == "OPEN"

    print("Maintenance ticket test passed!")
    print()


    print("========================================")
    print("Testing ticket for unknown device")
    print("========================================")

    ticket = create_maintenance_ticket(
        "MOTOR_99",
        "Unknown device issue.",
        "HIGH"
    )

    print(ticket)
    print()

    assert "error" in ticket

    print("Unknown device ticket test passed!")
    print()


    print("========================================")
    print("Testing invalid priority")
    print("========================================")

    ticket = create_maintenance_ticket(
        "MOTOR_07",
        "Test issue.",
        "URGENT"
    )

    print(ticket)
    print()

    assert "error" in ticket

    print("Invalid priority test passed!")
    print()


    print("========================================")
    print("ALL TOOL TESTS PASSED!")
    print("========================================")


if __name__ == "__main__":
    main()
