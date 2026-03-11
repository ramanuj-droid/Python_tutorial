with open("file.txt","w") as f:
 f.write("Hello guys this is my first python writing file")
 print("Data written succesfully")

with open("file.txt","a") as f:
 f.write("\nappending my first line")
 print("Fisrt appending done")

lines =["\n Using writelines  for the first time", "\n This is the first line", "\nThis is the second line" ]

with open("file.txt","a") as f:
 f.writelines(lines)
 print("Lines print successfully")

import os

filename = "notes.txt"

if os.path.exists(filename):
    print(f" File '{filename}' already exists. Choose another name.") 
else:
    with open(filename, "w") as f:
        f.write("Safe write operation.\n")
