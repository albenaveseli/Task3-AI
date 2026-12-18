"""
Testet e korrektësisë.   Ekzekutimi:  python -m unittest -v
"""

import random
import unittest

import chess

from evaluation import evaluate, evaluation_breakdown, material_score
from search import MATE_SCORE, search

START_FEN = "8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1"


def random_positions(count: int, seed: int) -> list:
    """Pozicione të rastit nga lojëra me lëvizje të rastit (që nuk kanë mbaruar)."""
    rng = random.Random(seed)
    positions = []
    while len(positions) < count:
        board = chess.Board()
        for _ in range(rng.randint(0, 80)):
            moves = list(board.legal_moves)
            if not moves:
                break
            board.push(rng.choice(moves))
        if not board.is_game_over():
            positions.append(board.copy(stack=False))
    return positions


class TestEvaluation(unittest.TestCase):
    def test_start_position_material_is_equal(self):
        self.assertEqual(material_score(chess.Board(START_FEN)), 0)

    def test_breakdown_sums_to_evaluate(self):
        board = chess.Board(START_FEN)
        parts = evaluation_breakdown(board)
        self.assertEqual(parts.pop("TOTALI"), evaluate(board))
        self.assertEqual(sum(parts.values()), evaluate(board))

    def test_symmetry(self):
        """I njëjti pozicion me ngjyrat e ndërruara duhet të ketë vlerën e kundërt."""
        for board in random_positions(200, seed=1):
            self.assertEqual(evaluate(board), -evaluate(board.mirror()), board.fen())

    def test_extra_queen_is_winning(self):
        board = chess.Board(START_FEN)
        board.remove_piece_at(chess.D5)  # i Ziu pa mbretëreshë
        self.assertGreater(evaluate(board), 800)


class TestSearch(unittest.TestCase):
    def test_alphabeta_equals_minimax(self):
        """Alpha-Beta jep të njëjtën vlerë, lëvizje dhe PV, me më pak ose aq nyje."""
        for board in random_positions(12, seed=2):
            for depth in (1, 2, 3):
                mm = search(board, depth, "MiniMax")
                ab = search(board, depth, "Alpha-Beta")
                self.assertEqual(mm.score, ab.score, board.fen())
                self.assertEqual(mm.best_move, ab.best_move, board.fen())
                self.assertEqual(mm.principal_variation, ab.principal_variation, board.fen())
                self.assertLessEqual(ab.nodes, mm.nodes)

    def test_white_mate_in_one(self):
        board = chess.Board("6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1")
        for algorithm in ("MiniMax", "Alpha-Beta"):
            result = search(board, 3, algorithm)
            self.assertEqual(result.best_move, chess.Move.from_uci("a1a8"))
            self.assertEqual(result.score, MATE_SCORE - 1)

    def test_black_mate_in_one(self):
        board = chess.Board("r5k1/8/8/8/8/8/5PPP/6K1 b - - 0 1")
        for algorithm in ("MiniMax", "Alpha-Beta"):
            result = search(board, 3, algorithm)
            self.assertEqual(result.best_move, chess.Move.from_uci("a8a1"))
            self.assertEqual(result.score, -(MATE_SCORE - 1))

    def test_stalemate_is_draw(self):
        board = chess.Board("7k/5Q2/6K1/8/8/8/8/8 b - - 0 1")
        result = search(board, 2, "MiniMax")
        self.assertEqual(result.score, 0)
        self.assertIsNone(result.best_move)

    def test_white_wins_the_queen(self):
        result = search(chess.Board(START_FEN), 3, "Alpha-Beta")
        self.assertEqual(result.best_move, chess.Move.from_uci("f3d5"))  # Qxd5

    def test_principal_variation_is_legal(self):
        for fen in (START_FEN, START_FEN.replace(" w ", " b ")):
            board = chess.Board(fen)
            result = search(board, 4, "Alpha-Beta")
            self.assertEqual(result.best_move, result.principal_variation[0])
            for move in result.principal_variation:
                self.assertIn(move, board.legal_moves)
                board.push(move)


if __name__ == "__main__":
    unittest.main()
