colors = ["Blue", "Green", "Red", "White", "Yellow", "Black", "Orange"]

while True:

    response=input("Please enter a basic color name. ").strip().capitalize()
    if response in ("Quit", "Exit"):
        break
    correct_or_not= f"{response} is indeed in the color list. " if response in colors else "Not in list"
    print(correct_or_not)



