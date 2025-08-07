try:
    marks = int(input("Enter your marks (0-100): "))
    if marks < 0 or marks > 100:
        print("Error: Marks must be between 0 and 100.")
    else:
        if marks >= 75:
            grade = "A"
        elif marks >= 65:
            grade = "B"
        elif marks >= 55:
            grade = "C"
        elif marks >= 35:
            grade = "S"
        else:
            grade = "F"
        print("Your grade is:", grade)
except ValueError:
    print("Error: Please enter a valid number.")
