from typing import is_protocol
import os
from dotenv import load_dotenv
import argparse
from google import genai
from google.genai import types
from system_prompt import system_prompt
from call_function import available_functions
from call_function import call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("API KEY not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    is_verbose = args.verbose
    user_prompt = args.user_prompt.strip()

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    usage_metadata = response.usage_metadata
    if not usage_metadata:
        raise RuntimeError("Failed to access token metadata")

    if is_verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
        print(f"Response tokens: {usage_metadata.candidates_token_count}")

    if not response.function_calls:
        print("Response:")
        print(response.text)
        return

    function_responses: list[types.Part] = []
    for function_call in response.function_calls:
        result = call_function(function_call, is_verbose)

        if (
            not result.parts
            or not result.parts[0].function_response
            or not result.parts[0].function_response.response
        ):
            raise Exception(f"Empty function response for {function_call.name}")

        if is_verbose:
            print(f"-> {result.parts[0].function_response.response}")
        function_responses.append(result.parts[0])


if __name__ == "__main__":
    main()
