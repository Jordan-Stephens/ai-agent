#write_file.py
import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description=f"Opens a file and write to it replacing the current contents of the file with the new content, will also create directories and files if they do not already exist, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the targeted file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The new content of the file"

            )
        },
    ),
)

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside of the permitted working directory'
    
    if not os.path.exists(os.path.dirname(full_path)):
        os.makedirs(os.path.dirname(full_path))

    with open(full_path, "w") as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
