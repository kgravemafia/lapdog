import random

def lapdog():
    diceValue = random.randint(1, 6)
    return diceValue

def startGame():
    print("Welcome to the game!")
    print("this program is now live on git")
    ourdog = lapdog()
    theirdog = lapdog()
    print("You rolled a" , ourdog)
    print("You rolled a", theirdog)
startGame()