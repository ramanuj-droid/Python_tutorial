import json

# Read existing file
with open("students.json", "r") as f:
    data = json.load(f)

# Modify content
data["age"] = 21
data["skills"].append("JavaScript")

with open("student.json", "w") as f:
    json.dump(data, f, indent=4)

print("File updated successfully!")
