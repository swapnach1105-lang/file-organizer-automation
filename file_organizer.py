
import os
import shutil

folder_path = input("Enter folder path: ")

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".doc"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Others": []
}

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        extension = os.path.splitext(file)[1].lower()

        category = "Others"

        for folder, extensions in file_types.items():
            if extension in extensions:
                category = folder
                break

        target_folder = os.path.join(folder_path, category)
        os.makedirs(target_folder, exist_ok=True)

        shutil.move(
            file_path,
            os.path.join(target_folder, file)
        )

print("Files organized successfully!")
