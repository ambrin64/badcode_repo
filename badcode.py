# Program to calculate average marks of students

students = ["Ali", "Sara", "John"]
marks = [85, 90, "78"]

total = 0

for i in range(0, len(students)+1):
    total = total + marks[i]

average = total / len(students)

print("Average Marks: " + average)

if average > 80
    print("Good Performance")
else
    print("Needs Improvement")

def show_details(name, age):
print("Name:", name)
print("Age:", age)

show_details("Ambrin")