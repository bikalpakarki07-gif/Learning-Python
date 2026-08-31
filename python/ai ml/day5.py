# Large Language model (LLM)

# Chatgpt works:
# pre-tranining   fine tuning alignment interference

# prompy engineering basics:
        # Role     task   context    constraints   output

# Responsible AI:
    # bias privacy limitations transparency accountability
import random

def guess_the_word():
    # List of words to choose from
    word_list = [
        "python", "elephant", "computer", "javascript", "mountain",
        "keyboard", "sunshine", "birthday", "notebook", "umbrella",
        "chocolate", "adventure", "butterfly", "dinosaur", "telephone"
    ]

    # Pick a random word
    word = random.choice(word_list)
    first_letter = word[0]
    last_letter = word[-1]
    word_length = len(word)

    print("=== Guess the Word ===")
    print(f"Hint: The word starts with '{first_letter}' and ends with '{last_letter}'")
    print(f"It has {word_length} letters.\n")

    max_attempts = 5
    attempts = 0

    while attempts < max_attempts:
        guess = input(f"Attempt {attempts + 1}/{max_attempts} - Your guess: ").strip().lower()

        if guess == word:
            print(f"\n🎉 Correct! The word was '{word}'.")
            return
        else:
            attempts += 1
            if attempts < max_attempts:
                print("❌ Wrong, try again.\n")

    print(f"\n😢 Out of attempts! The word was '{word}'.")


if __name__ == "__main__":
    guess_the_word()