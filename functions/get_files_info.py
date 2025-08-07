# get_files_info.py
import os

def get_files_info(working_directory, directory="."):

    full_path = os.path.join(working_directory, directory)
    absolute_path = os.path.abspath(full_path)

    if not working_directory in absolute_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    file_info = []
    for file in os.listdir(full_path):
            file_info.append(f"-{file}: file_size={os.path.getsize(f"{full_path}/{file}")} bytes, is_dir={os.path.isdir(f"{full_path}/{file}")}")

    return "\n".join(file_info)
