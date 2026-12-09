
# Student Grade Manager

# Store all student records
students = []


# 1. Calculate grade based on marks
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# 2. Add a new student
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Invalid input! Student name cannot be empty.")
        return

    try:
        mark = int(input("Enter student mark: "))

        if mark < 0 or mark > 100:
            print("Invalid mark! Enter a mark between 0 and 100.")
            return

        grade = get_grade(mark)

        student = {
            "name": name,
            "mark": mark,
            "grade": grade
        }

        students.append(student)

        print(f"{name} added successfully!")

    except ValueError:
        print("Invalid input! Please enter a valid number.")


# 3. Display all student records
def display_students():
    if not students:
        print("No student records found.")
        return

    print("\n----- STUDENT RECORDS -----")
    print(f"{'Name':<15} {'Mark':<10} {'Grade':<10}")
    print("-" * 35)

    for student in students:
        print(
            f"{student['name']:<15} "
            f"{student['mark']:<10} "
            f"{student['grade']:<10}"
        )


# 4. Calculate class statistics
def class_statistics():
    if not students:
        print("No student records available.")
        return

    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("\n----- CLASS STATISTICS -----")
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")


# 5. Main menu
def main():
    while True:
        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            if students:
                display_students()
                class_statistics()
            else:
                print("No student records found.")

        elif choice == "3":
            print("Thank you for using Student Grade Manager!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


# Run the program
if __name__ == "__main__":
    main()
