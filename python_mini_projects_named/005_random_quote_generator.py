
"""Random Quote Generator - Mini project script."""

import random

def main():
    print("Running random_quote_generator")
    data = [random.randint(1, 50) for _ in range(5)]
    print("Sample output:", data)

if __name__ == "__main__":
    main()
