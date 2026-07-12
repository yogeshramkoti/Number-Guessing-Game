import random

print("=" * 50)
print("🎮 WELCOME TO THE NUMBER GUESSING GAME 🎮")
print("=" * 50)

while True:

    print("\nChoose Difficulty Level")
    print("1. Easy (10 Attempts)")
    print("2. Medium (7 Attempts)")
    print("3. Hard (5 Attempts)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        attempts = 10
    elif choice == "2":
        attempts = 7
    elif choice == "3":
        attempts = 5
    else:
        print("❌ Invalid Choice! Defaulting to Medium.")
        attempts = 7

    secret_number = random.randint(1, 100)

    print("\nI have selected a number between 1 and 100.")
    print(f"You have {attempts} attempts to guess it.")

    guessed = False

    while attempts > 0:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("⚠️ Please enter a number between 1 and 100.")
                continue

            if guess < secret_number:
                print("📉 Too Low!")

            elif guess > secret_number:
                print("📈 Too High!")

            else:
                print("\n🎉 Congratulations!")
                print(f"You guessed the correct number: {secret_number}")
                guessed = True
                break

            attempts -= 1
            print(f"Remaining Attempts: {attempts}")

        except ValueError:
            print("❌ Please enter a valid number.")

    if not guessed:
        print("\n😢 Game Over!")
        print(f"The correct number was: {secret_number}")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\nThank you for playing! 👋")
        break