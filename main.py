#Create a program to play rock, paper, and scissors.
#Use a random module to select from the given options 
# Check whether the random guess matches the user’s answer
import random
player = input("enter R P or S")
computer = (random.choice("RPS"))
if player == computer:
    print("the geusses match")
else :
    print("the geusses don't match")