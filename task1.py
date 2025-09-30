import random

# Predefined word list
words = ["python", "hangman", "simple", "game", "random"]
word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = []

print("🎯 Welcome to Hangman!")
print("I'm thinking of a word with", len(word), "letters.")
print("Word:", " ".join(guessed))

# Game loop
while attempts > 0 and "_" in guessed:
    guess = input("\nGuess a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("⚠️ Please enter a single valid letter.")
        continue

    if guess in used_letters:
        print("⚠️ You already guessed that letter.")
        continue

    used_letters.append(guess)

    if guess in word:
        print("✅ Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print(f"❌ Wrong! Attempts left: {attempts}")

    print("\nWord:", " ".join(guessed))
    print("Used letters:", ", ".join(used_letters))

# End of game

    print("\n🎉 You win! The word was:", word)
else:
    print("\n💀 You ran out of attempts. The word was:", word)
