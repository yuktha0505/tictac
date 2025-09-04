import socket
from tictac import TicTacToe

HOST = "0.0.0.0"
PORT = 5000

n = int(input("Enter board size (>=3): "))
game = TicTacToe(n)

symbols = ["X", "O"]

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)
print(f"Server started on {HOST}:{PORT}, waiting for player 2...")

conn, addr = server.accept()
print("Player 2 connected:", addr)

while True:
    game.print_board()
    current_symbol = symbols[game.turn % 2]

    if game.turn % 2 == 0:
        value=int(input("enter position:"))  
        r, c = (value-1)//n,(value-1)%n
        if game.board[r][c] != " ":
            print("Cell taken, try again.")
            continue
        game.board[r][c] = current_symbol
        conn.send(f"{r},{c}".encode())
    else:  
        print("Waiting for Player 2...")
        move = conn.recv(1024).decode()
        r, c = map(int, move.split(","))
        game.board[r][c] = current_symbol

    
    if game.check_winner(current_symbol):
        game.print_board()
        print(f"Player {current_symbol} wins!3")
        conn.send("WIN".encode())
        break
    if game.is_draw():
        game.print_board()
        print("It's a draw!")
        conn.send("DRAW".encode())
        break

    game.turn += 1

conn.close()
server.close()
