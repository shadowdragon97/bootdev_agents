import os

from google.genai import types


def write_file(working_directory, file_path, content):

    pwd = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(pwd, file_path))

    if not os.path.isdir(pwd):
        raise Exception(f"Error: Not a directory: {working_directory}")
    if os.path.isdir(target_file):
        raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')

    valid_target_dir = os.path.commonpath([pwd, target_file]) == pwd
    if not valid_target_dir:
        raise Exception(
            f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        )

    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    try:
        with open(target_file, "w") as f:
            f.write(content)
    except Exception as e:
        print(e)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content to the given file_path relative to the file path, if the file already exists it replaces the entire file if the file doesn't exist creates the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write the content to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The entire content to be written to the file",
            ),
        },
    ),
)
