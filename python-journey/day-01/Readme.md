Python Journey - Week 01, Day 01

Welcome to Day 1 of the Python Journey! Today's focus is on understanding variables, data types, type conversion, and building a simple expense calculator.

2. Variables and Types (60 min)

A variable is a name that points to a value in memory. Python automatically determines the data type based on the value you assign.

Basic Data Types

name = "Ravi"        # str (string / text)
age = 22             # int (integer / whole number)
height = 5.8         # float (floating-point / decimal number)
is_student = True    # bool (boolean / True or False)

print(type(age))     # Output: <class 'int'>
print(f"{name} is {age} years old")


User Input & Type Conversion

The input() function always returns a string (str). If you want to perform mathematical operations, you must convert it to a numeric type (like int or float) first.

price = input("Price: ")          # input() always gives a str
total = float(price) * 2          # convert before doing maths
print(f"Total: {total:.2f}")      # formats output to 2 decimal places


3. Build: Expense Tracker (30 min)

Goal

Create a folder structure python-journey/week01 and a script named day01.py that asks the user for three expenses, then calculates and prints both the total and the average.

Project Structure

python-journey/
└── day-01/
    └── day01.py


Code (day01.py)

expense_1 = float(input("Enter expense 1 :"))
expense_2 = float(input("Enter expense 2 :"))
expense_3 = float(input("Enter expense 3 :"))

total = expense_1 + expense_2 + expense_3
average = (expense_1 + expense_2 + expense_3) / 3   
print(f"Enter expense 1+ Enter expense 2+ Enter expense 3 = {total}")
print(f"Enter  (expense_1 + expense_2 + expense_3) / 3  ={average}")


How to Run

Open your terminal or command prompt.

Navigate to the project folder:

cd python-journey/week01


Run the script:

python day01.py


(Note: Use python3 instead of python if required by your system.)

Example Output

Enter expense 1: 150.50
Enter expense 2: 200
Enter expense 3: 49.50
Total: 400.00
Average: 133.33


q&a:
1. Why does "5" + "5" give "55"?
A: float(int("5" + "5")) this gives "55" if you need "55" or 55.0 then (print(float(int("5" + "5"))) or (print (int("5" + "5")))
2. What type does input() return?
input() always returns a str (string), even if the user types digits like 42 or 3.14.
for example: 
age = int(input("Age: "))
price = float(input("Price: "))