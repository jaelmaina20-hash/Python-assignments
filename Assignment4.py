
# HANGMAN GAME
import random
hangman_words = [
    "abruptly", "bagpipes", "cobweb", "daiquiri", "embezzle", "fjord", "galaxy", "haiku", "icebox", "jackpot", "kayak", "larynx", "matrix", "nymph", "oxygen", "pajama", "quartz", "rhubarb", "sphinx", "transcript"
]
word = random.choice(hangman_words)
word = word.lower()

display = ["-" for _ in word]

guessed_letters = set()
failed_attempts = 0
max_attempts = 4

print("Get ready to play!")
print(" ".join(display))

while failed_attempts < max_attempts and "-" in display:
    try:
        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1:
            raise ValueError("You must enter ONE letter only.")

        if not guess.isalpha():
            raise ValueError("Only letters are allowed.")

        if guess in guessed_letters:
            raise ValueError("You already guessed that letter.")
        
        guessed_letters.add(guess)

        
        if guess in word:
            print("\nCorrect!")
            for i, letter in enumerate(word):
                if letter == guess:
                    display[i] = guess
        else:
            failed_attempts += 1
            print(f"\nWrong! Failed attempts: {failed_attempts}/{max_attempts}")

        print(" ".join(display))

    except ValueError as e:
        print("Invalid input:", e)


if "-" not in display:
    print("\n YOU WON! You guessed the word:", word)
else:
    print("\n YOU LOST!")
    print("The correct word was:", word)
