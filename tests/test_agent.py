from agent.guardian import create_guardian_agent


def main():
    print("========================================")
    print("Testing Guardian AI agent creation")
    print("========================================")

    agent = create_guardian_agent()

    print(agent)
    print()

    assert agent is not None

    print("Guardian AI agent creation test passed!")
    print()
    print("========================================")
    print("ALL AGENT TESTS PASSED!")
    print("========================================")


if __name__ == "__main__":
    main()
