"""
Detyra 3 - MiniMax dhe Alpha-Beta Pruning në shah.

Ekzekuton të dy algoritmet për të dy skenarët (White to Move, Black to Move)
në thellësitë 1..N, verifikon që japin të njëjtin rezultat dhe ruan:
  - rezultatet.md            -> tabelat e plota me rezultatet reale
  - grafiku_performances.png -> krahasimi grafik (nyjet dhe koha)

Përdorimi:  python main.py            (thellësia maksimale 4)
            python main.py --depth 3  (më shpejt)
"""

import argparse
import sys
from pathlib import Path

import chess
import matplotlib
matplotlib.use("Agg")  # ruan grafikun në skedar pa hapur dritare
import matplotlib.pyplot as plt

from evaluation import evaluation_breakdown
from search import MATE_SCORE, search

START_FEN = "8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1"
SCENARIOS = {
    "White to Move": START_FEN,
    "Black to Move": START_FEN.replace(" w ", " b "),
}
ALGORITHMS = ["MiniMax", "Alpha-Beta"]
COLORS = {"MiniMax": "#257de0", "Alpha-Beta": "#f47230"}
OUTPUT_DIR = Path(__file__).parent  # skedarët ruhen pranë main.py


# ---------------------------------------------------------------------------
# Formatimi
# ---------------------------------------------------------------------------
def format_score(score: int) -> str:
    """Vlerësimi në centipawn, ose 'Mat në N' nëse gjendet mat."""
    if abs(score) >= MATE_SCORE - 100:
        moves_to_mate = (MATE_SCORE - abs(score) + 1) // 2
        return f"{'+' if score > 0 else '-'}Mat në {moves_to_mate}"
    return f"{score:+d}"


def format_move(board: chess.Board, move) -> str:
    """Lëvizja në notacion standard (SAN), p.sh. 'Qxd5'."""
    return board.san(move) if move else "-"


def format_pv(board: chess.Board, pv: list) -> str:
    """Variacioni kryesor në SAN, p.sh. '1. Qxd5 f6 2. Kf3'."""
    return board.variation_san(pv) if pv else "-"


def board_diagram(board: chess.Board) -> str:
    """Tabela e shahut në të njëjtin format si në detyrë."""
    files = "    a   b   c   d   e   f   g   h"
    border = "  +" + "---+" * 8
    lines = [files, border]
    for rank in range(7, -1, -1):
        cells = []
        for file in range(8):
            piece = board.piece_at(chess.square(file, rank))
            cells.append(piece.symbol() if piece else " ")
        lines.append(f"{rank + 1} | " + " | ".join(cells) + f" | {rank + 1}")
        lines.append(border)
    lines.append(files)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Eksperimentet
# ---------------------------------------------------------------------------
def run_scenario(name: str, fen: str, max_depth: int) -> list:
    board = chess.Board(fen)
    print("=" * 100)
    print(f"  {name}    FEN: {fen}")
    print("=" * 100)
    print(board_diagram(board))
    print("\nVlerësimi statik i pozicionit fillestar:")
    for part, value in evaluation_breakdown(board).items():
        print(f"  {part:<28} {value:+d}")
    print()

    header = f"{'Depth':>5} | {'Algorithm':<10} | {'Nodes':>10} | {'Time (ms)':>11} | {'Best':<6} | {'Score':>9} | PV"
    print(header)
    print("-" * len(header))

    results = []
    for depth in range(1, max_depth + 1):
        pair = {}
        for algorithm in ALGORITHMS:
            result = search(board, depth, algorithm)
            pair[algorithm] = result
            results.append(result)
            print(f"{depth:>5} | {algorithm:<10} | {result.nodes:>10,} | {result.time_ms:>11.1f} | "
                  f"{format_move(board, result.best_move):<6} | {format_score(result.score):>9} | "
                  f"{format_pv(board, result.principal_variation)}")

        # Alpha-Beta duhet të ruajë rezultatin optimal të MiniMax.
        # Kontroll i qartë (jo assert), që të mos çaktivizohet me "python -O".
        mm, ab = pair["MiniMax"], pair["Alpha-Beta"]
        if mm.score != ab.score:
            raise RuntimeError(f"Vlerat ndryshojnë në thellësinë {depth}")
        if mm.best_move != ab.best_move:
            raise RuntimeError(f"Lëvizjet ndryshojnë në thellësinë {depth}")
        if mm.principal_variation != ab.principal_variation:
            raise RuntimeError(f"PV ndryshon në thellësinë {depth}")
    print("\n[OK] Në çdo thellësi MiniMax dhe Alpha-Beta dhanë të njëjtën vlerë, lëvizje dhe PV.\n")
    return results


def split_by_algorithm(results: list) -> tuple:
    """Ndan rezultatet në dy lista të renditura sipas thellësisë: (MiniMax, Alpha-Beta)."""
    minimax = [r for r in results if r.algorithm == "MiniMax"]
    alphabeta = [r for r in results if r.algorithm == "Alpha-Beta"]
    return minimax, alphabeta


# ---------------------------------------------------------------------------
# Raporti (Markdown)
# ---------------------------------------------------------------------------
def write_report(all_results: dict, path: Path) -> None:
    lines = ["# Rezultatet reale të ekzekutimit", "",
             "Vlerësimi është në centipawn (100 = një ushtar) nga ana e të Bardhit: "
             "pozitiv = avantazh i Bardhë, negativ = avantazh i Zi.", ""]

    for name, results in all_results.items():
        board = chess.Board(SCENARIOS[name])
        minimax, alphabeta = split_by_algorithm(results)
        mm_last, ab_last = minimax[-1], alphabeta[-1]

        lines += [f"## {name}", "", f"FEN: `{SCENARIOS[name]}`", "",
                  "```text", board_diagram(board), "```", ""]

        lines += [f"### Rezultati përfundimtar (thellësia {ab_last.depth})", "",
                  "| Rezultati | Vlera |", "|:--|:--|",
                  f"| **Best Move** | {format_move(board, ab_last.best_move)} |",
                  f"| **Evaluation Score** | {format_score(ab_last.score)} |",
                  f"| **Principal Variation** | {format_pv(board, ab_last.principal_variation)} |",
                  f"| **Nodes Explored** (MiniMax / Alpha-Beta) | {mm_last.nodes:,} / {ab_last.nodes:,} |",
                  f"| **Execution Time** (MiniMax / Alpha-Beta) | {mm_last.time_ms:.1f} ms / {ab_last.time_ms:.1f} ms |",
                  ""]

        lines += ["### Tabela e krahasimit", "",
                  "| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |",
                  "|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|"]
        for r in results:
            lines.append(f"| **{r.depth}** | {r.algorithm} | {r.nodes:,} | {r.time_ms:.1f} | "
                         f"{format_move(board, r.best_move)} | {format_score(r.score)} | "
                         f"{format_pv(board, r.principal_variation)} |")
        lines.append("")

        lines += ["### Përmirësimi nga Alpha-Beta Pruning", "",
                  "| Search Depth | Nyje të kursyera | Reduktimi i nyjeve | Përshpejtimi (herë) |",
                  "|:------------:|-----------------:|-------------------:|--------------------:|"]
        for mm, ab in zip(minimax, alphabeta):
            saved = mm.nodes - ab.nodes
            lines.append(f"| **{mm.depth}** | {saved:,} | {100 * saved / mm.nodes:.1f}% | "
                         f"{mm.time_ms / ab.time_ms:.1f}× |")
        lines.append("")

    lines += ["## Grafiku", "", "![Krahasimi i performancës](grafiku_performances.png)", ""]

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ---------------------------------------------------------------------------
# Grafiku
# ---------------------------------------------------------------------------
def plot_results(all_results: dict, path: Path) -> None:
    metrics = [("nodes", "Nodes Explored"), ("time_ms", "Execution Time (ms)")]
    fig, axes = plt.subplots(len(all_results), len(metrics), figsize=(12, 9), squeeze=False)

    for row, (name, results) in enumerate(all_results.items()):
        for col, (attribute, label) in enumerate(metrics):
            ax = axes[row][col]
            for algorithm, data in zip(ALGORITHMS, split_by_algorithm(results)):
                depths = [r.depth for r in data]
                values = [getattr(r, attribute) for r in data]
                ax.plot(depths, values, marker="o", markersize=8, linewidth=2,
                        color=COLORS[algorithm], label=algorithm)
                unit = "" if attribute == "nodes" else " ms"
                ax.annotate(f"{values[-1]:,.0f}{unit}", (depths[-1], values[-1]),
                            textcoords="offset points", xytext=(8, 0), va="center",
                            fontsize=9, color="#191919")
            ax.set_yscale("log")
            ax.set_xticks(depths)
            ax.set_xlim(0.7, depths[-1] + 0.8)
            ax.set_xlabel("Search Depth")
            ax.set_ylabel(f"{label} - shkallë logaritmike")
            ax.set_title(f"{name}: {label}", color="#191919")
            ax.grid(True, which="major", color="#e5e5e5", linewidth=0.8)
            ax.spines[["top", "right"]].set_visible(False)
            ax.legend(frameon=False)

    fig.suptitle("MiniMax kundrejt Alpha-Beta Pruning", fontsize=14, color="#191919")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
def main() -> None:
    # Që shkronjat ë/ç të shfaqen pa gabim në çdo terminal Windows.
    sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="MiniMax dhe Alpha-Beta në shah")
    parser.add_argument("--depth", type=int, default=4, help="thellësia maksimale e kërkimit (default 4)")
    args = parser.parse_args()
    if args.depth < 1:
        parser.error("--depth duhet të jetë të paktën 1")

    all_results = {name: run_scenario(name, fen, args.depth) for name, fen in SCENARIOS.items()}

    write_report(all_results, OUTPUT_DIR / "rezultatet.md")
    plot_results(all_results, OUTPUT_DIR / "grafiku_performances.png")
    print("U ruajtën: rezultatet.md, grafiku_performances.png")


if __name__ == "__main__":
    main()
