size = 4

print("====================================")
print("       CREATE WUMPUS WORLD")
print("====================================")

print("Grid positions are from 0 to 3")
print("Example: 2 3 means row=2 column=3")
print("Agent starts at (0,0)\n")


def get_position(name, occupied):

    while True:
        try:
            position = tuple(
                map(int, input(f"Enter {name} position (row col): ").split())
            )

            if len(position) != 2:
                print("Enter two numbers only!")
                continue

            x, y = position

            # Check range
            if not (0 <= x < size and 0 <= y < size):
                print("Position must be between 0 and 3")
                continue

            # Starting position
            if position == (0, 0):
                print("Agent already starts at (0,0)")
                continue

            # Already occupied
            if position in occupied:
                print("Cell already occupied!")
                continue

            return position

        except ValueError:
            print("Enter numbers only!")


occupied = {(0,0)}

wumpus = get_position("Wumpus", occupied)
occupied.add(wumpus)

pit = get_position("Pit", occupied)
occupied.add(pit)

gold = get_position("Gold", occupied)
occupied.add(gold)


print("\nEnvironment Created Successfully!")


#agent

agent = (0,0)

visited = set()
visited.add(agent)



#Percept Function

def sense(agent):

    x, y = agent

    percepts = []

    # Check Wumpus nearby
    if abs(x-wumpus[0]) + abs(y-wumpus[1]) == 1:
        percepts.append("Stench")

    # Check Pit nearby
    if abs(x-pit[0]) + abs(y-pit[1]) == 1:
        percepts.append("Breeze")

    # Check Gold
    if agent == gold:
        percepts.append("Glitter")

    return percepts



#Displaying the grid

def print_grid():

    print("\n        WUMPUS WORLD")
    print("     0   1   2   3")
    print("   +---+---+---+---+")

    for i in range(size):

        print(i, end="  |")

        for j in range(size):

            cell = (i,j)

            if cell == agent:
                print(" A |", end="")

            elif cell in visited:
                print(" . |", end="")

            else:
                print(" ? |", end="")

        print()
        print("   +---+---+---+---+")



#Starting the game

print("\n================================")
print("        WUMPUS WORLD GAME")
print("================================")

print("""
Controls:
W - Move Up
S - Move Down
A - Move Left
D - Move Right
Q - Quit
""")


#Game Loop

while True:


    print_grid()

    print("\nAgent Position:", agent)


    # Get percepts
    percepts = sense(agent)


    if percepts:
        print("Percepts:", percepts)

    else:
        print("Percepts: Nothing")



    # Check result

    if agent == gold:

        print("\n🏆 YOU FOUND THE GOLD!")
        print("Game Won!")
        break


    if agent == wumpus:

        print("\n💀 GAME OVER!")
        print("You entered the Wumpus cell!")
        break


    if agent == pit:

        print("\n💀 GAME OVER!")
        print("You fell into the Pit!")
        break



    # User action

    move = input("\nEnter your move: ").lower()


    x,y = agent


    if move == "w":
        new_position = (x-1,y)

    elif move == "s":
        new_position = (x+1,y)

    elif move == "a":
        new_position = (x,y-1)

    elif move == "d":
        new_position = (x,y+1)

    elif move == "q":

        print("Game ended!")
        break

    else:

        print("Invalid move!")
        continue



    # Check boundary

    if 0 <= new_position[0] < size and 0 <= new_position[1] < size:

        agent = new_position
        visited.add(agent)

    else:

        print("Cannot move outside grid!")