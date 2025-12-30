def calculate_grade(average):
    if average >= 90:
        return "A", "Excellent! Keep up the great work!"
    elif average >= 80:
        return "B", "Very Good! You're doing well."
    elif average >= 70:
        return "C", "Good. Room for improvement."
    elif average >= 60:
        return "D", "Needs Improvement. Study more."
    else:
        return "F", "Failed. Please seek help."

def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"{subject}: "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Enter numbers only.")

def main():
    print("=" * 50)
    print("      STUDENT GRADE CALCULATOR")
    print("=" * 50)

    while True:
        try:
            num_students = int(input("Enter number of students: "))
            if num_students > 0:
                break
            else:
                print("Enter a positive number.")
        except ValueError:
            print("Invalid input! Enter a whole number.")

    student_names = []
    results = []

    for i in range(num_students):
        print(f"\n--- Student {i + 1} ---")

        name = input("Student name: ").strip()
        while name == "":
            print("Name cannot be empty.")
            name = input("Student name: ").strip()

        math = get_valid_marks("Math")
        science = get_valid_marks("Science")
        english = get_valid_marks("English")

        average = (math + science + english) / 3
        grade, comment = calculate_grade(average)

        student_names.append(name)
        results.append((average, grade, comment))

    print("\n" + "=" * 50)
    print("            RESULTS SUMMARY")
    print("=" * 50)
    print(f"{'Name':<20} | {'Avg':>5} | {'Grade':^5} | Comment")
    print("-" * 65)

    for i in range(num_students):
        name = student_names[i]
        avg, grade, comment = results[i]
        print(f"{name:<20} | {avg:>5.1f} | {grade:^5} | {comment}")

    averages = [r[0] for r in results]
    print("\n" + "=" * 50)
    print("          CLASS STATISTICS")
    print("=" * 50)
    print(f"Total Students : {num_students}")
    print(f"Class Average  : {sum(averages)/len(averages):.1f}")
    print(f"Highest Avg    : {max(averages):.1f}")
    print(f"Lowest Avg     : {min(averages):.1f}")

    print("\nThank you for using the Grade Calculator!")

if __name__ == "__main__":
    main()
