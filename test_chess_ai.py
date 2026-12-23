"""
Testet e korrektësisë.   Ekzekutimi:  python -m unittest -v
"""

import random
import sys
import unittest

import chess

from evaluation import (MOBILITY_WEIGHT, PAWN_SHIELD_BONUS, TEMPO_BONUS, evaluate,
                        evaluation_breakdown, king_safety_for, material_score, positional_for)
from search import MATE_SCORE, benchmark, search

# Që docstring-et shqip (ë, ç) të shfaqen pa gabim në konsolën e Windows.
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")

START_FEN = "8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1"


def random_positions(count: int, seed: int, max_plies: int = 80) -> list:
    """Pozicione të rastit nga lojëra me lëvizje të rastit (që nuk kanë mbaruar)."""
    rng = random.Random(seed)
    positions = []
    while len(positions) < count:
        board = chess.Board()
        for _ in range(rng.randint(0, max_plies)):
            moves = list(board.legal_moves)
            if not moves:
                break
            board.push(rng.choice(moves))
        if not board.is_game_over():
            positions.append(board.copy(stack=False))
    return positions


def assert_same_result(test: unittest.TestCase, board: chess.Board, depth: int):
    mm = search(board, depth, "MiniMax")
    ab = search(board, depth, "Alpha-Beta")
    test.assertEqual(mm.score, ab.score, board.fen())
    test.assertEqual(mm.best_move, ab.best_move, board.fen())
    test.assertEqual(mm.principal_variation, ab.principal_variation, board.fen())
    test.assertLessEqual(ab.nodes, mm.nodes)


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

    def test_pinned_piece_mobility(self):
        """Mbretëresha e bardhë në f3 është e lidhur te mbreti: lëvizshmëria
        numëron vetëm kutitë në vijën e lidhjes (e4 dhe d5)."""
        def queen_mobility(board: chess.Board) -> int:
            """Kontributi i mbretëreshës së bardhë (struktura e ushtarëve mbetet e njëjtë)."""
            without_queen = board.copy()
            without_queen.remove_piece_at(chess.F3)
            return positional_for(board, chess.WHITE) - positional_for(without_queen, chess.WHITE)

        pinned = chess.Board(START_FEN)
        self.assertEqual(queen_mobility(pinned), 2 * MOBILITY_WEIGHT)

        free = chess.Board(START_FEN)
        free.remove_piece_at(chess.D5)
        free.set_piece_at(chess.B8, chess.Piece(chess.QUEEN, chess.BLACK))  # tani pa lidhje
        self.assertGreater(queen_mobility(free), 10 * MOBILITY_WEIGHT)

    def test_pawn_shield_only_in_middlegame(self):
        middlegame = chess.Board("6k1/8/8/8/8/8/5PPP/R2Q2K1 w - - 0 1")   # top + mbretëreshë
        endgame = chess.Board("6k1/8/8/8/8/8/5PPP/6K1 w - - 0 1")
        # Mbreti në g1 mbrohet nga f2, g2, h2.
        self.assertEqual(king_safety_for(middlegame, chess.WHITE), 3 * PAWN_SHIELD_BONUS)
        self.assertEqual(king_safety_for(endgame, chess.WHITE), 0)

    def test_tempo(self):
        white = chess.Board(START_FEN)
        black = chess.Board(START_FEN.replace(" w ", " b "))
        self.assertEqual(evaluate(white) - evaluate(black), 2 * TEMPO_BONUS)


class TestSearch(unittest.TestCase):
    def test_alphabeta_equals_minimax(self):
        """Alpha-Beta jep të njëjtën vlerë, lëvizje dhe PV, me më pak ose aq nyje."""
        for i, board in enumerate(random_positions(12, seed=2)):
            for depth in ((1, 2, 3) if i < 4 else (1, 2)):
                assert_same_result(self, board, depth)

    def test_alphabeta_equals_minimax_endgames(self):
        """E njëjta gjë në pozicione me pak figura (si pozicioni i detyrës)."""
        fens = [START_FEN, START_FEN.replace(" w ", " b "),
                "8/8/4k3/8/2p5/8/B7/7K w - - 0 1", "8/5p2/8/4k3/8/3K4/5P2/1R6 b - - 0 1"]
        for fen in fens:
            for depth in (1, 2, 3):
                assert_same_result(self, chess.Board(fen), depth)

    def test_horizon_effect_depth_1(self):
        """Në thellësinë 1 i Ziu zgjedh Qxf3+ sepse nuk e sheh rikapjen Kxf3
        (efekti i horizontit). Në thellësinë 3 zgjedh Qxd4."""
        board = chess.Board(START_FEN.replace(" w ", " b "))
        self.assertEqual(search(board, 1, "Alpha-Beta").best_move, chess.Move.from_uci("d5f3"))
        self.assertEqual(search(board, 3, "Alpha-Beta").best_move, chess.Move.from_uci("d5d4"))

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
            result = search(board, 3, "Alpha-Beta")
            self.assertEqual(result.best_move, result.principal_variation[0])
            for move in result.principal_variation:
                self.assertIn(move, board.legal_moves)
                board.push(move)

    def test_benchmark_median(self):
        board = chess.Board(START_FEN)
        result = benchmark(board, 2, "Alpha-Beta", repeats=3, min_total_ms=0)
        self.assertEqual(len(result.time_runs), 3)
        self.assertEqual(result.time_ms, sorted(result.time_runs)[1])
        self.assertLessEqual(result.time_min_ms, result.time_ms)
        self.assertLessEqual(result.time_ms, result.time_max_ms)
        self.assertEqual(result.nodes, search(board, 2, "Alpha-Beta").nodes)


if __name__ == "__main__":
    unittest.main()
