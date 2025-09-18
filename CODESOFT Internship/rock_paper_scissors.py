import random

def play_game():
    print("=== CODSOFT Rock-Paper-Scissors ===")
    choices = ["rock", "paper", "scissors"]
    user_score = 0
    computer_score = 0
    round_no = 1

    while True:
        print(f"\n--- Round {round_no} ---")
        user_choice = input("Enter rock, paper, or scissors (or 'quit' to exit): ").strip().lower()

        if user_choice == "quit":
            print("\nGame Over!")
            print(f"Final Score - You: {user_score} | Computer: {computer_score}")
            break

        if user_choice not in choices:
            print("Invalid choice! Please type rock, paper, or scissors.")
            continue

        computer_choice = random.choice(choices)
        print("Computer chose:", computer_choice)

        if user_choice == computer_choice:
            print("It's a tie this round.")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "scissors" and computer_choice == "paper") or \
             (user_choice == "paper" and computer_choice == "rock"):
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"Score - You: {user_score} | Computer: {computer_score}")
        round_no += 1

if __name__ == "__main__":
    play_game()
