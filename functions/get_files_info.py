# get_files_info.py
from google.genai import types
import os

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):

    full_path = os.path.join(working_directory, directory)
    absolute_path = os.path.abspath(full_path)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    file_info = []
    for file in os.listdir(full_path):
            file_info.append(f"-{file}: file_size={os.path.getsize(f"{full_path}/{file}")} bytes, is_dir={os.path.isdir(f"{full_path}/{file}")}")

    return "\n".join(file_info)
