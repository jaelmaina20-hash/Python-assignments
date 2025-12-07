# QN
# Write a program that generates a random number between 1 and 100. The user has to guess the number in a limited number of attempts. Provide feedback after each guess (higher, lower, or correct).
import random

number = random.randint(1, 100)

attempt = 3

print('Guess a nuber between 1 nd 100')
print('You have', attempt, 'attempts')

while attempt > 0:
    guess = int(input('Enter your Guess:'))

    if guess == number:
        print('correct!')
        break

    elif guess < number:
        print('too low!')

    else:
        print('too high!')

    attempt -= 1

if attempt == 0:
    print('out of luck! the number was: ', number )