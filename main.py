import os
import sys
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv

from functions.get_files_info import schema_get_files_info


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
    
    available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
    ]
)
    
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents= messages,
        config= types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions]
        ),
    )
    if verbose == True:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens:", response.usage_metadata.prompt_token_count)
        print(f"Response tokens:", response.usage_metadata.candidates_token_count)

    if  response.function_calls:
        print(f"Calling function: {response.function_calls[0].name}({response.function_calls[0].args})")
    else:

        print("Response:")
        print(response.text)



if __name__ == "__main__":
    main()