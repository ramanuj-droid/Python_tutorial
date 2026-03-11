import csv

with open("new_students.csv", "a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Frank", 21, "B"])

print("New record appended!")
