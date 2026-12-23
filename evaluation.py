"""
Funksioni i vlerësimit (Evaluation Function).

Vlera kthehet gjithmonë nga këndvështrimi i të Bardhit, në centipawn
(100 = një ushtar):
    > 0  -> avantazh për të Bardhin
    < 0  -> avantazh për të Ziun

Vlerësimi = materiali + pozicioni i figurave + siguria e mbretit + avantazhi pozicional

Konstantet janë vlera standarde të njohura nga programet e shahut
(p.sh. tabelat "Simplified Evaluation Function"), të përshtatura pak.
"""

import chess

# ---------------------------------------------------------------------------
# 1. Vlera materiale e figurave
# ---------------------------------------------------------------------------
PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 0,
}

# ---------------------------------------------------------------------------
# 2. Tabelat e pozicionit (Piece-Square Tables)
#    Shkruar si tabela shahu nga ana e të Bardhit: rreshti i parë = rangu 8.
# ---------------------------------------------------------------------------
PAWN_TABLE = [
     0,   0,   0,   0,   0,   0,   0,   0,
    50,  50,  50,  50,  50,  50,  50,  50,
    10,  10,  20,  30,  30,  20,  10,  10,
     5,   5,  10,  25,  25,  10,   5,   5,
     0,   0,   0,  20,  20,   0,   0,   0,
     5,  -5, -10,   0,   0, -10,  -5,   5,
     5,  10,  10, -20, -20,  10,  10,   5,
     0,   0,   0,   0,   0,   0,   0,   0,
]

KNIGHT_TABLE = [
    -50, -40, -30, -30, -30, -30, -40, -50,
    -40, -20,   0,   0,   0,   0, -20, -40,
    -30,   0,  10,  15,  15,  10,   0, -30,
    -30,   5,  15,  20,  20,  15,   5, -30,
    -30,   0,  15,  20,  20,  15,   0, -30,
    -30,   5,  10,  15,  15,  10,   5, -30,
    -40, -20,   0,   5,   5,   0, -20, -40,
    -50, -40, -30, -30, -30, -30, -40, -50,
]

BISHOP_TABLE = [
    -20, -10, -10, -10, -10, -10, -10, -20,
    -10,   0,   0,   0,   0,   0,   0, -10,
    -10,   0,   5,  10,  10,   5,   0, -10,
    -10,   5,   5,  10,  10,   5,   5, -10,
    -10,   0,  10,  10,  10,  10,   0, -10,
    -10,  10,  10,  10,  10,  10,  10, -10,
    -10,   5,   0,   0,   0,   0,   5, -10,
    -20, -10, -10, -10, -10, -10, -10, -20,
]

ROOK_TABLE = [
     0,   0,   0,   0,   0,   0,   0,   0,
     5,  10,  10,  10,  10,  10,  10,   5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
    -5,   0,   0,   0,   0,   0,   0,  -5,
     0,   0,   0,   5,   5,   0,   0,   0,
]

QUEEN_TABLE = [
    -20, -10, -10,  -5,  -5, -10, -10, -20,
    -10,   0,   0,   0,   0,   0,   0, -10,
    -10,   0,   5,   5,   5,   5,   0, -10,
     -5,   0,   5,   5,   5,   5,   0,  -5,
      0,   0,   5,   5,   5,   5,   0,  -5,
    -10,   5,   5,   5,   5,   5,   0, -10,
    -10,   0,   5,   0,   0,   0,   0, -10,
    -20, -10, -10,  -5,  -5, -10, -10, -20,
]

# Në mesloje mbreti duhet të rrijë i fshehur pas ushtarëve.
KING_MIDDLEGAME_TABLE = [
    -30, -40, -40, -50, -50, -40, -40, -30,
    -30, -40, -40, -50, -50, -40, -40, -30,
    -30, -40, -40, -50, -50, -40, -40, -30,
    -30, -40, -40, -50, -50, -40, -40, -30,
    -20, -30, -30, -40, -40, -30, -30, -20,
    -10, -20, -20, -20, -20, -20, -20, -10,
     20,  20,   0,   0,   0,   0,  20,  20,
     20,  30,  10,   0,   0,  10,  30,  20,
]

# Në fundlojë mbreti bëhet figurë aktive dhe duhet të shkojë në qendër.
KING_ENDGAME_TABLE = [
    -50, -40, -30, -20, -20, -30, -40, -50,
    -30, -20, -10,   0,   0, -10, -20, -30,
    -30, -10,  20,  30,  30,  20, -10, -30,
    -30, -10,  30,  40,  40,  30, -10, -30,
    -30, -10,  30,  40,  40,  30, -10, -30,
    -30, -10,  20,  30,  30,  20, -10, -30,
    -30, -30,   0,   0,   0,   0, -30, -30,
    -50, -30, -30, -30, -30, -30, -30, -50,
]

PIECE_TABLES = {
    chess.PAWN: PAWN_TABLE,
    chess.KNIGHT: KNIGHT_TABLE,
    chess.BISHOP: BISHOP_TABLE,
    chess.ROOK: ROOK_TABLE,
    chess.QUEEN: QUEEN_TABLE,
}

# ---------------------------------------------------------------------------
# Peshat e termave të tjerë (në centipawn)
# ---------------------------------------------------------------------------
PAWN_SHIELD_BONUS = 10          # për çdo ushtar që mbron mbretin (vetëm në mesloje)
KING_ZONE_ATTACK_PENALTY = 10   # për çdo kuti rreth mbretit të sulmuar nga kundërshtari
MOBILITY_WEIGHT = 2             # për çdo kuti ku mund të lëvizë një figurë
TEMPO_BONUS = 10                # për lojtarin që është në radhë
DOUBLED_PAWN_PENALTY = 15
ISOLATED_PAWN_PENALTY = 15
PASSED_PAWN_BONUS = [0, 10, 15, 25, 40, 60, 90, 0]  # sipas rangut të avancuar (0..7)


# ---------------------------------------------------------------------------
# Funksione ndihmëse
# ---------------------------------------------------------------------------
def table_index(square: int, color: chess.Color) -> int:
    """Kthen indeksin në tabelë: tabelat janë shkruar për të Bardhin
    (rangu 8 lart), prandaj për të Bardhin pasqyrojmë rangun."""
    return chess.square_mirror(square) if color == chess.WHITE else square


def relative_rank(square: int, color: chess.Color) -> int:
    """Rangu 0..7 i parë nga ana e lojtarit (0 = rangu i tij i parë)."""
    rank = chess.square_rank(square)
    return rank if color == chess.WHITE else 7 - rank


def is_endgame(board: chess.Board) -> bool:
    """Fundlojë: s'ka mbretëresha, ose secila anë me mbretëresha
    ka të shumtën një figurë të lehtë (kalë/oficer) dhe asnjë top."""
    for color in chess.COLORS:
        if board.pieces(chess.QUEEN, color):
            minors = len(board.pieces(chess.KNIGHT, color)) + len(board.pieces(chess.BISHOP, color))
            if board.pieces(chess.ROOK, color) or minors > 1:
                return False
    return True


# ---------------------------------------------------------------------------
# Termat e vlerësimit: secili kthen (vlera e Bardhë - vlera e Zezë)
# ---------------------------------------------------------------------------
def material_score(board: chess.Board) -> int:
    """1. Vlera materiale e figurave."""
    score = 0
    for piece_type, value in PIECE_VALUES.items():
        score += value * len(board.pieces(piece_type, chess.WHITE))
        score -= value * len(board.pieces(piece_type, chess.BLACK))
    return score


def piece_square_score(board: chess.Board) -> int:
    """2. Pozicioni i figurave në tabelë (Piece-Square Tables)."""
    king_table = KING_ENDGAME_TABLE if is_endgame(board) else KING_MIDDLEGAME_TABLE
    score = 0
    for square, piece in board.piece_map().items():
        table = king_table if piece.piece_type == chess.KING else PIECE_TABLES[piece.piece_type]
        value = table[table_index(square, piece.color)]
        score += value if piece.color == chess.WHITE else -value
    return score


def king_safety_for(board: chess.Board, color: chess.Color) -> int:
    """Siguria e mbretit të një ngjyre:
    + mburoja e ushtarëve para mbretit (vetëm në mesloje: në fundlojë mbreti
      duhet të dalë në qendër, siç e shpërblen KING_ENDGAME_TABLE)
    - kutitë rreth mbretit që i sulmon kundërshtari"""
    king = board.king(color)
    if king is None:
        return 0

    score = 0
    king_file = chess.square_file(king)
    king_rank = chess.square_rank(king)
    forward = 1 if color == chess.WHITE else -1

    # Mburoja: ushtarët e vet 1-2 rreshta para mbretit, në kolonat fqinje.
    if not is_endgame(board):
        for file in range(max(0, king_file - 1), min(7, king_file + 1) + 1):
            for step in (1, 2):
                rank = king_rank + forward * step
                if 0 <= rank <= 7 and board.piece_at(chess.square(file, rank)) == chess.Piece(chess.PAWN, color):
                    score += PAWN_SHIELD_BONUS

    # Zona e mbretit: kutitë fqinje të sulmuara nga kundërshtari.
    for square in chess.SquareSet(chess.BB_KING_ATTACKS[king]):
        if board.is_attacked_by(not color, square):
            score -= KING_ZONE_ATTACK_PENALTY

    return score


def king_safety_score(board: chess.Board) -> int:
    """3. Siguria e mbretit."""
    return king_safety_for(board, chess.WHITE) - king_safety_for(board, chess.BLACK)


def positional_for(board: chess.Board, color: chess.Color) -> int:
    """Avantazhi pozicional i një ngjyre: lëvizshmëria e figurave
    dhe struktura e ushtarëve (të dyfishtë, të izoluar, të kaluar)."""
    score = 0

    # Lëvizshmëria: kutitë ku mund të shkojë çdo figurë (përveç ushtarëve dhe mbretit).
    # Një figurë e lidhur (pinned) te mbreti mund të lëvizë vetëm përgjatë vijës së lidhjes.
    own_pieces = board.occupied_co[color]
    for piece_type in (chess.KNIGHT, chess.BISHOP, chess.ROOK, chess.QUEEN):
        for square in board.pieces(piece_type, color):
            reachable = board.attacks_mask(square) & ~own_pieces & board.pin_mask(color, square)
            score += MOBILITY_WEIGHT * chess.popcount(reachable)

    # Struktura e ushtarëve.
    own_pawns = board.pieces(chess.PAWN, color)
    enemy_pawns = board.pieces(chess.PAWN, not color)
    for square in own_pawns:
        file = chess.square_file(square)
        neighbour_files = [f for f in (file - 1, file + 1) if 0 <= f <= 7]

        same_file = own_pawns & chess.SquareSet(chess.BB_FILES[file])
        if len(same_file) > 1:
            score -= DOUBLED_PAWN_PENALTY

        if not any(own_pawns & chess.SquareSet(chess.BB_FILES[f]) for f in neighbour_files):
            score -= ISOLATED_PAWN_PENALTY

        if is_passed_pawn(square, color, enemy_pawns):
            score += PASSED_PAWN_BONUS[relative_rank(square, color)]

    return score


def is_passed_pawn(square: int, color: chess.Color, enemy_pawns: chess.SquareSet) -> bool:
    """Ushtar i kaluar: asnjë ushtar kundërshtar përpara tij
    në kolonën e vet ose në kolonat fqinje."""
    file = chess.square_file(square)
    my_rank = relative_rank(square, color)
    for enemy in enemy_pawns:
        if abs(chess.square_file(enemy) - file) <= 1 and relative_rank(enemy, color) > my_rank:
            return False
    return True


def positional_score(board: chess.Board) -> int:
    """4. Avantazhi pozicional i secilit lojtar, plus një bonus i vogël
    (tempo) për lojtarin që është në radhë."""
    tempo = TEMPO_BONUS if board.turn == chess.WHITE else -TEMPO_BONUS
    return positional_for(board, chess.WHITE) - positional_for(board, chess.BLACK) + tempo


# ---------------------------------------------------------------------------
# Funksioni kryesor
# ---------------------------------------------------------------------------
def evaluate(board: chess.Board) -> int:
    """Vlerësimi statik i pozicionit (nga ana e të Bardhit)."""
    return (material_score(board)
            + piece_square_score(board)
            + king_safety_score(board)
            + positional_score(board))


def evaluation_breakdown(board: chess.Board) -> dict:
    """Të njëjtat terma si evaluate(), të ndarë, për raportim."""
    parts = {
        "Materiali": material_score(board),
        "Pozicioni i figurave (PST)": piece_square_score(board),
        "Siguria e mbretit": king_safety_score(board),
        "Avantazhi pozicional": positional_score(board),
    }
    parts["TOTALI"] = sum(parts.values())
    return parts
