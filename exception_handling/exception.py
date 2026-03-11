#try-except

"""try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    print("Result:", a / b)
except ZeroDivisionError:
    print("You cannot divide by zero.")
except ValueError:
    print("Please enter valid numbers.")
except :
    print("Unknown Error")"""

#try-except-else-finally

"""
try :
 x = int(input("Enter the number"))
 print("Square", x*x)
except ValueError:
 print("Invalid input")
else :
 print("Successfully executed")
finally :
 print("Always printing block")

"""

#RAISE EXCEPTION

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("You cannot divide by zero!")
    return a / b

try:
    print(divide(10, 0))
except ZeroDivisionError as e:
    print("Error:", e)

