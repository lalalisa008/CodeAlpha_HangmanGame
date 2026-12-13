import random


def play_hangman():
    # 5 predefined words as required
    words = ["python", "coding", "laptop", "intern", "script"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6

    print("=== Welcome to Hangman ===")
    print("Guess the word one letter at a time.")

    while incorrect_guesses < max_incorrect:
        display_word = " ".join(
            letter if letter in guessed_letters else "_" for letter in secret_word
        )
        tried = ", ".join(guessed_letters) if guessed_letters else "None"

        print(f"\nWord: {display_word}")
        print(f"Guessed letters: {tried}")
        print(f"Remaining tries: {max_incorrect - incorrect_guesses}")

        if "_" not in display_word:
            print(f"\nYou win! The word was '{secret_word}'.")
            return

        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter (A-Z).")
            continue

        if guess in guessed_letters:
            print("Already guessed that letter—try another.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!")
        else:
            incorrect_guesses += 1
            print("Wrong guess!")

    print(f"\nGame over! The word was '{secret_word}'.")


if __name__ == "__main__":
    play_hangman()
