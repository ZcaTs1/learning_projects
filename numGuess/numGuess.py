import random
#move to own function so when the exception happens, it just starts over.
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
    #Fix: Move the inital number assignment to the beginning, otherwise it changes every turn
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
    # num = int(input()) I think this variable is actually unnecessary?
    game_min = 1
    game_max = 100
    # try:
        # if num > 100:
        #     print("Enter a valid integer!")
        #     return
        # elif num < 0:
    #         print("Enter a valid integer!")
    # except ValueError:
    #         print("Enter a valid integer!")
    while True:
        print(f"{game_int}?")
        # if game_int == game_max or game_int == game_min:
        #     print("There are no other numbers possible.")
        #     break
        # I was originally trying to make a case where if the user was not being truthful the computer would eventually recognize that but i wasn
        user_validation = input()
        if user_validation == "higher":
            game_min = game_int
            game_int = binary_algorithim(user_validation, game_min, game_max, game_int)
        elif user_validation == "lower":
            game_max = game_int
            game_int = binary_algorithim(user_validation, game_min, game_max, game_int)
        elif user_validation == "correct":
            print("Thank you for playing with me!")
            break
        else:
            print("Enter higher or lower or correct.")




def binary_algorithim(higher_or_lower, game_min, game_max, num):
    if higher_or_lower == "higher":
        diff = (game_max - num) // 2
        return num + diff
    else:
        diff = (num - game_min) // 2
        return num - diff


def main():
    print("Would you like to")
    print("1. Have the computer guess")
    print("2. Have yourself guess")
    print('Type "1" or "2"')
    while True:
        try:
            answer = int(input())
            if answer == 1:
                computer_guesses()
            elif answer == 2:
                player_guesses()
            else:
                print("Type 1 or 2!")
        except ValueError:
            print("Enter 1 or 2!")




main()
# print("Temp debug print")
