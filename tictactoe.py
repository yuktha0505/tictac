class Player1:
    def __init__(self):
        self.name = "Player 1"
        self.symbol = "X"

    def get_move(self, n):
        while True:
            try:
                value=int(input("enter position:"))
                r, c =(value-1)//n,(value-1)%n
                if 0 <= r < n and 0 <= c < n:
                    return r, c
                else:
                    print(f"Coordinates must be between 0 and {n-1}. Try again.")
            except ValueError:
                print("Enter row and col as two integers separated by space.")


class Player2:
    def __init__(self):
        self.name = "Player 2"
        self.symbol = "O"

    def get_move(self, n):
        while True:
            try:
                value=int(input("enter position:"))
                r, c =(value-1)//n,(value-1)%n
                if 0 <= r < n and 0 <= c < n:
                    return r, c
                else:
                    print(f"Coordinates must be between 0 and {n-1}. Try again.")
            except ValueError:
                print("Enter row and col as two integers separated by space.")


class TicTacToe:
    def __init__(self, n, player1, player2):
        self.n = n
        self.board = [[" " for _ in range(n)] for _ in range(n)]
        self.players = [player1, player2]
        self.turn = 0

    def print_board(self):
        for i in range(self.n):
            print(" | ".join(self.board[i]))
            if i < self.n - 1:
                print("---" *n)

    def check_winner(self, player):
        b, n, s = self.board, self.n, player.symbol

       
        for i in range(n):
            if all(b[i][j] == s for j in range(n)): 
                return True
            if all(b[j][i] == s for j in range(n)): 
                return True

        
        if all(b[i][i] == s for i in range(n)):
            return True
        if all(b[i][n - 1 - i] == s for i in range(n)):
            return True

        return False

    def is_draw(self):
        return all(self.board[i][j] != " " for i in range(self.n) for j in range(self.n))

    def play(self):
        while True:
            self.print_board()
            current_player = self.players[self.turn % 2]

            r, c = current_player.get_move(self.n)

            if self.board[r][c] != " ":
                print("Cell already taken, try again.")
                continue

            self.board[r][c] = current_player.symbol

            if self.check_winner(current_player):
                self.print_board()
                print(f"{current_player.name} ({current_player.symbol}) wins! 🎉")
                break

            if self.is_draw():
                self.print_board()
                print("It's a draw!")
                break

            self.turn += 1

n = int(input("Enter board size (>=3): "))
p1 = Player1()
p2 = Player2()
game = TicTacToe(n, p1, p2)
game.play()
