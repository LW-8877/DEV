import random
import json
import os
from colorama import init, Fore, Style

init(autoreset=True)

# ==============================
# ASCII STAGES
# ==============================

STAGES = [
"""
   -----
   |   |
       |
       |
       |
       |
---------
""",
"""
   -----
   |   |
   O   |
       |
       |
       |
---------
""",
"""
   -----
   |   |
   O   |
   |   |
       |
       |
---------
""",
"""
   -----
   |   |
   O   |
  /|   |
       |
       |
---------
""",
"""
   -----
   |   |
   O   |
  /|\\  |
       |
       |
---------
""",
"""
   -----
   |   |
   O   |
  /|\\  |
  /    |
       |
---------
""",
"""
   -----
   |   |
   O   |
  /|\\  |
  / \\  |
       |
---------
"""
]

# ==============================
# WORD DATABASE
# ==============================

WORDS = {
    "animals": ["tiger", "elephant", "giraffe", "kangaroo", "dolphin"],
    "programming": ["python", "variable", "function", "loop", "compiler"],
    "movies": ["inception", "avatar", "gladiator", "matrix", "interstellar"]
}

LEADERBOARD_FILE = "leaderboard.json"


# ==============================
# UTILITY FUNCTIONS
# ==============================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def choose_category():
    print(Fore.CYAN + "\nAvailable Categories:")
    for i, cat in enumerate(WORDS.keys(), 1):
        print(f"{i}. {cat}")

    choice = int(input("\nChoose category number: "))
    category = list(WORDS.keys())[choice - 1]
    return category


def choose_difficulty():
    print(Fore.YELLOW + "\nChoose Difficulty:")
    print("1. Easy (8 lives)")
    print("2. Medium (6 lives)")
    print("3. Hard (4 lives)")

    choice = input("Select: ")

    if choice == "1":
        return 8
    elif choice == "2":
        return 6
    else:
        return 4


def display_word(word, guessed):
    return " ".join([letter if letter in guessed else "_" for letter in word])


def calculate_score(lives, word):
    return (lives * 10) + (len(word) * 5)


def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return []

    with open(LEADERBOARD_FILE, "r") as f:
        return json.load(f)


def save_leaderboard(leaderboard):
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(leaderboard, f, indent=4)


def update_leaderboard(name, score):
    leaderboard = load_leaderboard()
    leaderboard.append({"name": name, "score": score})
    leaderboard = sorted(leaderboard, key=lambda x: x["score"], reverse=True)
    leaderboard = leaderboard[:5]
    save_leaderboard(leaderboard)


def show_leaderboard():
    leaderboard = load_leaderboard()
    print(Fore.MAGENTA + "\n🏆 Leaderboard")
    print("-" * 25)
    for i, entry in enumerate(leaderboard, 1):
        print(f"{i}. {entry['name']} - {entry['score']} pts")
    print("-" * 25)


# ==============================
# MAIN GAME
# ==============================

def play():
    clear()
    print(Fore.GREEN + Style.BRIGHT + "🎮 WELCOME TO TERMINAL HANGMAN 🎮")

    category = choose_category()
    lives = choose_difficulty()
    word = random.choice(WORDS[category])
    guessed_letters = []
    wrong_guesses = 0

    # This tracks correct letters separately
    correct_letters = set()

    while wrong_guesses < len(STAGES) - 1 and lives > 0:

        clear()
        print(Fore.BLUE + f"Category: {category}")
        print(Fore.RED + STAGES[wrong_guesses])
        print(Fore.WHITE + "\nWord:", display_word(word, guessed_letters))
        print(Fore.YELLOW + f"Lives Remaining: {lives}")
        print("Guessed Letters:", ", ".join(guessed_letters))

        guess = input("\nEnter a letter: ").lower().strip()

        # Validation
        if len(guess) != 1 or not guess.isalpha():
            print(Fore.RED + "Enter a single valid letter!")
            input("Press Enter to continue...")
            continue

        if guess in guessed_letters:
            print(Fore.RED + "Already guessed!")
            input("Press Enter to continue...")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(Fore.GREEN + "Correct!")
            correct_letters.add(guess)
        else:
            print(Fore.RED + "Wrong!")
            lives -= 1
            wrong_guesses += 1

        # ✅ NEW WIN CHECK (bulletproof)
        if set(word) == correct_letters:
            clear()
            print(Fore.GREEN + STAGES[wrong_guesses])
            print(Fore.GREEN + f"\n🎉 CONGRATULATIONS! YOU WON! 🎉")
            print(Fore.CYAN + f"The word was '{word}'")

            score = calculate_score(lives, word)
            print(Fore.YELLOW + f"Your Score: {score}")

            name = input("Enter your name for leaderboard: ")
            update_leaderboard(name, score)
            show_leaderboard()
            return

    # Game over
    clear()
    print(Fore.RED + STAGES[-1])
    print(Fore.RED + f"\n💀 GAME OVER! The word was '{word}'")
    show_leaderboard()


# ==============================
# RUN GAME
# ==============================

if __name__ == "__main__":
    play()
