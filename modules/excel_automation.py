
# SMARTTASK - EXCEL AUTOMATION

from openpyxl import Workbook, load_workbook
from pathlib import Path


def process_excel():
    # 1. Locate project folder
    project_folder = Path(__file__).resolve().parent.parent

    # 2. Define Excel file location
    excel_file = project_folder / "test_files" / "students.xlsx"
    excel_file.parent.mkdir(parents=True, exist_ok=True)

    # 3. Create a workbook
    workbook = Workbook()

    # 4. Select active worksheet
    sheet = workbook.active
    sheet.title = "Students"

    # 5. Add column headings
    sheet.append(["Student ID", "Name", "Python Marks", "Excel Marks"])

    # 6. Add student records
    sheet.append([101, "Rahul", 85, 90])
    sheet.append([102, "Priya", 92, 95])
    sheet.append([103, "Arjun", 78, 82])
    sheet.append([104, "Sneha", 88, 91])

    # 7. Save Excel file
    workbook.save(excel_file)

    print("Excel file created successfully!")
    print(f"File location: {excel_file}")

    # 8. Read data from Excel
    workbook = load_workbook(excel_file)
    sheet = workbook["Students"]

    print("\nSTUDENT RECORDS")
    print("-----------------------------")

    for row in sheet.iter_rows(min_row=2, values_only=True):
        print(row)

    # 9. Calculate total and average marks
    print("\nSTUDENT PERFORMANCE")
    print("-----------------------------")

    for row in sheet.iter_rows(min_row=2, values_only=True):
        student_id, name, python_marks, excel_marks = row

        total = python_marks + excel_marks
        average = total / 2

        print(f"Name: {name}")
        print(f"Total Marks: {total}")
        print(f"Average Marks: {average}")
        print("-----------------------------")

    # 10. Generate automated report
    sheet["E1"] = "Total Marks"
    sheet["F1"] = "Average Marks"
    sheet["G1"] = "Result"

    for row_number in range(2, sheet.max_row + 1):
        python_marks = sheet.cell(row=row_number, column=3).value
        excel_marks = sheet.cell(row=row_number, column=4).value

        total = python_marks + excel_marks
        average = total / 2

        sheet.cell(row=row_number, column=5).value = total
        sheet.cell(row=row_number, column=6).value = average

        if average >= 85:
            result = "Excellent"
        elif average >= 60:
            result = "Pass"
        else:
            result = "Needs Improvement"

        sheet.cell(row=row_number, column=7).value = result

    # Save updated report
    workbook.save(excel_file)

    print("\nAutomated Excel Report Generated!")


if __name__ == "__main__":
    process_excel()
