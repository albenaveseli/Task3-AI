"""
Algoritmet e kërkimit: MiniMax dhe MiniMax me Alpha-Beta Pruning.

Konventa:
  - I Bardhi është lojtari MAX (kërkon vlerën më të madhe).
  - I Ziu është lojtari MIN (kërkon vlerën më të vogël).
  - Një "nyje" = çdo pozicion që vizitohet (përfshirë rrënjën).

Të dy algoritmet përdorin të njëjtën renditje lëvizjesh dhe të njëjtin
rregull për barazimet (mbahet lëvizja e parë me vlerën më të mirë), prandaj
japin saktësisht të njëjtin rezultat. I vetmi ndryshim është numri i
nyjeve që vizitojnë.
"""

import gc
import statistics
import time
from dataclasses import dataclass, field
from typing import Optional

import chess

from evaluation import PIECE_VALUES, evaluate

MATE_SCORE = 100_000   # vlera e matit; i zbritet "ply" që mati më i shpejtë të preferohet
INFINITY = 1_000_000
ALGORITHMS = ("MiniMax", "Alpha-Beta")


@dataclass
class SearchResult:
    algorithm: str
    depth: int
    score: int                       # vlerësimi (centipawn, nga ana e të Bardhit)
    best_move: Optional[chess.Move]  # None vetëm nëse pozicioni është mat/pat
    principal_variation: list        # lëvizjet e linjës më të mirë
    nodes: int
    time_ms: float                   # mediana e kohëve të matura
    time_runs: list = field(default_factory=list)  # të gjitha kohët e matura (ms)

    @property
    def time_min_ms(self) -> float:
        return min(self.time_runs) if self.time_runs else self.time_ms

    @property
    def time_max_ms(self) -> float:
        return max(self.time_runs) if self.time_runs else self.time_ms


def order_moves(board: chess.Board) -> list:
    """Renditja e lëvizjeve: kapjet e para (viktima më e vlefshme, sulmuesi
    më i lirë - MVV-LVA), pastaj promovimet, pastaj të tjerat.
    Renditja është e qëndrueshme: gjithmonë e njëjtë për të njëjtin pozicion."""
    def priority(move: chess.Move) -> int:
        score = 0
        if board.is_capture(move):
            victim = board.piece_at(move.to_square)
            victim_value = PIECE_VALUES[victim.piece_type] if victim else PIECE_VALUES[chess.PAWN]  # en passant
            attacker_value = PIECE_VALUES[board.piece_at(move.from_square).piece_type]
            score += 10 * victim_value - attacker_value
        if move.promotion:
            score += PIECE_VALUES[move.promotion]
        return score

    return sorted(board.legal_moves, key=priority, reverse=True)


def terminal_score(board: chess.Board, ply: int) -> Optional[int]:
    """Vlera e pozicionit përfundimtar, ose None nëse loja vazhdon."""
    if board.is_insufficient_material():
        return 0
    if any(board.legal_moves):
        return None
    if board.is_check():  # mat: lojtari në radhë ka humbur
        return -(MATE_SCORE - ply) if board.turn == chess.WHITE else MATE_SCORE - ply
    return 0              # pat (stalemate)


class Searcher:
    def __init__(self):
        self.nodes = 0

    # ------------------------------------------------------------------
    # MiniMax
    # ------------------------------------------------------------------
    def minimax(self, board: chess.Board, depth: int, ply: int = 0):
        """Kthen (vlera, variacioni_kryesor)."""
        self.nodes += 1

        final = terminal_score(board, ply)
        if final is not None:
            return final, []
        if depth == 0:
            return evaluate(board), []

        maximizing = board.turn == chess.WHITE
        best_score = -INFINITY if maximizing else INFINITY
        best_line = []

        for move in order_moves(board):
            board.push(move)
            score, line = self.minimax(board, depth - 1, ply + 1)
            board.pop()

            if (maximizing and score > best_score) or (not maximizing and score < best_score):
                best_score = score
                best_line = [move] + line

        return best_score, best_line

    # ------------------------------------------------------------------
    # MiniMax me Alpha-Beta Pruning
    # ------------------------------------------------------------------
    def alphabeta(self, board: chess.Board, depth: int, alpha: int, beta: int, ply: int = 0):
        """Kthen (vlera, variacioni_kryesor).
        alpha = vlera më e mirë e garantuar për MAX deri tani
        beta  = vlera më e mirë e garantuar për MIN deri tani
        Kur alpha >= beta, degët e mbetura nuk ndikojnë në rezultat dhe priten."""
        self.nodes += 1

        final = terminal_score(board, ply)
        if final is not None:
            return final, []
        if depth == 0:
            return evaluate(board), []

        best_line = []

        if board.turn == chess.WHITE:             # MAX
            best_score = -INFINITY
            for move in order_moves(board):
                board.push(move)
                score, line = self.alphabeta(board, depth - 1, alpha, beta, ply + 1)
                board.pop()

                if score > best_score:
                    best_score = score
                    best_line = [move] + line
                alpha = max(alpha, best_score)
                if alpha >= beta:
                    break                         # prerje beta
        else:                                     # MIN
            best_score = INFINITY
            for move in order_moves(board):
                board.push(move)
                score, line = self.alphabeta(board, depth - 1, alpha, beta, ply + 1)
                board.pop()

                if score < best_score:
                    best_score = score
                    best_line = [move] + line
                beta = min(beta, best_score)
                if alpha >= beta:
                    break                         # prerje alpha

        return best_score, best_line


def search(board: chess.Board, depth: int, algorithm: str) -> SearchResult:
    """Ekzekuton një kërkim dhe mat nyjet dhe kohën.
    algorithm: "MiniMax" ose "Alpha-Beta"."""
    if depth < 1:
        raise ValueError("Thellësia e kërkimit duhet të jetë të paktën 1")
    if algorithm not in ALGORITHMS:
        raise ValueError(f"Algoritëm i panjohur: {algorithm}")

    board = board.copy()
    searcher = Searcher()

    # Garbage collector-i çaktivizohet gjatë matjes që të mos shtojë zhurmë në kohë.
    gc_was_enabled = gc.isenabled()
    gc.disable()
    try:
        start = time.perf_counter()
        if algorithm == "MiniMax":
            score, pv = searcher.minimax(board, depth)
        else:
            score, pv = searcher.alphabeta(board, depth, -INFINITY, INFINITY)
        elapsed_ms = (time.perf_counter() - start) * 1000
    finally:
        if gc_was_enabled:
            gc.enable()

    return SearchResult(
        algorithm=algorithm,
        depth=depth,
        score=score,
        best_move=pv[0] if pv else None,
        principal_variation=pv,
        nodes=searcher.nodes,
        time_ms=elapsed_ms,
        time_runs=[elapsed_ms],
    )


def benchmark(board: chess.Board, depth: int, algorithm: str, repeats: int = 3,
              min_total_ms: float = 500.0, max_runs: int = 25) -> SearchResult:
    """Përsërit kërkimin dhe kthen medianën e kohëve.

    Kërkimi përsëritet të paktën `repeats` herë. Kërkimet e shpejta përsëriten
    derisa koha totale të arrijë `min_total_ms` (por jo më shumë se `max_runs`
    herë), sepse kohët e vogla janë më të ndjeshme ndaj zhurmës së sistemit.
    Te kërkimet e shpejta ekzekutimi i parë është vetëm ngrohje (cache, alokime)
    dhe nuk numërohet. Nyjet, vlera dhe PV duhet të jenë identike në çdo përsëritje."""
    if repeats < 1:
        raise ValueError("repeats duhet të jetë të paktën 1")

    first = search(board, depth, algorithm)
    times = [] if first.time_ms < min_total_ms else [first.time_ms]   # ngrohja nuk numërohet
    while len(times) < repeats or (sum(times) < min_total_ms and len(times) < max_runs):
        run = search(board, depth, algorithm)
        if (run.nodes, run.score, run.principal_variation) != (first.nodes, first.score, first.principal_variation):
            raise RuntimeError("Kërkimi nuk është determinist")
        times.append(run.time_ms)

    first.time_runs = times
    first.time_ms = statistics.median(times)
    return first
