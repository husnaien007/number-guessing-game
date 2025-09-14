# guessing_game.py
import random
import os

HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        try:
            with open(HIGHSCORE_FILE, "r") as f:
                return int(f.read().strip())
        except:
            return None
    return None

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

def play():
    low, high = 1, 100
    print(f"Guess the number between {low} and {high}.")
    best = load_highscore()
    if best:
        print(f"Current best (fewest attempts): {best}")
    while True:
        secret = random.randint(low, high)
        attempts = 0
        while True:
            attempts += 1
            try:
                guess = int(input("Enter your guess: ").strip())
            except ValueError:
                print("Enter a valid integer.")
                attempts -= 1
                continue
            if guess < secret:
                print("Too low!")
            elif guess > secret:
                print("Too high!")
            else:
                print(f"Correct! You guessed it in {attempts} attempt(s).")
                if best is None or attempts < best:
                    print("New high score! Saving it.")
                    save_highscore(attempts)
                    best = attempts
                break
        if input("Play again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    play()
