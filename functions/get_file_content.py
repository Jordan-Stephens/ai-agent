#get_file_content.py
import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)

    if not working_directory in os.path.abspath(full_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    with open(full_path, "r") as f:
        file_content_string = f.read(MAX_CHARS)

    return file_content_string
