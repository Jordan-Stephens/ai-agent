import os
import sys
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv

from config import MAX_STEPS
from call_function import call_function
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file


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
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)
    
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    system_prompt = """
    You are an AI software engineer with access to a set of tools that allow you to inspect, modify, and run code in a project directory.

    You have the following tools available, and you should use them to gather information, read/write files, and run code as needed to answer the user's request:
    - get_files_info: list file names and metadata in the current project
    - get_file_content: read the content of a file
    - write_file_content: write or modify a file
    - run_python: run a python file and collect its output

    When you receive a user request, begin by gathering sufficient information using the available tools (for example, by listing files and reading relevant ones). Use the tools iteratively as necessary to accomplish the request. Once you have achieved the user’s goal or answered their question, return your complete answer as plain text.

    Only return a text answer when you are finished, otherwise continue acting step by step.

    Always cite the files and code you actually examined.
    Do not make assumptions if the information is not present.
"""


    for step in range(MAX_STEPS):

        response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents= messages,
            config= types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions]
            ),
        )

        if response.candidates:
            messages.append(response.candidates[0].content)

        if verbose == True:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens:", response.usage_metadata.prompt_token_count)
            print(f"Response tokens:", response.usage_metadata.candidates_token_count)

        if  response.function_calls:
            function_result = call_function(response.function_calls[0], verbose)
            messages.append(types.Content(role="tool", parts=function_result.parts))
            
            if not function_result.parts[0].function_response.response:
                raise Exception("No response? idk")

            if verbose == True:
                print(f"-> {function_result.parts[0].function_response.response}")
        
        if response.text and not response.function_calls:
            print("Response:")
            print(response.text)  
            break     



if __name__ == "__main__":
    main()