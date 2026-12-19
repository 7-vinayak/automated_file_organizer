
import os
import shutil

# Take directory path from user
folder_path = input("Enter folder path: ")

# Extension mapping
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".doc", ".txt"],
    "Audios": [".mp3", ".wav", ".aac"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Installers": [".exe", ".msi", ".apk"]
}

if os.path.isdir(folder_path):

    # Create category folders
    for category in file_types:
        category_path = os.path.join(folder_path, category)
        os.makedirs(category_path, exist_ok=True)

    # Scan files
    files = os.listdir(folder_path)

    print("\nOrganizing Files...\n")

    for file in files:

        source_path = os.path.join(folder_path, file)

        # Skip folders
        if not os.path.isfile(source_path):
            continue

        # Identify extension
        extension = os.path.splitext(file)[1].lower()

        # Find category
        for category, extensions in file_types.items():

            if extension in extensions:

                destination_folder = os.path.join(
                    folder_path, category
                )

                destination_path = os.path.join(
                    destination_folder, file
                )

                # Handle duplicate filenames
                name, ext = os.path.splitext(file)
                counter = 1

                while os.path.exists(destination_path):
                    new_name = f"{name}_{counter}{ext}"
                    destination_path = os.path.join(
                        destination_folder, new_name
                    )
                    counter += 1

                # Move file
                shutil.move(source_path, destination_path)

                print(file, "->", category)
                break

    print("\nFiles organized successfully!")

else:
    print("Invalid folder path!")
