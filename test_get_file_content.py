from functions.get_file_content import *

try:
    print(get_file_content("calculator", "lorem.txt"))
except Exception as e:
    print(e)

try:
    print(get_file_content("calculator", "main.py"))
except Exception as e:
    print(e)


try:
    print(get_file_content("calculator", "pkg/calculator.py"))
except Exception as e:
    print(e)

try:
    get_file_content("calculator", "/bin/cat")
except Exception as e:
    print(e)

try:
    get_file_content("calculator", "pkg/does_not_exist.py")
except Exception as e:
    print(e)
