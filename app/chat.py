from agent.guardian import create_guardian_agent
from openai import RateLimitError


def main():
    print("========================================")
    print("       EdgeSense Guardian AI")
    print("========================================")
    print()
    print("Type 'exit' to quit.")
    print()

    agent = create_guardian_agent()

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        print()
        print("Guardian AI is analyzing...")
        print()

        try:
            result = agent.invoke(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": question
                        }
                    ]
                }
            )

        except RateLimitError:
            print("Guardian AI:")
            print()
            print(
                "The AI service is temporarily unavailable because "
                "the request limit has been reached."
            )
            print("Please try again later.")
            print()
            continue

        except Exception as error:
            print("Guardian AI:")
            print()
            print(
                "I encountered a temporary problem while processing "
                "your request."
            )
            print(f"Error: {error}")
            print()
            continue

        final_message = result["messages"][-1]

        if isinstance(final_message.content, list):
            text_parts = []

            for item in final_message.content:
                if isinstance(item, dict) and item.get("type") == "text":
                    text_parts.append(item.get("text", ""))

            answer = "\n".join(text_parts)

        else:
            answer = final_message.content

        print("Guardian AI:")
        print()
        print(answer)
        print()


if __name__ == "__main__":
    main()
