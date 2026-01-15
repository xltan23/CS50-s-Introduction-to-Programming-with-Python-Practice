import csv

name = input("Enter your name: ")
category = input("Enter your category: ")

# Append to names.csv 
# with open("names.csv", "a", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow([name, category])

# Append to names.csv column header: name, category
with open("names.csv", "a", newline="") as file:
    # Write in dictonary style
    writer = csv.DictWriter(file, fieldnames=["name", "category"])
    # Match name and category to respective column fields
    writer.writerow({"name": name, "category": category})

# file = open("names.txt", "a")
# file.write(f"{name}\n")
# file.close()

# with open("names.txt", "a") as file:
#     file.write(f"{name}\n")

   # names = file.readlines()
    # for name in names:
    #     # Strip whitespace characters like `\n` at the end of each line
    #     print("Hello,", name.strip())
    # for line in file:
    #     print("Hello,", line.strip())

students = []

# with open("names.csv", "r") as file:
#     for line in file:
#         name, category = line.strip().split(",")
#         # print(f"{name} is {category} category.")
#         student = {}
#         student["name"] = name
#         student["category"] = category
#         students.append(student)

# Basic csv reader (less robust to changes in column order) but allows handling of edge cases like commas inside values
# with open("names.csv") as file: 
#     reader = csv.reader(file)
#     for name, category in reader:
#         students.append({"name": name, "category": category})

# Dictionary reader allows column access by header names (more robust to changes in column order)
with open("names.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name": row["name"], "category": row["category"]})

def get_name(student):
    return student["name"]

# sorted is automatically called on each dictionaries in the list
for student in sorted(students, key=get_name):
    print(f"{student['name']} is in the {student['category']} category.")

print("-----")

# lambda function (anonymous function that is used only once)
for student in sorted(students, key=lambda student:student["category"]):
    print(f"{student['name']} is in the {student['category']} category.")