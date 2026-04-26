import os
import shutil

# 👇 Change this to YOUR Downloads folder
folder_path = r"C:\Users\BE AWEAR\Downloads"

# File types
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Python Files": [".py"],
    "Archives": [".zip", ".rar"]
}

def organize_files(path):
    if not os.path.exists(path):
        print("Folder not found!")
        return

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        file_ext = os.path.splitext(file)[1].lower()
        moved = False

        for folder_name, extensions in file_types.items():
            if file_ext in extensions:
                target_folder = os.path.join(path, folder_name)

                os.makedirs(target_folder, exist_ok=True)

                shutil.move(file_path, os.path.join(target_folder, file))

                print(f"Moved: {file} → {folder_name}")
                moved = True
                break

        if not moved:
            other_folder = os.path.join(path, "Others")
            os.makedirs(other_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(other_folder, file))

            print(f"Moved: {file} → Others")


organize_files(folder_path)

print("\nDone! Folder organized.")