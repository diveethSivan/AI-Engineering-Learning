def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "E"
    



students = [] #List to store student records as dictionaries with keys: name, mark, and grade.

def add_student(): # Function to add a student record to the students list.

    name = input("Enter student name: ")
    name = (name.strip())  ## To remove the space in the beginning and end of the name input. This will help to avoid any issues with leading or trailing whitespace when validating the name.
    ## TO validate the name input, we can check if it is empty or contains only whitespace.
    # If it does, we can prompt the user to enter a valid name.
    if not name:
        print("Invalid name. Please enter a valid name.")
        return

    mark = input("Enter student mark: ")
    ## To validate the mark input, try to convert it to an integer. If it fails, prompt the user to enter a valid number.
    try:
        mark = int(mark)
    except ValueError:
        print("Invalid mark. Please enter a valid number.")
        return
    ## to check if the mark is within the valid range of 0 to 100, we can use an if statement.
    # If the mark is less than 0 or greater than 100, we can prompt the user to enter a valid mark.
    if mark < 0 or mark > 100:
        print("Invalid mark. Please enter a mark between 0 and 100.")
        return

    student = {"name": name, "mark": mark, "grade": get_grade(mark)} #Dictionary to store the student record with keys: name, mark, and grade. The grade is calculated using the get_grade function.
    students.append(student)





def show_results(): # Function to display the student records in a tabular format along with the average, highest, and lowest marks.
    if not students: #to check if the students list is empty, we can use an if statement. If it is empty, we can print a message indicating that there are no students to display.
        print("No students to display.")
        return
    print(f"{'Name':<15}{'Mark':>8}{'Grade':>10}")
    print("-" * 33)
    
    for student in students:
        print(f"{student['name']:<15}{student['mark']:>8}{student['grade']:>10}")

    marks = []
    for student in students:
        marks.append(student["mark"])

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    
    print(f"\nAverage mark: {average:.2f}")
    print(f"Highest mark: {highest}")
    print(f"Lowest mark: {lowest}")
    
    
def main():
    while True:
        print("\nGrade Manager")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")


main()
