Day 2: operators, conditions and loops
1. Operators 
print(7 / 2)    # 3.5  division
print(7 // 2)   # 3    floor division
print(7 % 2)    # 1    remainder
print(2 ** 3)   # 8    power

age = 22
print(age >= 18 and age < 60)   # True

2. Conditions
marks = 72

if marks >= 75:
    print("Distinction")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")

3. Loops
for i in range(1, 6):     # 1 to 5
    if i == 2:
        continue          # skip this round
    if i == 4:
        break             # leave the loop
    print(i)              # prints 1, 3

count = 3
while count > 0:
    print(count)
    count -= 1

4. Build
write a number guessing game:

Set a secret number with random.randint(1, 100).
Let the user guess up to 7 times.
Print "too high", "too low" or "correct".
Handle input that isn't a number.

code: 
import random

secret_number = random.randint(1, 100)

attempts = 0
while attempts < 7:
    try:
        guess = int(input("Guess a number from 1 to 100: "))
    except ValueError:
        print("Please enter a number.")
        continue
        
    if not 1 <= guess <= 100:
        print("Stay between 1 and 100.")
        continue
        
    attempts += 1
    
    if guess > secret_number:
        print("too high")
    elif guess < secret_number:
        print("too low")
    else:
        print("correct")
        break
else:
    print(f"Out of guesses! The number was {secret_number}.")