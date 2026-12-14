from agent.guardian import create_guardian_agent


def main():
    print("========================================")
    print("Testing Guardian AI agent creation")
    print("========================================")

    agent = create_guardian_agent()

    assert agent is not None

    print("Guardian AI agent created successfully.")
    print()
    print("Agent creation test passed!")


if __name__ == "__main__":
    main()
