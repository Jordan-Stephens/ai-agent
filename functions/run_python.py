# run_python.py
import os
from google.genai import types
import subprocess

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description=f"Exectutes a python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the targeted file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Optional additional arguments to pass when executing a python file. if not provided passes nothing.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    command = ["python", file_path] + args

    try:    
        completed_process = subprocess.run(command, capture_output=True, text = True, timeout=30, cwd=working_directory)
    except Exception as e:
        return f"Error: executing Python file: {e}"

    if not completed_process.stdout.strip() and not completed_process.stderr.strip():
        return "No output produced."
    if completed_process.returncode != 0:
        return "\n".join([
        f"STDOUT: {completed_process.stdout}",
        f"STDERR: {completed_process.stderr}",
        f"Process exited with code {completed_process.returncode}"
    ])
    
    return "\n".join([
        f"STDOUT: {completed_process.stdout}",
        f"STDERR: {completed_process.stderr}"
    ])

