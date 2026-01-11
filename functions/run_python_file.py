import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    pwd = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(pwd, file_path))

    if not ".py" in file_path:
        raise Exception(f'Error: "{file_path}" is not a Python file')

    if not os.path.isdir(pwd):
        raise Exception(f"Error: Not a directory: {working_directory}")
    if not os.path.isfile(target_file):
        raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')

    valid_target_dir = os.path.commonpath([pwd, target_file]) == pwd
    if not valid_target_dir:
        raise Exception(
            f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        )

    try:
        command = ["python", target_file]
        if args is not None:
            command.extend(args)

        runn = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=30,
            text=True,
        )
        if runn.returncode != 0:
            raise Exception(f"Process exited with code {runn.returncode}")
        if runn.stderr is None and runn.stdout is None:
            raise Exception("No output")
        output_str = ""
        if runn.stdout is not None:
            output_str += f"STDOUT: {runn.stdout}"
        if runn.stderr is not None:
            output_str += f"STDERR: {runn.stderr}"

        return f"{output_str}"
    except subprocess.TimeoutExpired:
        return "Error: Process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the given python file as file_path, including any optional args(default value is None)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the python file to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional arguments, includes the arguments to pass to the python file",
            ),
        },
    ),
)
