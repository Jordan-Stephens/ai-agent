from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content

def test():
    spacer = "-" * 30
    print("Testing get_file_content")
    print(spacer)
    print(spacer)
    print(spacer)
    print(get_file_content("calculator", "main.py"))
    print(spacer)
    print(spacer)
    print(spacer)
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(spacer)
    print(spacer)
    print(spacer)
    print(get_file_content("calculator", "/bin/cat"))
    print(spacer)
    print(spacer)
    print(spacer)
    print(get_file_content("calculator", "pkg/does_not_exist.py"))    

 
    
test()
    
    