
# SMARTTASK - FILE ORGANIZER

from pathlib import Path
import shutil


# 1. Define file categories

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".txt", ".docx", ".xlsx", ".pptx"]
}


# 2. Identify the category of a file

def get_category(file):

    extension = file.suffix.lower()

    for category, extensions in FILE_TYPES.items():

        if extension in extensions:
            return category

    return "Others"


# 3. Avoid overwriting files with duplicate names

def get_unique_destination(destination):

    if not destination.exists():
        return destination

    counter = 1

    while True:

        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )

        new_destination = (
            destination.parent / new_name
        )

        if not new_destination.exists():
            return new_destination

        counter += 1


# 4. Main organizer function

def organize_files(source_dir, dry_run=True):

    source = Path(source_dir).expanduser()

    if not source.exists() or not source.is_dir():
        print("Error: Invalid folder path.")
        return

    files = list(source.iterdir())

    moved_count = 0

    for file in files:

        if not file.is_file():
            continue

        category = get_category(file)

        destination_folder = source / category

        destination = destination_folder / file.name

        destination = get_unique_destination(destination)

        if dry_run:
            print(f"[PREVIEW] {file.name} -> {category}")
            continue

        destination_folder.mkdir(exist_ok=True)

        shutil.move(str(file), str(destination))

        print(f"[MOVED] {file.name} -> {category}")

        moved_count += 1

    if dry_run:
        print("\nPreview completed. No files were moved.")
    else:
        print(f"\nSuccessfully organized {moved_count} files.")


# 5. Execute the program

if __name__ == "__main__":
    # Testing code here
    pass

    test_folder = Path(__file__).resolve().parent.parent / "test_files"

