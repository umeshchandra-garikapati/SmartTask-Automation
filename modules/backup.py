
# SMARTTASK - AUTOMATIC BACKUP SYSTEM

from pathlib import Path
from datetime import datetime
import shutil


# 1. Create the backup function

def create_backup(source_folder, backup_folder, dry_run=True):

    source = Path(source_folder).expanduser().resolve()
    backup_root = Path(backup_folder).expanduser().resolve()

    # 2. Validate source folder

    if not source.exists() or not source.is_dir():
        print("Error: Source folder does not exist.")
        return

    # 3. Prevent backup folder from being inside source

    if backup_root == source or source in backup_root.parents:
        print("Error: Backup folder cannot be inside source folder.")
        return

    # 4. Count files to be backed up

    total_files = sum(
        1 for item in source.rglob("*") if item.is_file()
    )

    # 5. Generate a timestamp

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_path = backup_root / f"backup_{timestamp}"

    # 6. Preview backup operation

    print("\nSMARTTASK BACKUP SYSTEM")
    print("=======================")

    print("Source:", source)
    print("Destination:", backup_path)
    print("Files found:", total_files)

    if dry_run:
        print("\n[PREVIEW] Backup is ready.")
        print("No files have been copied.")
        return

    # 7. Create backup directory

    backup_root.mkdir(parents=True, exist_ok=True)

    try:

        # 8. Copy complete folder with metadata

        shutil.copytree(
            source,
            backup_path,
            copy_function=shutil.copy2
        )

        print("\n[SUCCESS] Backup completed!")
        print("Backup location:", backup_path)
        print("Total files backed up:", total_files)

    except (OSError, shutil.Error) as error:

        print("\n[ERROR] Backup failed:", error)


# 9. Execute the program

if __name__ == "__main__":

    project_folder = Path(__file__).resolve().parent.parent

    source_folder = project_folder / "test_files"

    backup_folder = project_folder / "backups"

    create_backup(
        source_folder,
        backup_folder,
        dry_run=False    
        )
