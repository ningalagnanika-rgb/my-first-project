def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


marks = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    mark = float(input(f"Enter mark {i + 1}: "))
    marks.append(mark)

average = calculate_average(marks)

print("\n----- STUDENT REPORT -----")
print("Total:", sum(marks))
print("Average:", average)
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Grade:", calculate_grade(average))
