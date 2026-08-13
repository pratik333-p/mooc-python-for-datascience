# Advanced Student Performance Analytics System

import numpy as np

# ------------------------------------------------
# 1. Batch and Student Information
# ------------------------------------------------

# Accept batch information
batch = input("Enter Batch Name: ")

# Remove extra spaces
batch = batch.strip()

# Extract department name
department = batch.split("-", 2)[-1]

# Store subjects in Tuple
subjects = (
    "Java",
    "Python",
    "C++",
    "Cloud",
    "Big Data Analytics"
)

# Store 10 student names in List
students = []

print("\nEnter names of 10 students:")

for i in range(10):
    name = input("Enter Student " + str(i + 1) + " Name: ")
    students.append(name)


# Generate Roll Numbers using Range
roll_numbers = range(101, 111)

print("\n========== STUDENT ROLL NUMBERS ==========")

for roll, name in zip(roll_numbers, students):
    print(roll, "-", name)


# ------------------------------------------------
# 2. Accept Marks and Create NumPy Array
# ------------------------------------------------

marks = []

print("\n========== ENTER STUDENT MARKS ==========")

for name in students:

    print("\nEnter marks for", name)

    student_marks = []

    for subject in subjects:

        mark = float(input("Enter marks for " + subject + ": "))
        student_marks.append(mark)

    marks.append(student_marks)


# Convert List into 2-D NumPy Array
marks_array = np.array(marks)

print("\nMarks Array:")
print(marks_array)


# ------------------------------------------------
# Total Marks and Percentage
# ------------------------------------------------

total_marks = np.sum(marks_array, axis=1)

percentage = total_marks / 5


print("\n========== STUDENT PERFORMANCE ==========")

for i in range(10):

    print("\nName:", students[i])
    print("Roll Number:", 101 + i)
    print("Total Marks:", total_marks[i])
    print("Percentage:", round(percentage[i], 2))


# ------------------------------------------------
# Average Marks for Each Subject
# ------------------------------------------------

subject_average = np.mean(marks_array, axis=0)

print("\n========== SUBJECT AVERAGES ==========")

for i in range(5):

    print(
        subjects[i],
        ":",
        round(subject_average[i], 2)
    )


# ------------------------------------------------
# Highest and Lowest Marks in Class
# ------------------------------------------------

highest_marks = np.max(marks_array)
lowest_marks = np.min(marks_array)

print("\nHighest Marks in Class:", highest_marks)
print("Lowest Marks in Class:", lowest_marks)


# ------------------------------------------------
# Highest and Lowest Scoring Student
# ------------------------------------------------

highest_index = np.argmax(total_marks)
lowest_index = np.argmin(total_marks)

print("\n========== TOP STUDENT ==========")

print(
    students[highest_index],
    "-",
    total_marks[highest_index],
    "marks"
)


print("\n========== LOWEST STUDENT ==========")

print(
    students[lowest_index],
    "-",
    total_marks[lowest_index],
    "marks"
)
print("\n============**************=================")

# ------------------------------------------------
# Overall Class Average Percentage
# ------------------------------------------------

class_average = np.mean(percentage)

print(
    "\nOverall Class Average Percentage:",
    round(class_average, 2)
)
print("\n============*****************================")

# ------------------------------------------------
# Highest and Lowest Average Subject
# ------------------------------------------------

highest_subject_index = np.argmax(subject_average)
lowest_subject_index = np.argmin(subject_average)

print(
    "\nSubject with Highest Average:",
    subjects[highest_subject_index],
    "-",
    round(subject_average[highest_subject_index], 2)
)

print(
    "Subject with Lowest Average:",
    subjects[lowest_subject_index],
    "-",
    round(subject_average[lowest_subject_index], 2)
)


# ------------------------------------------------
# NumPy Slicing
# First 3 Students and Last 2 Subjects
# ------------------------------------------------

print("\n========== FIRST 3 STUDENTS - LAST 2 SUBJECTS ==========")

print(marks_array[:3, -2:])


# ------------------------------------------------
# Subject Search
# ------------------------------------------------

search_subject = input(
    "\nEnter a subject to search: "
)

if search_subject in subjects:

    index = subjects.index(search_subject)

    print(
        search_subject,
        "is present at index",
        index
    )

else:

    print(
        search_subject,
        "is not present in the subject tuple."
    )


# ------------------------------------------------
# Distinction Students
# Percentage >= 85
# ------------------------------------------------

distinction_students = []

for i in range(10):

    if percentage[i] >= 85:

        distinction_students.append(students[i])


print("\n========== DISTINCTION STUDENTS ==========")

print(distinction_students)


# ------------------------------------------------
# Failed Students
# Marks < 40
# ------------------------------------------------

failed_students = []

for i in range(10):

    if np.any(marks_array[i] < 40):

        failed_students.append(students[i])


print("\n========== FAILED STUDENTS ==========")

print(failed_students)


# ------------------------------------------------
# Students Above Class Average
# ------------------------------------------------

above_average = []

for i in range(10):

    if percentage[i] > class_average:

        above_average.append(students[i])


print("\n========== ABOVE CLASS AVERAGE ==========")

print(above_average)


# ------------------------------------------------
# Reverse Student Names
# ------------------------------------------------

reverse_names = students[::-1]

print("\n========== REVERSED STUDENT NAMES ==========")

print(reverse_names)


# ------------------------------------------------
# Alphabetical Order
# ------------------------------------------------

alphabetical_names = sorted(students)

print("\n========== ALPHABETICAL ORDER ==========")

print(alphabetical_names)


# ------------------------------------------------
# 4. Summary Report
# ------------------------------------------------

print("\n")
print("==============================================")
print("       ACADEMIC PERFORMANCE REPORT")
print("==============================================")

print("Batch Name              :", batch)
print("Department Name         :", department)
print("Total Students          :", len(students))
print(
    "Class Average Percentage:",
    round(class_average, 2)
)

print(
    "Highest Scoring Student :",
    students[highest_index]
)

print(
    "Lowest Scoring Student  :",
    students[lowest_index]
)

print(
    "Highest Average Subject :",
    subjects[highest_subject_index]
)

print(
    "Lowest Average Subject  :",
    subjects[lowest_subject_index]
)

print(
    "Number of Distinctions :",
    len(distinction_students)
)

print(
    "Number of Failed Students:",
    len(failed_students)
)

print("==============================================")