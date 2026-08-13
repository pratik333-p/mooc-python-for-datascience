# Student Marks Analysis

students = {}
marks = []

# Enter name and marks of 10 students
for i in range(10):
    name = input(f"Enter name of student {i + 1}: ")
    mark = float(input(f"Enter marks of {name}: "))

    students[name] = mark
    marks.append(mark)

# Convert marks list into tuple
marks_tuple = tuple(marks)

# Find highest, lowest and average
highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

# Display results
print("\n--- Student Marks Analysis ---")

print("Student Dictionary:", students)
print("Marks Tuple:", marks_tuple)

print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", round(average, 2))

# Students scoring above average
print("\nStudents scoring above average:")

for name, mark in students.items():
    if mark > average:
        print(name, ":", mark)

# Remove duplicate marks
unique_marks = set(marks)

print("\nMarks without duplicates:", unique_marks)