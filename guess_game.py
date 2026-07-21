import random

games_played = 0
games_won = 0
games_lost = 0
best_score = 0


def play_game():
    global games_played
    global games_won
    global games_lost
    global best_score

    print("\n********** WELCOME TO GUESS THE NUMBER **********")
    games_played += 1

    print("\nChoose Difficulty")
    print("1. Easy   (1-50 | 10 attempts)")
    print("2. Medium (1-100 | 8 attempts)")
    print("3. Hard   (1-500 | 12 attempts)")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        max_number = 50
        max_attempts = 10
    elif choice == "2":
        max_number = 100
        max_attempts = 8
    elif choice == "3":
        max_number = 500
        max_attempts = 12
    else:
        print("Invalid choice! Medium difficulty selected.")
        max_number = 100
        max_attempts = 8

    secret_number = random.randint(1, max_number)
    attempts = 0
    hint_used = False

    print("\nLet's start the game!")
    print(f"Guess a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts.")
    print("💡 Type 'hint' once during the game if you need help.\n")

    while attempts < max_attempts:

        guess = input(
            f"Guess a number between 1 and {max_number} (or type 'hint'): "
        ).lower()

        # Hint Feature
        if guess == "hint":
            if hint_used:
                print("❌ You have already used your hint!")
            else:
                hint_used = True

                if secret_number % 2 == 0:
                    print("💡 Hint: The secret number is EVEN.")
                else:
                    print("💡 Hint: The secret number is ODD.")

            continue

        # Convert input to integer
        try:
            guess = int(guess)
        except ValueError:
            print("❌ Invalid input! Enter a number or type 'hint'.")
            continue

        # Check range
        if guess < 1 or guess > max_number:
            print(f"❌ Number should be between 1 and {max_number}.")
            continue

        attempts += 1

        # Correct Guess
        if guess == secret_number:

            games_won += 1

            score = (max_attempts - attempts + 1) * 10

            if score > best_score:
                best_score = score

            if score >= 90:
                rank = "🏆 Master Guesser"
            elif score >= 70:
                rank = "🥇 Expert"
            elif score >= 50:
                rank = "🥈 Good Player"
            else:
                rank = "🥉 Beginner"

            print("\n================================================")
            print("🎉 CONGRATULATIONS! 🎉")
            print("================================================")
            print(f"✅ You guessed the number in {attempts} attempt(s).")
            print(f"⭐ Your Score : {score}")
            print(f"🏅 Your Rank  : {rank}")
            print("================================================")

            return

        # High or Low
        if guess > secret_number:
            print("⬇️ Too High!")
        else:
            print("⬆️ Too Low!")

        # Temperature Hint
        difference = abs(secret_number - guess)

        if difference <= 5:
            print("🔥 Very Hot!")
        elif difference <= 10:
            print("🌡️ Hot!")
        elif difference <= 20:
            print("😊 Warm!")
        else:
            print("🧊 Cold!")

        print(f"Attempts left: {max_attempts - attempts}\n")

    games_lost += 1

    print("\n💀 GAME OVER!")
    print(f"The secret number was {secret_number}.")


while True:

    play_game()

    print("\n==============================")
    print("📊 GAME STATISTICS")
    print("==============================")
    print(f"🎮 Games Played : {games_played}")
    print(f"✅ Games Won    : {games_won}")
    print(f"❌ Games Lost   : {games_lost}")
    print(f"🏆 Best Score   : {best_score}")
    print("==============================")

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice == "yes":
        continue
    else:
        print("\n********** Thanks for Playing! **********")
        break