
import random

EMPTY = " "
PLAYERS = ("X", "O")

class TicTacToe:
    def __init__(self):
        self.board = [EMPTY] * 9
        self.current_player = "X"

    def available_moves(self):
        return [i for i, cell in enumerate(self.board) if cell == EMPTY]

    def make_move(self, position):
        if position not in self.available_moves():
            return False

        self.board[position] = self.current_player
        return True

    def winner(self):
        lines = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]

        for a, b, c in lines:
            if (
                self.board[a] != EMPTY
                and self.board[a] == self.board[b] == self.board[c]
            ):
                return self.board[a]

        return None

    def is_draw(self):
        return self.winner() is None and not self.available_moves()

    def is_finished(self):
        return self.winner() is not None or self.is_draw()

    def state(self):
        return "".join(
            "_" if cell == EMPTY else cell
            for cell in self.board
        )

    def switch_player(self):
        self.current_player = (
            "O" if self.current_player == "X" else "X"
        )

    def reset(self):
        self.board = [EMPTY] * 9
        self.current_player = "X"