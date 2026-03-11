import csv

data = [
    ["name", "age", "grade"],
    ["David", 22, "B"],
    ["Ella", 23, "A"],
]

with open("new_students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

print("CSV file 'new_students.csv' created successfully!")

