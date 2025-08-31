import art
import game_data
import random

def get_options(score, option_A, option_B):
    if score == 0:
        option_A =  game_data.data[random.randint(0,49)]
    else:
        option_A = option_B

    print(f"Compare A: {option_A["name"]}, a {option_A["description"]}, from {option_A["country"]}")
    print(art.vs)

    option_B =  game_data.data[random.randint(0,49)]

    while option_B == option_A:
        option_B =  game_data.data[random.randint(0,49)]

    print(f"Against B: {option_B["name"]}, a {option_B["description"]}, from {option_B["country"]}")
    return option_A, option_B



def get_results(a,b):
    if a>b:
        return "A"
    else:
        return "B"

def higher_or_lower():

    print(art.logo)
    guessed = True
    score = 0
    first_option = {}
    second_option = {}

    while guessed:

        first_option,second_option = get_options(score, first_option, second_option)

        answer = input("Who has more followers? Type 'A' or 'B':  ")

        if answer == get_results(first_option['follower_count'],second_option['follower_count']):
            score += 1
            print("\n" * 30)
            print(f"Your current score is: {score}")

        else:
            print("\n" * 30)
            print(art.logo)
            print(f"Wrong. Final score: {score}")
            guessed = False

higher_or_lower()