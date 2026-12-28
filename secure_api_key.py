import os

def get_api_key():
    api_key = os.getenv("AI_API_KEY")

    if not api_key:
        raise ValueError("AI_API_KEY environment variable is missing.")

    return api_key


def main():
    try:
        api_key = get_api_key()
        print("API key successfully loaded.")
        print(f"Key exists: {bool(api_key)}")

    except ValueError as error:
        print(f"Configuration error: {error}")


if __name__ == "__main__":
    main()