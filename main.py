
print("Welcome to Student Marks Calculator!")

name = input("Enter student name: ")

print("Hello", name)
print("Enter your marks out of 100")

subjects = ["English", "Hindi", "Maths", "Computer", "Science"]
marks = []

for subject in subjects:
    score = int(input(subject + " marks: "))

    if score < 0 or score > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        break

    marks.append(score)

if len(marks) == 5:
    total = sum(marks)
    percentage = total / 5

    print("\n----- RESULT -----")
    print("Student Name:", name)
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")

    if all(score >= 33 for score in marks):
        print("Result: PASS")

        if percentage >= 80:
            print("Grade: A")
        elif percentage >= 60:
            print("Grade: B")
        elif percentage >= 45:
            print("Grade: C")
        else:
            print("Grade: D")
    else:
        print("Result: FAIL")
        print("Grade: F")

else:
    print("Result not calculated due to invalid marks.")

