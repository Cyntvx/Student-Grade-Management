import csv
import os
import statistics

# FEATURE 1 — ADD STUDENTS AND GRADES
# Collects student names, subjects and scores and saves to CSV
# ============================================================
while True:
    student = input("Student Name: ")
    if student.replace(" ", "").isalpha():  # validate name is letters only
        student = student
        while True:  # inner loop — keep adding subjects for this student
            subject = input("Please enter a subject: ")
            if subject.lower():  # check subject is not empty
                subject = subject
                score = float(int(input("Please input a score: ")))
                if score > 0:
                    # check if file exists before opening — to know if header is needed
                    file_exists = os.path.exists("grades.csv")
                    with open("grades.csv", "a", newline="") as f:
                        header = ["Names", "Subject", "Score"]
                        file = csv.DictWriter(f, fieldnames=header)
                        if not file_exists:
                            file.writeheader()  # write header only on first entry ever
                        file.writerow(
                            {"Names": student, "Subject": subject, "Score": score}
                        )
                        print("Entry Saved")

                    another = input("Add another subject? y/n ")
                    if another == "n":
                        break  # break inner loop — done adding subjects for this student
                else:
                    print("Input an integer ")
    next_student = input("Add another student? y/n ")
    if next_student == "n":
        break  # break outer loop — done adding students entirely
    else:
        print("Alphabets please")

# READ ALL ROWS FROM CSV INTO A LIST
# sg = list of all rows as dictionaries
# every feature below reads from sg instead of reopening the file
# ============================================================
sg = []
try:
    with open("grades.csv") as f:
        for names_score in csv.DictReader(f):
            sg.append(names_score)  # each row becomes a dict in the list
except FileExistsError:
    print("File does not exist")


# BUILD STUDENT GRADE DICTIONARY
# sg1 = {"student_name": [score1, score2, ...]}
# groups each student's scores into a list 
# ============================================================
sg1 = {}
for grade in sg:
    if grade["Names"] in sg1:
        # student already exists — add new score to their existing list
        sg1[grade["Names"]].append(float(grade["Score"]))
    else:
        # student seen for first time — create new list with first score
        sg1[grade["Names"]] = [float(grade["Score"])]

# calculate each student's average — used as reference
for names, score in sg1.items():
    avg = sum(score) / len(score)


# FEATURE 2 — VIEW ALL STUDENTS SORTED BY AVERAGE GRADE
# sorts students from highest to lowest average and prints each
# lambda calculates average on the fly for sorting
# ============================================================
sorted_students = sorted(
    sg1.items(),
    key=lambda x: sum(x[1]) / len(x[1]),  # sort by average score
    reverse=True  # highest first
)
for name, score in sorted_students:
    print(f"{name} : {score}")  # prints name and their list of scores

# ============================================================
# FEATURE 3 — CLASS REPORT (highest, lowest, class average)
# sorted_students[0] = highest (first in descending list)
# sorted_students[-1] = lowest (last in descending list)
# all_scores flattens every score into one list for class mean
# ============================================================
sorted_students = sorted(
    sg1.items(),
    key=lambda x: sum(x[1]) / len(x[1]),
    reverse=True
)

# highest scoring student — index 0 (first in sorted list)
first = statistics.mean(sorted_students[0][1])
print(f"{sorted_students[0][0]} had the highest class average with an average score of: {first}")

# lowest scoring student — index -1 (last in sorted list)
second = statistics.mean(sorted_students[-1][1])
print(f"{sorted_students[-1][0]} had the lowest class average with an average score of: {second}")

# class average — collect every score from every student into one flat list
all_scores = []
for name, scores in sorted_students:
    for score in scores:
        all_scores.append(score)  # inner loop flattens list of lists into one list
aveg = statistics.mean(all_scores)
print(f"The Average score across board is {aveg}")

# ============================================================
# FEATURE 4 — SEARCH FOR A STUDENT
# loops through sg and prints all rows matching the search name
# no break — student may have multiple subjects to display
# flag pattern detects if student was never found
# ============================================================
search = input("Search student's name? ")
found = False
for student_name in sg:
    if student_name["Names"].lower() == search.lower():  # case insensitive match
        print(
            f"{search} found, subject: {student_name['Subject']} score: {student_name['Score']}"
        )
        found = True  # flip flag — at least one match found, keep looping for more
if not found:
    print(f"{search} not found")  # only prints if flag was never flipped to True

# ============================================================
# FEATURE 5 — DELETE A STUDENT
# builds a new list excluding the student to delete
# overwrites the CSV with only the remaining rows
# ============================================================
delete = input("Input what name you want to delete? ")
remaining = []

# keep every row where name does NOT match the student to delete
for row in sg:
    if row["Names"].lower() != delete.lower():
        remaining.append(row)

# overwrite file completely with remaining rows — deleted student is gone
with open("grades.csv", "w") as f:
    header = ["Names", "Subject", "Score"]
    file = csv.DictWriter(f, fieldnames=header)
    file.writeheader()      # fresh header
    file.writerows(remaining)  # write all kept rows at once