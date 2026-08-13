# Student Performance Analytics System

students = {}
all_marks = []

# Subject names
subjects = ["Java", "Python", "C++", "Cloud", "Big Data Analytics"]

# Enter details of 10 students
for i in range(10):

    print("\nEnter details of Student", i + 1)

    name = input("Enter Name: ")
    roll = input("Enter Roll Number: ")

    marks = []

    for subject in subjects:
        mark = float(input("Enter marks for " + subject + ": "))
        marks.append(mark)

    # Convert list into tuple
    marks_tuple = tuple(marks)

    # Calculate total and percentage
    total = sum(marks)
    percentage = total / 5

    # Calculate grade
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    # Store student information
    students[roll] = {
        "name": name,
        "marks": marks_tuple,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    all_marks.append(marks)


# ------------------------------------------------
# Display Student Details
# ------------------------------------------------

print("\n========== STUDENT DETAILS ==========")

for roll, data in students.items():

    print("\nName:", data["name"])
    print("Roll Number:", roll)

    for i in range(5):
        print(subjects[i] + ":", data["marks"][i])

    print("Total Marks:", data["total"])
    print("Percentage:", round(data["percentage"], 2))
    print("Grade:", data["grade"])


# ------------------------------------------------
# Class Average
# ------------------------------------------------

percentages = []

for data in students.values():
    percentages.append(data["percentage"])

class_average = sum(percentages) / len(percentages)

print("\n========== CLASS AVERAGE ==========")
print("Class Average Percentage:", round(class_average, 2))


# ------------------------------------------------
# Highest Scorer
# ------------------------------------------------

highest = max(percentages)

print("\n========== HIGHEST SCORER ==========")

for data in students.values():

    if data["percentage"] == highest:
        print(data["name"], "-", round(data["percentage"], 2))


# ------------------------------------------------
# Lowest Scorer
# ------------------------------------------------

lowest = min(percentages)

print("\n========== LOWEST SCORER ==========")

for data in students.values():

    if data["percentage"] == lowest:
        print(data["name"], "-", round(data["percentage"], 2))


# ------------------------------------------------
# Students Above Class Average
# ------------------------------------------------

print("\n========== ABOVE CLASS AVERAGE ==========")

for data in students.values():

    if data["percentage"] > class_average:
        print(data["name"], "-", round(data["percentage"], 2))


# ------------------------------------------------
# Students Who Failed and Failed Subjects
# ------------------------------------------------

print("\n========== STUDENTS WHO FAILED ==========")

for data in students.values():

    failed_subjects = []

    for i in range(5):

        if data["marks"][i] < 40:
            failed_subjects.append(subjects[i])

    if len(failed_subjects) > 0:

        print("\nName:", data["name"])
        print("Failed in:", ", ".join(failed_subjects))


# ------------------------------------------------
# Grade Dictionary
# ------------------------------------------------

grade_dict = {
    "A": [],
    "B": [],
    "C": [],
    "D": [],
    "F": []
}

for data in students.values():

    grade_dict[data["grade"]].append(data["name"])


print("\n========== GRADE-WISE STUDENTS ==========")

for grade, names in grade_dict.items():

    print(grade, ":", names)


# ------------------------------------------------
# Alphabetical Order
# ------------------------------------------------

names = []

for data in students.values():

    names.append(data["name"])


sorted_names = sorted(names)

print("\n========== ALPHABETICAL ORDER ==========")

for name in sorted_names:

    print(name)


# ------------------------------------------------
# Second Highest Scorer
# Without Sorting
# ------------------------------------------------

highest = -1
second_highest = -1

for percentage in percentages:

    if percentage > highest:

        second_highest = highest
        highest = percentage

    elif percentage > second_highest and percentage != highest:

        second_highest = percentage


print("\n========== SECOND HIGHEST SCORER ==========")

if second_highest == -1:

    print("No second highest scorer.")

else:

    for data in students.values():

        if data["percentage"] == second_highest:

            print(
                data["name"],
                "-",
                round(data["percentage"], 2)
            )


# ------------------------------------------------
# Subject With Highest Class Average
# ------------------------------------------------

subject_averages = []

for i in range(5):

    total_marks = 0

    for marks in all_marks:

        total_marks = total_marks + marks[i]

    average = total_marks / 10

    subject_averages.append(average)


highest_subject_average = max(subject_averages)

subject_index = subject_averages.index(
    highest_subject_average
)


print("\n========== BEST SUBJECT ==========")

print(
    subjects[subject_index],
    "has the highest class average:",
    round(highest_subject_average, 2)
)


# ------------------------------------------------
# Duplicate Student Names
# ------------------------------------------------

name_count = {}

for name in names:

    if name in name_count:

        name_count[name] = name_count[name] + 1

    else:

        name_count[name] = 1


print("\n========== DUPLICATE NAMES ==========")

found = False

for name, count in name_count.items():

    if count > 1:

        print(name, "-", count, "times")

        found = True


if found == False:

    print("No duplicate names found.")