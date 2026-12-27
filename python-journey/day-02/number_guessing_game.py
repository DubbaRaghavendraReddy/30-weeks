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