"""Tic Tac Toe en mode texte."""

EMPTY = " "
PLAYERS = ("X", "O")
LINES = (
    [(0, 0), (0, 1), (0, 2)], [(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)],
)


class Board:
    """Grille 3x3."""

    def __init__(self):
        self.cells = [[EMPTY] * 3 for _ in range(3)]

    def play(self, row, col, player):
        if player not in PLAYERS:
            raise ValueError(f"joueur inconnu : {player}")
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("case hors de la grille")
        if self.cells[row][col] != EMPTY:
            raise ValueError("case déjà occupée")
        self.cells[row][col] = player

    def winner(self):
        for line in LINES:
            values = {self.cells[r][c] for r, c in line}
            if len(values) == 1 and EMPTY not in values:
                return values.pop()
        return None

    def is_full(self):
        return all(cell != EMPTY for row in self.cells for cell in row)

    def __str__(self):
        rows = [" | ".join(row) for row in self.cells]
        return "\n---------\n".join(rows)


class Game:
    """Gère l'alternance des joueurs et la fin de partie."""

    def __init__(self):
        self.board = Board()
        self.current = PLAYERS[0]

    def play(self, row, col):
        if self.is_over():
            raise RuntimeError("la partie est terminée")
        self.board.play(row, col, self.current)
        self.current = PLAYERS[1] if self.current == PLAYERS[0] else PLAYERS[0]

    def is_over(self):
        return self.board.winner() is not None or self.board.is_full()


def main():  # pragma: no cover
    game = Game()
    while not game.is_over():
        print(game.board, "\n")
        try:
            row, col = map(int, input(f"Joueur {game.current}, ligne colonne (0-2) : ").split())
            game.play(row, col)
        except ValueError as err:
            print("Coup invalide :", err)
    print(game.board)
    winner = game.board.winner()
    print(f"Victoire de {winner} !" if winner else "Match nul.")


if __name__ == "__main__":  # pragma: no cover
    main()
