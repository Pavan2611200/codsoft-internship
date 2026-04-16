import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

print("===== ROCK PAPER SCISSORS GAME =====")

while True:
    print("\nChoose one:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_input = input("Enter your choice (rock/paper/scissors): ").lower()

    if user_input not in choices:
        print("Invalid choice! Try again.")
        continue

    computer_choice = random.choice(choices)

    print(f"\nYou chose: {user_input}")
    print(f"Computer chose: {computer_choice}")

    
    if user_input == computer_choice:
        print("It's a tie!")

    elif (user_input == "rock" and computer_choice == "scissors") or \
         (user_input == "scissors" and computer_choice == "paper") or \
         (user_input == "paper" and computer_choice == "rock"):
        print("You win!")
        user_score += 1

    else:
        print("You lose!")
        computer_score += 1

    
    print(f"Score → You: {user_score} | Computer: {computer_score}")

    
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("\nThanks for playing!")
        break