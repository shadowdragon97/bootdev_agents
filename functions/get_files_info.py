import os

from google.genai import types


def get_files_info(working_directory, directory):

    pwd = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(pwd, directory))

    if not os.path.isdir(pwd):
        raise Exception(f'Error: "{working_directory}" is not a directory')
    if not os.path.isdir(target_dir):
        raise Exception(f'Error: "{directory}" is not a directory')

    valid_target_dir = os.path.commonpath([pwd, target_dir]) == pwd
    if not valid_target_dir:
        raise Exception(
            f'f\'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        )

    #    print(f"pwd: {pwd}")
    #    print(f"target: {target_dir}")

    dir_contents = os.listdir(target_dir)
    ret_str = ""
    for con in dir_contents:
        content = os.path.normpath(os.path.join(target_dir, con))
        is_dir = os.path.isdir(content)
        file_size = os.path.getsize(content)
        str = f"- {con}: file_size={file_size} bytes, is_dir={is_dir}"
        ret_str = ret_str + str + "\n"
    #        print(str)
    return ret_str


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["directory"],
    ),
)
