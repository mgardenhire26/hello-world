import math

def get_yes_no(prompt):
    """Ensures valid yes/no input."""
    while True:
        response = input(prompt).lower()
        if response in['yes', 'y']:
            return True
        elif response in['no', 'n']:
            return False
        else:
            print("Please enter yes or no.")

def get_hint(prompt):
    """Ensures valid hint input."""
    while True:
        response = input(prompt).lower()
        if response in ['higher', 'lower', 'correct']:
            return response
        else:
            print("Please respond with 'higher', 'lower', or 'correct'.")

def main():
    print("Think of a number and I will guess it!")
    lower = int(input("Enter the lower bound: "))
    upper = int(input("Enter the upper bound: "))

    max_guesses = math.ceil(math.log2(upper - lower + 1))
    print(f"I will guess your number in at most {max_guesses} tries.")

    guesses = 0
    cheated = False

    while lower <= upper and guesses < max_guesses:
        guess = (lower + upper) // 2
        print(f"My guess is: {guess}")
        hint = get_hint("Is your number higher, lower, or correct? ")

        guesses += 1

        if hint == 'correct':
            print(f"I guessed your number in {guesses} tries!")
            break
        elif hint == 'higher':
            if guess == upper:
                cheated = True
                break
            lower = guess + 1
        elif hint == 'lower':
            if guess == lower:
                cheated = True
                break
            upper = guess - 1

    if cheated or guesses > max_guesses:
        print("Hmm... something doesn't add up. Are you sure you gave honest hints?")
    elif guesses == max_guesses and hint != 'correct':
        print("I ran out of guesses. You win!")

if '__name__' == "__main__":
    main()
