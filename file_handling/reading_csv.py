
"""
#READING SIMPLE CSV

with open("students.csv", "r") as f:
 for line in f:
  print(line.strip()) """

import csv

with open("new_students.csv","r") as f:
 reader = csv.reader(f)
 for row in reader:
  print(row)
