
# SMARTTASK AUTOMATION SYSTEM

from pathlib import Path
from modules.backup import create_backup
from modules import file_organizer
from modules import excel_automation
from modules import email_automation

# 1. Display the main menu

def display_menu():

    print("\n================================")
    print("       SMARTTASK AUTOMATION")
    print("================================")

    print("1. File Organizer")
    print("2. Automatic Backup")
    print("3. Excel Automation")
    print("4. Email Automation")
    print("5. Exit")

    print("================================")


# 2. Main program

def main():

    while True:

        display_menu()

        choice = input("Enter your choice: ")

        # File Organizer
        if choice == "1":
            print("File Organizer selected")

            project_folder = Path(__file__).resolve().parent
            source_folder = project_folder / "test_files"

            file_organizer.organize_files(
                source_folder,
                dry_run=True
            )

        # Automatic Backup
        elif choice == "2":


            project_folder = Path(__file__).resolve().parent

            source_folder = project_folder / "test_files"

            backup_folder = project_folder / "backups"

            create_backup(
                source_folder,
                backup_folder,
                dry_run=True
            )

            confirm = input("\nCreate this backup? (y/n): ")

            if confirm.strip().lower() == "y":

                create_backup(
                    source_folder,
                    backup_folder,
                    dry_run=False
                )

            else:

                print("Backup cancelled.")

        # Excel Automation
        
        elif choice == "3":
            print("Excel Automation selected")

            project_folder = Path(__file__).resolve().parent
            excel_file = project_folder / "test_files" / "students.xlsx"

            excel_automation.process_excel()



        # Email Automation

        elif choice == "4":

            print("Email Automation selected")
            email_automation.send_email()
        # Exit

        elif choice == "5":

            print("Thank you for using SmartTask!")
            break

        else:

            print("Invalid choice. Please try again.")


# 3. Program execution

if __name__ == "__main__":

    main()