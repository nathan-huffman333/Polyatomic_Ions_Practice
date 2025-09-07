from os import system
from random import randint


polyatomic_ions = { # Dictionary of common polyatomic ions.
    "acetate": "C2H3O2-",
    "ammonium": "NH4+",
    "bicarbonate": "HCO3-",
    "carbonate": "CO3^-2",
    "chlorate": "ClO3-",
    "cyanide": "CN-",
    "hydrogen phosphate": "HPO4^-2",
    "hydronium": "H3O+",
    "hydroxide": "OH-",
    "nitrate": "NO3-",
    "phosphate": "PO4^-3",
    "sulfate": "SO4^-2",
    }


def title_screen():
    """Function to display the title screen."""
    system('cls')
    print("-" * 220)
    print("POLYATOMIC IONS PRACTICE".center(200))
    print("-" * 220)
    print("Let's practice naming polyatomic ions!".center(200))
    print("Type 'exit' to quit the game.".center(200))
    print("Type 'start' to begin!".center(200))


def ask_formula(polyatomic_ions, ion):
    """Function to ask for the formula of a given polyatomic ion."""
    question = input(f"What is the formula for {list(polyatomic_ions.keys())[ion]}?  ") # Asks the user for the formula of ion with the given name.
    
    if question == list(polyatomic_ions.values())[ion]:
        return True # Returns True if the answer is correct.
    elif question.lower() != 'exit':
        system('cls')
        return(print(f"Wrong! The correct answer is {list(polyatomic_ions.values())[ion]}.")) # Prints the correct answer and a message saying that the user was wrong.
    else:
        return False # Returns False if the user wants to exit.


def ask_name(polyatomic_ions, ion):
    """ Function to ask for the name of a given polyatomic ion."""
    question = input(f"What is the name of the ion with the formula: {list(polyatomic_ions.values())[ion]}?  ") # Asks the user for the name of the ion with the given formula.
    
    if question.lower() == list(polyatomic_ions.keys())[ion]:
        return True # Returns True if the answer is correct.
    elif question.lower() != 'exit':
        system('cls')
        return(print(f"Wrong! The correct answer was {list(polyatomic_ions.keys())[ion]}.")) # Prints the correct answer and a message saying that the user was wrong.
    else:
        return False # Returns False if the user wants to exit.
 

def main():
    playing = False

    title_screen() # Displays the title screen.

    start = input("".center(98))
    start = start.lower()

    if start == "start": # If the user wants to start the game, the playing variable is set to True and the screen is cleared.
        playing = True
        system('cls')
    elif start == "exit": # If the user wants to exit, the screen is cleared.
        system('cls')
    else: # If the user enters an invalid input, they are prompted to enter a valid input until they do so.
        while start != "start" and start != "exit":
            print("Invalid input. Please type 'start' to begin or 'exit' to quit.".center(200))
            start = input("".center(98))
            start = start.lower()
            if start == "start":
                playing = True
                system('cls')
            elif start == "exit":
                system('cls')
    
    score = 0
    questions = 0

    while playing == True:
        formula_or_name_q = randint(0, 1) # Randomly decides whether to ask for the formula or the name of the ion.
        ion = randint(0, len(polyatomic_ions) - 1) # Randomly selects an ion from the dictionary.

        if formula_or_name_q % 2 == 0:
            answer = ask_formula(polyatomic_ions, ion) # Asks for the formula of the selected ion.
            if answer == True: # If the answer is correct, the score is incremented and a message is displayed.
                score += 1
                questions += 1
                system('cls')
                print(f"Correct! Current Score: {score}")
            elif answer == False: # When the user exits the game, their final score and accuracy are displayed.
                system('cls')
                print(f"Your final score was: {score} points.")
                print(f"Total Questions Correct: {score}/{questions}")
                print(f"Accuracy Score: {round((score/questions)*100, 2)}%")
                print("")
                break
            else:
                questions += 1
        else:
            answer = ask_name(polyatomic_ions, ion) # Asks for the name of the selected ion.
            if answer == True: # If the answer is correct, the score is incremented and a message is displayed.
                score += 1
                questions += 1
                system('cls')
                print(f"Correct! Current Score: {score}")
            elif answer == False: # When the user exits the game, their final score and accuracy are displayed.
                system('cls')
                print(f"Your final score was: {score} points.")
                print(f"Total Questions Correct: {score}/{questions}")
                print(f"Accuracy Score: {round((score/questions)*100, 2)}%")
                print("")
                break
            else:
                questions += 1
        print("")

main()