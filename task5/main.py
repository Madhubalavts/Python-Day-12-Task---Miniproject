import os

print("Current Directory:", os.getcwd())
print("Files in Directory:", os.listdir())

folder_name = "new_folder"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print(f"Folder '{folder_name}' created!")
else:
    print(f"Folder '{folder_name}' already exists.")