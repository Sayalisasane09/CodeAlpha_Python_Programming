import random

def play_hangman():
    words = ["python", "alpha", "coding", "intern", "github"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_turns = 6

    print("--- Welcome to Hangman! ---")

    while incorrect_guesses < max_turns:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print(f"\nWord: {display_word.strip()}")
        print(f"Incorrect guesses left: {max_turns - incorrect_guesses}")
        
 
        if "_" not in display_word:
            print(f"\n🎉 Congratulations! You guessed the word: {secret_word}")
            break

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses += 1

    if incorrect_guesses == max_turns:
        print(f"\n💥 Game Over! The correct word was: {secret_word}")

if __name__ == "__main__":
    play_hangman()
