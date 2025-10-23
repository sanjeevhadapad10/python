# Student Grade Evaluation Program

marks = float(input("Enter your marks: "))

if marks >= 90:
    grade = 'A'
elif marks >= 80:
    grade = 'B'
elif marks >= 70:
    grade = 'C'
elif marks >= 60:
    grade = 'D'
else:
    grade = 'Fail'

print(f"Grade: {grade}")
average = sum(marks/5)
