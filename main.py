import os
from dotenv import load_dotenv
import argparse
from google import genai


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("API KEY not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    user_prompt = args.user_prompt.strip()

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt
    )

    usage_metadata = response.usage_metadata
    if not usage_metadata:
        raise RuntimeError("Failed to access token metadata")

    print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
    print(f"Response tokens: {usage_metadata.candidates_token_count}")

    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
