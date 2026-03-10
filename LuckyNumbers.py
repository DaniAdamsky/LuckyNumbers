import random

def get_lucky_numbers(amount: int) -> tuple[int]:
    """generate a tuple of random numbers between 1 - 100
    the tuple contains the amount of lucky numbers"""
    return tuple(random.randint(1, 100) for _ in range(amount))
    pass

def input_until_lucky(lucky_numbers: tuple) -> int:
    """func receives tuple of lucky numbers
    user inputs a number
    check if user guess is in lucky numbers
    when user guesses correctly, the loop stops
    return amount of user attempts"""
    attempts = 0
    while True:
        user_guess: int= int(input("Enter a number: "))
        if user_guess <= 0 or user_guess >= 100:
            print("Please enter a number between 1 and 100")
            break

        attempts += 1
        if user_guess in lucky_numbers:
            break
    return attempts
print(input_until_lucky(get_lucky_numbers(20)))




