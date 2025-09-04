
class TicTacToe:
    def __init__(self, n):
        self.n = n
        self.board = [[" " for _ in range(n)] for _ in range(n)]
        self.turn = 0 
    def print_board(self):
        for i in range(self.n):
            print(" | ".join(self.board[i]))
            if i < self.n - 1:
                print("---" * self.n)

    def check_winner(self, symbol):
        b, n = self.board, self.n

        
        for i in range(n):
            if all(b[i][j] == symbol for j in range(n)):
                return True
            if all(b[j][i] == symbol for j in range(n)):
                return True

        
        if all(b[i][i] == symbol for i in range(n)):
            return True
        if all(b[i][n - 1 - i] == symbol for i in range(n)):
            return True
        return False

    def is_draw(self):
        return all(self.board[i][j] != " " for i in range(self.n) for j in range(self.n))
    
    