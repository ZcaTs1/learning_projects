import random, time

def bigger_or_smaller(guess, num, tries):
    if guess < num:
        print("Higher!")
        return False
    elif guess == num:
        print(f"Congrats! You Won in {tries} Tries!")
        return True
    else:
        print("Lower!")
        return False

def player_guesses():
    num=random.randint(1,100)
    total_guesses = 0
    print("Take a guess between 1-100!")
    while True:
        #The program should only accept integers, not other types.
        try:
            guess = int(input())
            total_guesses += 1 #non integer values should not count as guess
            if bigger_or_smaller(guess, num, total_guesses):
                return
        except ValueError:
            print("That is not a valid integer!")

def computer_guesses():
    print('Choose a number between 1 - 100 for the computer to guess! Then tell it "higher" or "lower" or "correct".')
    game_int = 50
    game_min = 1
    game_max = 100
    while True:
        print(f"{game_int}?")
        user_validation = input()
        if user_validation == "higher":
            game_min = game_int + 1
            if cheat_detection(game_min, game_max):
                print("Liar.")
                time.sleep(3)
                break
            game_int = binary_algorithm(game_min, game_max)
        elif user_validation == "lower":
            game_max = game_int - 1
            if cheat_detection(game_min, game_max):
                print("Liar.")
                time.sleep(3)
                break
            game_int = binary_algorithm(game_min, game_max)
        elif user_validation == "correct":
            print("Thank you for playing with me!")
            break
        else:
            print("Enter higher or lower or correct.")


def cheat_detection(game_min, game_max):
    if game_min > game_max:
        return True
    if game_max < game_min:
        return True
    else:
        return False

def binary_algorithm(game_min, game_max):
    return game_min + (game_max - game_min) // 2

def main():
    while True:
        print("Would you like to")
        print("1. Have the computer guess")
        print("2. Have yourself guess")
        print("3. Quit")
        print('Type "1" "2" or "3"')
        try:
            answer = int(input())
            if answer == 1:
                computer_guesses()
            elif answer == 2:
                player_guesses()
            elif answer == 3:
                break
            else:
                print("Type 1, 2, or 3!")
        except ValueError:
            print("Type 1, 2, or 3!")




main()
