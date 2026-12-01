import random

while True:
    difficulty = str(input('Choose your difficulty (easy/medium/hard): '))
    minimum = 1
    maximum = 50

    secret_number = random.randint(minimum, maximum)

    attempts = 0

    guess =  int(input('Enter a number from 1 to 50: '))
    attempts += 1
    print('Total attempts:', attempts)

    while guess != secret_number:

        guess =  int(input('Enter a number from 1 to 50: '))

        if guess > secret_number:
            print('Too high!')
            attempts += 1
            print('Total attempts:', attempts)

        elif guess < secret_number:
            print('too low!')
            attempts += 1
            print('Total attempts:', attempts)

        else:
            print('Congrats! you guessed it!')
            attempts += 1
            print('Total attempts:', attempts)

    play_again = input('Do you want to play again? (yes/no): ').lower()

    if play_again == 'no':
        break