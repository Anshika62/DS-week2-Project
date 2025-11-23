# Build a Simple Student Grade Calculator that takes marks and returns grade (A, B, C, etc.) with encouraging messages for each grade
marks = int(input("Enter your marks (0–100): "))

if marks >= 90:
    print("Grade: A")
    print("Excellent work! ")
elif marks >= 75:
    print("Grade: B")
    print("Great job! You're doing really well")
elif marks >= 60:
    print("Grade: C")
    print("Good effort! Keep practicing")
elif marks >= 40:
    print("Grade: D")
    print("You passed! Keep trying and aim higher next time")
else:
    print("Grade: F")
    print("Don't worry! Learn from mistakes")
