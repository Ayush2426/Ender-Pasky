import random

easyWords = [
    "apple", "tiger", "book", "chair", "light", "phone", "green", "dance", "music", "river",
    "plant", "bread", "table", "happy", "cloud", "beach", "mouse", "paper", "earth", "smile",
    "stone", "heart", "grass", "drink", "sweet", "water", "piano", "plant", "coins", "dream"
]

medWords = [
    "mountain", "hospital", "football", "notebook", "airplane", "triangle", "dinosaur", "festival", "umbrella", "medicine",
    "computer", "language", "birthday", "chocolate", "dominoes", "vacation", "geometry", "sandwich", "distance", "firework",
    "elephant", "sunlight", "baseball", "painting", "movement", "princess", "password", "material", "football", "capacity"
]

hardWords = [
    "environment", "strawberry", "electricity", "dictionary", "generation", "architecture", "psychology", "championship", "skyscrapers", "underground",
    "information", "responsible", "personality", "interaction", "application", "temperature", "photograph", "celebration", "resurrection", "transporter",
    "aeroplaning", "revolution", "combination", "mathematics", "connections", "destruction", "consequence", "appreciation", "imagination", "integration"
]

print("Hello, Welcome to EnderPasky - A password guessing game")
print("Choose a difficulty level as Easy | Medium | Hard")
lvl = input("Enter difficulty: ").strip().lower()

if lvl == "easy":
    secret = random.choice(easyWords)
elif lvl == "medium":
    secret = random.choice(medWords)
elif lvl == "hard":
    secret = random.choice(hardWords)
else:
    print("Invalid response, difficulty set to easy by default!!")
    secret = random.choice(easyWords)
    
attempts = 0
print("\nGuess the secret password")

while True:
    guess = input("Guess a password: ")
    attempts += 1
    
    if guess == secret:
        print(f'\nGreat, you guessed it right in {attempts} attempts🔰!')
        break
    else:
        hint = ""
        for i in range(len(secret)):
            if i < len(guess) and guess[i] == secret[i]:
                hint += guess[i]
            else:
                hint += "_"
        print("Hint: ", hint)
print("Game Over!!")
