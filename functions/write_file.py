#write_file.py
import os

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)

    if not working_directory in os.path.abspath(full_path):
        return f'Error: Cannot write to "{file_path}" as it is outside of the permitted working directory'
    
    if not os.path.exists(os.path.dirname(full_path)):
        os.makedirs(os.path.dirname(full_path))

    with open(full_path, "w") as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
