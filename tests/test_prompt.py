from agent.prompts import GUARDIAN_SYSTEM_PROMPT


def main():
    print("========================================")
    print("Testing Guardian AI system prompt")
    print("========================================")

    assert GUARDIAN_SYSTEM_PROMPT.strip()

    assert "Guardian AI" in GUARDIAN_SYSTEM_PROMPT
    assert "get_device_status" in GUARDIAN_SYSTEM_PROMPT
    assert "get_sensor_history" in GUARDIAN_SYSTEM_PROMPT
    assert "search_maintenance_knowledge" in GUARDIAN_SYSTEM_PROMPT
    assert "create_maintenance_ticket" in GUARDIAN_SYSTEM_PROMPT

    assert "Never claim that a physical component has been repaired" in (
        GUARDIAN_SYSTEM_PROMPT
    )

    assert "Do not invent sensor readings" in GUARDIAN_SYSTEM_PROMPT

    print("System prompt loaded successfully.")
    print()
    print("Prompt length:", len(GUARDIAN_SYSTEM_PROMPT), "characters")
    print()
    print("All prompt tests passed!")


if __name__ == "__main__":
    main()
