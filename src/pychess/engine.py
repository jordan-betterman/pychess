"""
Responsible for storing all the information about the current state of the game

It will also be responsible for determining the valid moves in current state

It will also keep a move log.
"""


class GameState:
    def __init__(self) -> None:
        self.board = [
            ["dR", "dN", "dB", "dQ", "dK", "dB", "dN", "dR"],
            ["dP", "dP", "dP", "dP", "dP", "dP", "dP", "dP"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["lP", "lP", "lP", "lP", "lP", "lP", "lP", "lP"],
            ["lR", "lN", "lB", "lQ", "lK", "lB", "lN", "lR"],
        ]
        self.white_to_move = True
        self.move_log = []
