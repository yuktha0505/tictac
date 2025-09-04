import socket
from tictac import TicTacToe

HOST = input("Enter server IP: ")
PORT = 5000

n = int(input("Enter board size (same as server): "))
game = TicTacToe(n)

symbols = ["X", "O"]

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print("Connected to server!")

while True:
    game.print_board()
    current_symbol = symbols[game.turn % 2]

    if game.turn % 2 == 0:  
        print("Waiting for Player 1...")
        move = client.recv(1024).decode()
        if move in ["WIN", "DRAW"]:
            print("Game over!")
            break
        value=int(input("enter position:"))
        r, c = (value-1)//n,(value-1)
        game.board[r][c] = current_symbol
    else:  
        value=int(input("enter position:"))
        r, c = (value-1)//n,(value-1)
        if game.board[r][c] != " ":
            print("Cell taken, try again.")
            continue
        game.board[r][c] = current_symbol
        client.send(f"{r},{c}".encode())

    
    if game.check_winner(current_symbol):
        game.print_board()
        print(f"Player {current_symbol} wins!")
        break
    if game.is_draw():
        game.print_board()
        print("It's a draw!")
        break

    game.turn += 1

client.close()
