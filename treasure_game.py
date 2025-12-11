print(r"""
***********************************************************************
                    ____...------------...____
               _.-"` /o/__ ____ __ __  __ \o\_`"-._
             .'     / /                    \ \     '.
             |=====/o/======================\o\=====|
             |____/_/________..____..________\_\____|
             /   _/ \_     <_o#\__/#o_>     _/ \_   \
             \_________\####/_________/
              |===\!/========================\!/===|
              |   |=|          .---.         |=|   |
              |===|o|=========/     \========|o|===|
              |   | |         \() ()/        | |   |
              |===|o|======{'-.) A (.-'}=====|o|===|
              | __/ \__     '-.\uuu/.-'    __/ \__ |
              |==== .'.'^'.'.====|
          jgs |  _\o/   __  {.' __  '.} _   _\o/  _|
              `""""-""""""""""""""""""""""""""-""""`      
***********************************************************************""")




print("Welcome to the treasure island")



print("Your mission is to find the treasure🏴‍☠️")

choice1 = input("You\'re at a cross road. Where do you want to go?.Type 'left' or 'right'").lower()

if choice1 == "right":
    choice2 = input("""You have come to a lake.
        There is an island in the middle of the lake.
        Type 'wait' to wait for a boat.
        Type 'swim' to swim across.\n""").lower()
    if choice2 == "wait":
        # continue
        choice3 = input(""" You have arrived the island unharmed. There's 3 houses with 3 different doors.
            One red, one green and one blue. Which colour do you choose?\n""").lower()
        if choice3 == "red":
            print("You\'ve been attacked by a soldier. Game Over :))")
        elif choice3 == "green":
            print("You have been attacked by a bear. Game Over :))")
        elif choice3 == "blue":
            print("You found the treasure! You Win!🪙")
        else:
            print("You entered the wrong colour. Please choose from the mentioned options")   
    elif choice2 == "swim":
        print("You\'ve been attacked by a fish. Game Over :))")
    else:
        print("You entered the wrong option. Please choose from the mentioned options")
elif choice1 == "left":
    print("There's aligators waiting for you. Game Over :))")
else:
    print("You printed the wrong option. try again with the mentioned options only.")