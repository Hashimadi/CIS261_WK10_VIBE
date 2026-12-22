# Muhammad Hashim
# CIS261
# WK10 VIBE Coding

import sys
import os


STUDENT_FILE = "student_grades.txt"


def get_letter_grade(average):
    """Return the letter grade for an average."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def load_students():
    """Load student records from the text file."""
    students = []
    try:
        with open(STUDENT_FILE, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue

                parts = line.split("|")
                if len(parts) == 7:
                    student = {
                        "name": parts[0],
                        "id": parts[1],
                        "test1": float(parts[2]),
                        "test2": float(parts[3]),
                        "test3": float(parts[4]),
                        "average": float(parts[5]),
                        "grade": parts[6]
                    }
                    students.append(student)
    except FileNotFoundError:
        pass
    except (OSError, ValueError) as error:
        print("Error loading student records:", error)

    return students


def save_students(students):
    """Save all student records to the text file."""
    try:
        with open(STUDENT_FILE, "w") as file:
            for student in students:
                line = "{}|{}|{:.2f}|{:.2f}|{:.2f}|{:.2f}|{}".format(
                    student["name"],
                    student["id"],
                    student["test1"],
                    student["test2"],
                    student["test3"],
                    student["average"],
                    student["grade"]
                )
                file.write(line + "\n")
        print("Records saved to", STUDENT_FILE)
        return True
    except OSError as error:
        print("Error saving student records:", error)
        return False


def get_score(prompt):
    """Prompt until the user enters a valid score from 0 to 100."""
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


def add_student(students):
    """Add one student to the list."""
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    test1 = get_score("Enter test 1 score: ")
    test2 = get_score("Enter test 2 score: ")
    test3 = get_score("Enter test 3 score: ")

    average = (test1 + test2 + test3) / 3
    grade = get_letter_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade
    }
    students.append(student)
    print("Student added successfully.")


def print_student_table(student_list):
    """Print a formatted table of students."""
    if len(student_list) == 0:
        print("No student records to display.")
        return

    print("{:<20} {:<15} {:>8} {:>8} {:>8} {:>8} {:>5}".format(
        "Name", "Student ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"
    ))
    print("-" * 78)

    for student in student_list:
        print("{:<20} {:<15} {:>8.2f} {:>8.2f} {:>8.2f} {:>8.2f} {:>5}".format(
            student["name"][:20],
            student["id"][:15],
            student["test1"],
            student["test2"],
            student["test3"],
            student["average"],
            student["grade"]
        ))


def display_students(students):
    """Display all students."""
    print_student_table(students)


def search_students(students):
    """Search for students by name, without regard to case."""
    search_name = input("Enter name to search: ").strip().lower()
    matches = []

    for student in students:
        if search_name in student["name"].lower():
            matches.append(student)

    if len(matches) == 0:
        print("No matching student found.")
    else:
        print_student_table(matches)


def view_class_statistics(students):
    """Display highest, lowest, and class average scores."""
    if len(students) == 0:
        print("No student records available for statistics.")
        return

    averages = []
    for student in students:
        averages.append(student["average"])

    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print("Highest Average: {:.2f}".format(highest))
    print("Lowest Average: {:.2f}".format(lowest))
    print("Class Average: {:.2f}".format(class_average))


def show_menu():
    """Display the program menu."""
    print("\nStudent Grade Calculator")
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit")


def read_menu_choice():
    """Read a menu choice, including an immediate Escape key press."""
    show_menu()

    if sys.stdin.isatty():
        try:
            if os.name == "nt":
                import msvcrt
                chars = []
                while True:
                    key = msvcrt.getwch()
                    if key == "\x1b":
                        return "ESC"
                    if key in ("\r", "\n"):
                        print()
                        return "".join(chars)
                    if key == "\b":
                        if chars:
                            chars.pop()
                            print("\b \b", end="", flush=True)
                    elif key.isprintable():
                        chars.append(key)
                        print(key, end="", flush=True)
            else:
                import termios
                import tty

                old_settings = termios.tcgetattr(sys.stdin)
                tty.setcbreak(sys.stdin.fileno())
                chars = []
                try:
                    while True:
                        key = sys.stdin.read(1)
                        if key == "\x1b":
                            return "ESC"
                        if key in ("\r", "\n"):
                            print()
                            return "".join(chars)
                        if key == "\x7f" or key == "\b":
                            if chars:
                                chars.pop()
                                print("\b \b", end="", flush=True)
                        elif key.isprintable():
                            chars.append(key)
                            print(key, end="", flush=True)
                finally:
                    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        except (OSError, ImportError, termios.error):
            pass

    return input("Enter choice (or type ESC): ").strip()


def main():
    """Run the Student Grade Calculator menu."""
    students = load_students()

    while True:
        choice = read_menu_choice()

        if choice.upper() == "ESC":
            print("\nSaving and exiting...")
            save_students(students)
            break
        elif choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            view_class_statistics(students)
        elif choice == "5":
            print("Saving and exiting...")
            save_students(students)
            break
        else:
            print("Invalid choice. Please enter 1 through 5 or ESC.")


if __name__ == "__main__":
    main()
