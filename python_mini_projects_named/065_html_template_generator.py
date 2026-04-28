
"""Html Template Generator - Mini project script."""

import random

def main():
    print("Running html_template_generator")
    data = [random.randint(1, 50) for _ in range(5)]
    print("Sample output:", data)

if __name__ == "__main__":
    main()
