import json


# Load student json
with open("student.json", "r") as file:
    student_list = json.load(file)


def print_students():
    for student in student_list:
        print(
            f"{student['L_Name']}, {student['F_Name']} : ID = {student['Student_ID']} , Email = {student['Email']}"
        )

# Output notification to the user that this is the original Student list.
print("This is the original Student list:")
print_students()
print()


# Add a new student to the list
student_list.append({
    "L_Name": "Truong",
    "F_Name": "Leon",
    "Student_ID": 1123,
    "Email": "lt@email.com"
})

#Output notification to the user that this is the updated Student list.
print("This is the updated Student list:")
print_students()
print()

#Use the JSON dump() function to append the new data to the .json file.
with open("student.json", "w") as file:
    json.dump(student_list, file)

print("The student.json file has been updated.")
