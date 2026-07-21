print("Student Grade System")

try:
    mark = float(input("Enter your mark (0-100): "))

    if mark < 0:
        print("Invalid mark! Mark cannot be negative.")

    elif mark > 100:
        print("Invalid mark! Mark cannot be greater than 100.")

    elif mark >= 90:
        print("Mark:", mark)
        print("Grade: A")

    elif mark >= 80:
        print("Mark:", mark)
        print("Grade: B")

    elif mark >= 70:
        print("Mark:", mark)
        print("Grade: C")

    elif mark >= 60:
        print("Mark:", mark)
        print("Grade: D")

    else:
        print("Mark:", mark)
        print("Grade: E")

except ValueError:
    print("Invalid input! Please enter a valid number.")