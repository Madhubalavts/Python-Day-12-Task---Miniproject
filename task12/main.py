import file_manager as fm

fm.write_to_file("sample.txt", "Hello, World!\n")
fm.append_to_file("sample.txt", "Appended line.\n")
print("File content:\n", fm.read_file("sample.txt"))
