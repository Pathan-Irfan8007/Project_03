
# Guess_The_Number_Game

import random
import time

print("Let's play a game....")
time.sleep(1)
print("Instructions :")
print("• You have to guess the number between 1 to 10 .\n")
time.sleep(2)
n = random.randint(1,10)
a = 0
guesses = 0
while(a != n):
    guesses += 1
    a = int(input("Guess the number :"))
    if(a > n):
        print("Lower number please..\n")
    elif(a < n):
        print("Higher number please..\n")

print(f"\nYou have guessed the number {n} in {guesses} attempts .")