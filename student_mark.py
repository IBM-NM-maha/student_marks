class Student:
    """Represents a student with a name and marks."""

    def __init__(self, name, marks):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if not isinstance(marks, (int, float)) or isinstance(marks, bool):
            raise ValueError("Marks must be a number.")
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")
        self.name = name.strip()
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs improvement"

    def display_result(self):
        print(f"{self.name:<15} Marks: {self.marks:<6} Grade: {self.calculate_grade()}")


def main():
    students = []

    try:
        count = int(input("How many students? "))
        if count <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a positive whole number.")
        return

    for i in range(1, count + 1):
        print(f"\nStudent {i}")
        name = input("  Enter name: ")
        try:
            marks = float(input("  Enter marks (0-100): "))
            students.append(Student(name, marks))
        except ValueError as e:
            # Covers both non-numeric input and invalid marks/name
            print(f"  Invalid input: {e}. This student was skipped.")

    print("\n------ Results ------")
    if not students:
        print("No valid students to display.")
    for s in students:
        s.display_result()


if __name__ == "__main__":
    main()