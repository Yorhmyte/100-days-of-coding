print("Welcome to treasure island,\n Your mission is to find the the tresure.")
direction = input("What way will you like to go? 'Right' or 'Left'? \n").lower()

if direction == 'Left':
    transport = input("Will you like to 'swim' or 'wait'? \n").lower()
    if transport == 'Wait':
        door = input("Which door? 'Blue', 'Red' or 'Yellow'?\n ").lower()
        if door == 'Yellow':
            print("Congatulations, you found the treasure.")
        else:
            print("You opened an empty door, Game Over.")
        print("Congratulations, You can proceed to the next stage")
    else:
        print("Sorry, you can't swim, Game Over.")
    
else:
    print("You chose the wrong direction, Game Over.") 