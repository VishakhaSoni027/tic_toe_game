board = ["-","-","-","-","-","-","-","-","-"]
player = "O"

for i in range(9):

    print(board[0],board[1],board[2])
    print(board[3],board[4],board[5])
    print(board[6],board[7],board[8])

    position = input("Enter your number :")

    if position == "":
        print("Please enter a position")
        continue

    if not position.isdigit():
        print("Please enter only numbers")
        continue

    position = int(position)

    if position < 0 or position > 8:
        print("Enter correct (0 to 8) number")
        continue

    if board[position] == "-":
        board[position] = player
    else:
        print("This is filled")
        continue

    if board[0] == board[1] == board[2] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    elif board[3] == board[4] == board[5] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    elif board[6] == board[7] == board[8] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    elif board[0] == board[3] == board[6] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    elif board[1] == board[4] == board[7] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    elif board[2] == board[5] == board[8] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    elif board[0] == board[4] == board[8] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    elif board[2] == board[4] == board[6] != "-":
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print(player, "Winner")
        break

    if i == 8:
        print(board[0], board[1], board[2])
        print(board[3], board[4], board[5])
        print(board[6], board[7], board[8])
        print("Match Draw")

    if player == "O":
        player = "X"
    else:
        player = "O"