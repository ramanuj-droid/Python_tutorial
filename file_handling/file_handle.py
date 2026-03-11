file = open("file.txt","w")
file.write("Hello world")
file.close()
print("data written complete")

""""
| Mode | Description                        |
| ---- | ---------------------------------- |
| `r`  | Read (error if file doesn’t exist) |
| `w`  | Write (creates or overwrites)      |
| `a`  | Append (creates if doesn’t exist)  |
| `r+` | Read and write                     |
| `w+` | Write and read (overwrites)        |
| `a+` | Append and read                    |


"""
