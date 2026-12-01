# imputing the random
import random 
# selecting the options
option = ['r','p','s']                    # Taken 3 Options for the rock paper and seaser
# By using While Loop
while True:                              
    user_input = input('Enter the Rock for (R) , Paper for (P) , Seaser for (S) for Quit(Q): ').lower()   # For the user input to be taken in the lower letter whether he tiped it in the capital
    if user_input == 'q':                 # if the user said q it will break from the loop
        break
    if user_input not in option :         # If user input is not in the options it will continur until it get the options
        continue
    random_num = random.randint(0,2)      # For the random number as variable and making the random integer from 0 to 2 so it can be any thing like 0,1,2 from the list
    computer_choice = option[random_num]  # Mixing the option to the random so that it will take the random varable from the oprion list
    print('Computer Choice is ',computer_choice) # to print the computer choice so that user can see it after the loss or win

    if user_input == 'r' and computer_choice == 's':  # if user choice is r and computer choice is s This will print
        print('You Won :)')                           # if this is true Again to the top of loop
    elif user_input == 'p' and computer_choice == 'r': # if user choice is p and computer choice is r This will print as you won
        print('You Won :)')                           # elif not if then this
    elif user_input == 's' and computer_choice == 'p': # Simpiler with is
        print('You Won :)')                           # We can so may elif conditions
    else :                                           # So at the end we use else
        print('Computer Win :( )') 