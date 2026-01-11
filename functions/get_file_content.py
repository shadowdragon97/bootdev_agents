import os

from google.genai import types


def get_file_content(working_directory, file_path):

    pwd = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(pwd, file_path))

    if not os.path.isdir(pwd):
        raise Exception(f"Error: Not a directory: {working_directory}")
    if not os.path.isfile(target_file):
        raise Exception(
            f'Error: File not found or is not a regular file: "{file_path}"'
        )

    valid_target_dir = os.path.commonpath([pwd, target_file]) == pwd
    if not valid_target_dir:
        raise Exception(
            f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        )

    print(f"hiii: {target_file}")

    MAX_CHARS = 10000

    try:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
    except Exception as e:
        print(e)

    return f"file_content_string"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the contents of the specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get content from, relative to the working firectory",
            ),
        },
    ),
)
