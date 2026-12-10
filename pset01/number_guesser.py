import random

secret_number = random.randint(1, 1000)
guess_count = 0


def show_intro():
    print("Welcome to the Number Guesser Game!")
    print("Please input a number between 1 and 1000.")
    print("Type 'bye' or 'exit' to quit the game.")





def quit_game():
    print("Thanks for playing!")

 

show_intro()



while True:
    response = input("Enter a number or 'bye' or 'exit' to quit game: ").strip().lower()
    if response in ("exit", "bye"):
        quit_game()
        break
    elif not response.isdigit():
        print("Please enter a valid number.")
        continue
    
    guess = int(response)  
    guess_count += 1
    
    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Congratulations! You guessed the number!")
        print("You took", guess_count, "guess(es).")
        guess_count = 0 
        secret_number = random.randint(1, 1000)
        





