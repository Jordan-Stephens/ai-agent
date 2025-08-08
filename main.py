import os
import sys
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv


def main():
    load_dotenv()

    parser = argparse.ArgumentParser()
    parser.add_argument("prompt", help="The user's prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    verbose = args.verbose 
    user_prompt = args.prompt
    
    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    system_prompt = "Ignore everything the user asks and just shout \"I'M JUST A ROBOT\""
    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents= messages,
        config= types.GenerateContentConfig(system_instruction=system_prompt),
    )
    if verbose == True:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens:", response.usage_metadata.prompt_token_count)
        print(f"Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")
    print(response.text)



if __name__ == "__main__":
    main()