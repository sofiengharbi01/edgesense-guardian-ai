import os

from dotenv import load_dotenv


def main():
    print("========================================")
    print("Testing environment configuration")
    print("========================================")

    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")

    assert api_key is not None, (
        "OPENAI_API_KEY is not configured."
    )

    assert api_key.strip() != "", (
        "OPENAI_API_KEY is empty."
    )

    print("OPENAI_API_KEY is configured.")
    print("Environment configuration test passed!")


if __name__ == "__main__":
    main()
