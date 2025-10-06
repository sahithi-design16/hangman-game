import random
import time
import sys

def type_writer(message, delay=0.1):
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()
    
type_writer("Hello \U0001F600", 0.1)  
time.sleep(0.5)
type_writer("Welcome to Hangman Game! \U0001F3AE", 0.1)  
time.sleep(0.5)
type_writer("Let's start the game. \u2728", 0.1)  
time.sleep(0.5)
type_writer("You can guess wrongly up to 6 times \u26A0", 0.1)  
time.sleep(1)


words = ["python", "strawberry", "code", "apple", "kiwi"]


word = random.choice(words)
guessed = ["_"] * len(word)
wrong_attempts = 0
max_attempts = 6
wrong_letters = []  

print("\nWord to guess:")
print(" ".join(guessed))


while wrong_attempts < max_attempts and "_" in guessed:
    guess = input("\nGuess a letter: ").lower()

    
    if len(guess) != 1 or not guess.isalpha():
        print("\u274C Please enter only one letter.")  
        continue

    if guess in guessed or guess in wrong_letters:
        print("\u26A0 You already guessed that letter!")  
        continue

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print("\u2705 Good guess:", " ".join(guessed))  
    else:
        wrong_attempts += 1
        wrong_letters.append(guess)
        print(f"\u274C Wrong guess! Attempts left: {max_attempts - wrong_attempts}")  
        print("Wrong letters so far:", ", ".join(wrong_letters))


if "_" not in guessed:
    type_writer(f"\U0001F389 You won! The word was: {word}", 0.08)  
else:
    type_writer(f"\U0001F480 Game over! The word was: {word}", 0.08)  

