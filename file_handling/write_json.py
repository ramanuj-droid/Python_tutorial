import json

student = {
    "name": "Bob",
    "age": 22,
    "skills": ["Java", "Go", "Python"],
    "is_student": False
}

with open("new_student.json", "w") as f:
    json.dump(student, f)

print("JSON file created successfully!")
