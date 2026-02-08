# Custom Exception
class InvalidMarksError(Exception):
    pass


class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = []

    def add_marks(self, mark):
        if mark < 0 or mark > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")
        self.marks.append(mark)

    def calculate_average(self):
        if len(self.marks) == 0:
            raise ZeroDivisionError("No marks entered")
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        avg = self.calculate_average()
        if avg >= 85:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "F"


def save_result(student):
    try:
        with open("results.txt", "a") as file:
            file.write(
                f"{student.roll_no},{student.name},{student.calculate_average():.2f},{student.calculate_grade()}\n"
            )
    except IOError:
        print("Error saving results to file")


def main():
    print("=== Student Result Management System ===")

    try:
        name = input("Enter student name: ")
        roll_no = int(input("Enter roll number: "))
        student = Student(name, roll_no)

        subjects = int(input("Enter number of subjects: "))

        for i in range(subjects):
            while True:
                try:
                    mark = float(input(f"Enter marks for subject {i + 1}: "))
                    student.add_marks(mark)
                    break
                except InvalidMarksError as ime:
                    print("Marks Error:", ime)
                except ValueError:
                    print("Please enter a valid number")

        print("\nAverage Marks:", student.calculate_average())
        print("Grade:", student.calculate_grade())

        save_result(student)

    except ValueError:
        print("Invalid input! Roll number and subjects must be numbers.")
    except Exception as e:
        print("Unexpected Error:", e)


if __name__ == "__main__":
    main()
