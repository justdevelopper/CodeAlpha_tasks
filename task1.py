import random


words = ["apple", "python", "computer", "game", "chatbot"]

word = random.choice(words)
guessed = ["_"] * len(word)   
attempts = 6                 

print("🎮 Welcome in Hangman Game !")
print("word : ", " ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input("enter the word : ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print("✅ Correct")
    else:
        attempts -= 1
        print(f"❌ Wrong! You still have {attempts} tries")

    print("word : ", " ".join(guessed))

if "_" not in guessed:
    print("🎉 Congrats! You win ✅")
else:
    print(f"😢 You lose! The word was {word}")
