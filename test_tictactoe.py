import pytest
from tictactoe import Board, Game


@pytest.fixture
def board():
    return Board()


class TestBoard:
    def test_grille_vide(self, board):
        assert not board.is_full()
        assert board.winner() is None

    def test_jouer_un_coup(self, board):
        board.play(1, 1, "X")
        assert board.cells[1][1] == "X"

    def test_case_occupee(self, board):
        board.play(0, 0, "X")
        with pytest.raises(ValueError):
            board.play(0, 0, "O")

    @pytest.mark.parametrize("row, col", [(-1, 0), (3, 0), (0, 3)])
    def test_hors_grille(self, board, row, col):
        with pytest.raises(ValueError):
            board.play(row, col, "X")

    def test_joueur_inconnu(self, board):
        with pytest.raises(ValueError):
            board.play(0, 0, "Z")

    @pytest.mark.parametrize("coups", [
        [(0, 0), (0, 1), (0, 2)],   # ligne
        [(0, 1), (1, 1), (2, 1)],   # colonne
        [(0, 2), (1, 1), (2, 0)],   # diagonale
    ])
    def test_victoire(self, board, coups):
        for r, c in coups:
            board.play(r, c, "O")
        assert board.winner() == "O"

    def test_affichage(self, board):
        board.play(0, 0, "X")
        assert str(board).splitlines()[0] == "X |   |  "


class TestGame:
    def test_alternance(self):
        game = Game()
        assert game.current == "X"
        game.play(0, 0)
        assert game.current == "O"

    def test_match_nul(self):
        game = Game()
        for r, c in [(0, 0), (0, 1), (0, 2), (1, 1), (1, 0),
                     (1, 2), (2, 1), (2, 0), (2, 2)]:
            game.play(r, c)
        assert game.is_over()
        assert game.board.winner() is None

    def test_jouer_apres_la_fin(self):
        game = Game()
        for r, c in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
            game.play(r, c)
        with pytest.raises(RuntimeError):
            game.play(2, 2)
