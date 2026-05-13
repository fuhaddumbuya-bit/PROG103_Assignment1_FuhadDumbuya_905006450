# Attendance Tracking System
# SDG 4: Helps teachers in Sierra Leone track pupil attendance

SCHOOL_NAME = "Freetown Primary School"  # Constant
MAX_STUDENTS = 50  # Constant


def mark_attendance(register):
    """Function 1: Add/update a student record"""
    name = input("Enter student name: ").title()  # String, input

    if name in register:  # Decision: if/elif/else
        print(f"{name} already in register.")
        status = input("Update to Present/Absent? p/a: ").lower()
    else:
        status = input(f"Mark {name} as Present/Absent? p/a: ").lower()

    if status == 'p':
        register[name] = "Present"  # Dictionary data type
        print(f"{name} marked Present.")
    elif status == 'a':
        register[name] = "Absent"
        print(f"{name} marked Absent.")
    else:
        print("Invalid choice. Use p or a.")

    return register


def show_summary(register):
    """Function 2: Loop through records and show totals"""
    print(f"\n--- {SCHOOL_NAME} Attendance Summary ---")

    if not register:  # Decision
        print("No students marked yet.")
        return

    present_count = 0
    absent_count = 0

    for student, status in register.items():  # Loop: iteration
        print(f"{student}: {status}")  # Formatted output
        if status == "Present":
            present_count += 1  # Int processing
        else:
            absent_count += 1

    total = len(register)
    print("-----------------------------")
    print(f"Total: {total} | Present: {present_count} | Absent: {absent_count}")

    if total > 0:  # Decision + math processing
        attendance_rate = (present_count / total) * 100
        print(f"Attendance Rate: {attendance_rate:.1f}%")


# Main Program
print(f"=== {SCHOOL_NAME} Attendance Tracker ===")
class_register = {}  # Dictionary to store data

while True:  # Loop
    print("\n1. Mark Attendance\n2. Show Summary\n3. Exit")
    choice = input("Choose 1-3: ")

    if choice == '1':  # Decision structure
        class_register = mark_attendance(class_register)
    elif choice == '2':
        show_summary(class_register)
    elif choice == '3':
        print("Saving and exiting...")
        break
    else:
        print("Invalid choice. Pick 1, 2, or 3.")

show_summary(class_register)  # Final output