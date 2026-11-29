# Creating classes to use in game

# players for the game
class Player:

    # defines a name for each player so it can refer to them, and
    # gives them a symbol to differentiate whether their X or O
    def __init__(self, name: str, symbol: str):
        self.name = name
        self.symbol = symbol


# tic tac toe board
class Board:

    # uses a nested list/matrix to create a list that represents a 3x3 grid
    def __init__(self):
        self.lst1 = [1,2,3]
        self.lst2 = [4,5,6]
        self.lst3 = [7,8,9]

        self.gameMatrix = [self.lst1, self.lst2, self.lst3]

    # adds the symbol of the player currently going to the board's matrix
    def inputSymbol(self, position, symbol):
        self.symbol = symbol
        self.position = position

        for i in self.gameMatrix:
            for j in i:
                # when checking each index of the matrix, if the value at that position equals
                # the position that the player inputted, this means there's still a free space
                # there in the grid and can therefore have a symbol written in it
                if j == self.position:
                    ## depending on the position inputted, draw that player's symbol at the
                    ## matrix's position
                    if j == 1:
                        self.gameMatrix[0][0] = self.symbol
                    elif j == 2:
                        self.gameMatrix[0][1] = self.symbol
                    elif j == 3:
                        self.gameMatrix[0][2] = self.symbol
                    elif j == 4:
                        self.gameMatrix[1][0] = self.symbol
                    elif j == 5:
                        self.gameMatrix[1][1] = self.symbol
                    elif j == 6:
                        self.gameMatrix[1][2] = self.symbol
                    elif j == 7:
                        self.gameMatrix[2][0] = self.symbol
                    elif j == 8:
                        self.gameMatrix[2][1] = self.symbol
                    elif j == 9:
                        self.gameMatrix[2][2] = self.symbol

    # draws board with updated inputted symbols
    def displayBoard(self):
        print(" -------------------")

        for i in self.gameMatrix:
            print(" |", end = " ")

            # for each position in the list representing the board, check to
            # see if either player has inputted their symbol. if they have,
            # write that symbol. otherwise, write a space. everything else
            # draws the lines of the tic tac toe game
            for j in i:
                if j not in ["X", "O"]:
                    print("  ", end = " ")
                else:
                    print("", j, end = " ")

                print(" |", end = " ")

            print("\n", end = " ")
            print("-------------------")

    # checks to see if someone has gotten 3 in a row
    def checkWin(self):
        # # iterates through the gameMatrix list
        # for i in self.gameMatrix:

        #     # iterates through each position within each of gameMatrix's lists
        #     for j in i:

        # checks if the first position in the current list is not its starting value
        if self.gameMatrix[0][0] != 1:

            # checks if the adjacent symbols are the same, therefore the player has won
            if self.gameMatrix[0][0] == self.gameMatrix[0][1] and self.gameMatrix[0][0] == self.gameMatrix[0][2]:
                return True

            elif self.gameMatrix[0][0] == self.gameMatrix[1][1] and self.gameMatrix[0][0] == self.gameMatrix[2][2]:
                return True

            elif self.gameMatrix[0][0] == self.gameMatrix[1][0] and self.gameMatrix[0][0] == self.gameMatrix[2][0]:
                return True

        # logic repeated for each position and its possible win conditions
        if self.gameMatrix[0][1] != 2:

            if self.gameMatrix[0][1] == self.gameMatrix[0][0] and self.gameMatrix[0][1] == self.gameMatrix[0][2]:
                return True

            elif self.gameMatrix[0][1] == self.gameMatrix[1][1] and self.gameMatrix[0][1] == self.gameMatrix[2][1]:
                return True

        if self.gameMatrix[0][2] != 3:

            if self.gameMatrix[0][2] == self.gameMatrix[0][1] and self.gameMatrix[0][2] == self.gameMatrix[0][0]:
                return True

            elif self.gameMatrix[0][2] == self.gameMatrix[1][1] and self.gameMatrix[0][2] == self.gameMatrix[2][0]:
                return True

            elif self.gameMatrix[0][2] == self.gameMatrix[1][2] and self.gameMatrix[0][2] == self.gameMatrix[2][2]:
                return True

        if self.gameMatrix[1][0] != 4:

            if self.gameMatrix[1][0] == self.gameMatrix[1][1] and self.gameMatrix[1][0] == self.gameMatrix[1][2]:
                return True

            elif self.gameMatrix[1][0] == self.gameMatrix[0][0] and self.gameMatrix[1][0] == self.gameMatrix[2][0]:
                return True

        if self.gameMatrix[1][1] != 5:

            if self.gameMatrix[1][1] == self.gameMatrix[0][0] and self.gameMatrix[1][1] == self.gameMatrix[2][2]:
                return True

            elif self.gameMatrix[1][1] == self.gameMatrix[0][1] and self.gameMatrix[1][1] == self.gameMatrix[2][1]:
                return True

            elif self.gameMatrix[1][1] == self.gameMatrix[0][2] and self.gameMatrix[1][1] == self.gameMatrix[2][0]:
                return True

            elif self.gameMatrix[1][1] == self.gameMatrix[1][0] and self.gameMatrix[1][1] == self.gameMatrix[1][2]:
                return True

        if self.gameMatrix[1][2] != 6:

            if self.gameMatrix[1][2] == self.gameMatrix[1][1] and self.gameMatrix[1][2] == self.gameMatrix[1][0]:
                return True

            elif self.gameMatrix[1][2] == self.gameMatrix[0][2] and self.gameMatrix[1][2] == self.gameMatrix[2][2]:
                return True

        if self.gameMatrix[2][0] != 7:

            if self.gameMatrix[2][0] == self.gameMatrix[1][0] and self.gameMatrix[2][0] == self.gameMatrix[0][0]:
                return True

            elif self.gameMatrix[2][0] == self.gameMatrix[1][1] and self.gameMatrix[2][0] == self.gameMatrix[0][2]:
                return True

            elif self.gameMatrix[2][0] == self.gameMatrix[2][1] and self.gameMatrix[2][0] == self.gameMatrix[2][2]:
                return True

        if self.gameMatrix[2][1] != 8:

            if self.gameMatrix[2][1] == self.gameMatrix[2][0] and self.gameMatrix[2][1] == self.gameMatrix[2][2]:
                return True

            elif self.gameMatrix[2][1] == self.gameMatrix[1][1] and self.gameMatrix[2][1] == self.gameMatrix[0][1]:
                return True

        if self.gameMatrix[2][2] != 9:

            if self.gameMatrix[2][2] == self.gameMatrix[1][2] and self.gameMatrix[2][2] == self.gameMatrix[0][2]:
                return True

            elif self.gameMatrix[2][2] == self.gameMatrix[1][1] and self.gameMatrix[2][2] == self.gameMatrix[0][0]:
                return True

            elif self.gameMatrix[2][2] == self.gameMatrix[2][1] and self.gameMatrix[2][2] == self.gameMatrix[2][0]:
                return True

        # if all the winning conditions are checked and none of them are met, return False to indicate that
        # no one has won yet
        return False

# Main actions

print("Hello! Welcome to Tic-Tac-Toe")
print("\n")

# input for player's name
player1Name = str(input("Player 1, what is your name: "))

player1Symbol = ""

# keeps asking for the player to choose a symbol until they choose x or o, since
# these should be the only valid symbols to use
while player1Symbol not in ["X", "O"]:
  player1Symbol = str(input("Player 1, what is your symbol (X or O): ")).upper()

  if player1Symbol not in ["X", "O"]:
    print("Choose a different symbol")

# repeated logic for player 2
player2Name = str(input("Player 2, what is your name: "))

if player1Symbol == "X":
    player2Symbol = "O"
else: 
    player2Symbol = "X"

print("\n")
print(f"{player1Name} (Player 1) - Your symbol is: {player1Symbol}")
print(f"{player2Name} (Player 2) - Your symbol is: {player2Symbol}")

# creates both players and the one game board
player1 = Player(player1Name, player1Symbol)
player2 = Player(player2Name, player2Symbol)

gameBoard = Board()

# keeps track of whose turn it is
currentPlayer = None

# used to continuously play the game until someone has won
hasWon = False

# keeps track of the spaces that have been fills to later determine ties
occupiedSpaces = []

# displays the board posiitions
print("\n")

print("These are the board positions by number")
print("-------------------")
print("|  1  |  2  |  3  |")
print("-------------------")
print("|  4  |  5  |  6  |")
print("-------------------")
print("|  7  |  8  |  9  |")
print("-------------------")

print("\n")


# continuously run the game until someone has won or all spaces are filled and no one has won (tie)
while hasWon == False and len(occupiedSpaces) < 9:
    # switches the player on each new loop
    if currentPlayer == player1:
        currentPlayer = player2
    else:
        currentPlayer = player1

    # used to pass in the position the player inputs when updating board (resets as 0)
    position = 0

    # does each player's turn

    # keeps asking for the player to choose a position until they choose something from 1-9, since
    # these should be the only valid positions to use
    while True:
        try:
            position = int(input(f"{currentPlayer.name}, what position would you like to put your symbol: "))

            if position not in range(1, 10) or position in occupiedSpaces:
                print("Choose a different position")

            else:
                break
        except ValueError:
            print("Choose a different position")

    # appends the position to remember it as a position that is now occupied
    occupiedSpaces.append(position)

    # updates player inputs, draws the board, and checks to see if anyone has won yet
    gameBoard.inputSymbol(position, currentPlayer.symbol)
    gameBoard.displayBoard()
    hasWon = gameBoard.checkWin()

    print("\n")

# if someone has won, print that they have won 
if hasWon == True:
    print(f"{currentPlayer.name} has won!!")

# if no one has won but we've exited the while loop, this means there's a tie
else:
  print("There's a tie!!")