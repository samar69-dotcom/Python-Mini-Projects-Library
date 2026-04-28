
"""Number Guessing Game - Mini project script."""

import random

def main():
    print("Running number_guessing_game")
    data = [random.randint(1, 50) for _ in range(5)]
    print("Sample output:", data)

if __name__ == "__main__":
    main()
