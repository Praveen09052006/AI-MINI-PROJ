# AI Based Number Guessing Game
print("=== AI Based Number Guessing Game ===")
print("Think of a number between 1 and 100, and I (the AI) will try to guess it!")
print("Respond with:")
print("'h' if your number is higher, 'l' if lower, and 'c' if correct.\n")

low = 1
high = 100
attempts = 0

while True:
    guess = (low + high) // 2
    attempts += 1
    print(f"My guess is: {guess}")

    feedback = input("Is my guess (h)igh, (l)ow, or (c)orrect? : ").lower()

    if feedback == 'c':
        print(f"\nYay! I guessed your number {guess} correctly in {attempts} attempts! 🤖")
        break
    elif feedback == 'h':
        low = guess + 1
    elif feedback == 'l':
        high = guess - 1
    else:
        print("Please enter only 'h', 'l', or 'c'.")

    if low > high:
        print("\nHmm... something’s wrong. Are you sure you answered correctly?")
        break
