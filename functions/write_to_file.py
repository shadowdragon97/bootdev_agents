import os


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
