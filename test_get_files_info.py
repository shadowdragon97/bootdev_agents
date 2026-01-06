from functions.get_files_info import *

try:
    print(f"Result for current directory:")
    print(get_files_info("calculator", "."))
except Exception as e:
    print('Error: Cannot list "{e}" as it is outside the permitted working directory')

try:
    print(f"Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
except Exception as e:
    print('Error: Cannot list "pkg" as it is outside the permitted working directory')

try:
    print(get_files_info("calculator", "/bin"))
except Exception as e:
    print('Error: Cannot list "/bin" as it is outside the permitted working directory')

try:
    print(get_files_info("calculator", "../"))
except Exception as e:
    print('Error: Cannot list "../" as it is outside the permitted working directory')
