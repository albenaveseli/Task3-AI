"""
Detyra 3 - MiniMax dhe Alpha-Beta Pruning në shah.

Ekzekuton të dy algoritmet për të dy skenarët (White to Move, Black to Move)
në thellësitë 1..N, verifikon që japin të njëjtin rezultat dhe ruan:
  - rezultatet.md            -> tabelat e plota me rezultatet reale
  - grafiku_performances.png -> krahasimi grafik (nyjet dhe koha)
  - README.md                -> seksioni i rezultateve përditësohet automatikisht

Çdo kohë është mediana e disa ekzekutimeve (shih search.benchmark).

Përdorimi:  python main.py                 (thellësia maksimale 4, rreth 3 minuta)
            python main.py --depth 3       (më shpejt)
            python main.py --repeat 1      (një matje për test, më shpejt por me më shumë zhurmë)
"""

import argparse
import re
import sys
from pathlib import Path

import chess
import matplotlib
matplotlib.use("Agg")  # ruan grafikun në skedar pa hapur dritare
import matplotlib.pyplot as plt

from evaluation import evaluation_breakdown
from search import ALGORITHMS, MATE_SCORE, benchmark

START_FEN = "8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1"
SCENARIOS = {
    "White to Move": START_FEN,
    "Black to Move": START_FEN.replace(" w ", " b "),
}
COLORS = {"MiniMax": "#257de0", "Alpha-Beta": "#f47230"}
OUTPUT_DIR = Path(__file__).parent  # skedarët ruhen pranë main.py
README_START = "<!-- REZULTATET:START -->"
README_END = "<!-- REZULTATET:END -->"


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


def format_ms(value: float) -> str:
    return f"{value:,.1f}"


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
# Kushtet e matjes
# ---------------------------------------------------------------------------
def stabilize_timing() -> None:
    """Në Windows 11 proceset në sfond mund të ngadalësohen nga sistemi
    ("Efficiency mode" / EcoQoS), dhe kjo i prish matjet e kohës. Këtu ky
    kufizim çaktivizohet për këtë proces dhe prioriteti ngrihet pak.
    Në sisteme të tjera, ose nëse nuk lejohet, nuk bëhet asgjë."""
    if sys.platform != "win32":
        return
    try:
        import ctypes
        from ctypes import wintypes

        class PowerThrottlingState(ctypes.Structure):
            _fields_ = [("Version", wintypes.ULONG),
                        ("ControlMask", wintypes.ULONG),
                        ("StateMask", wintypes.ULONG)]

        kernel32 = ctypes.windll.kernel32
        process = kernel32.GetCurrentProcess()
        kernel32.SetPriorityClass(process, 0x8000)  # ABOVE_NORMAL_PRIORITY_CLASS
        # ProcessPowerThrottling = 4; EXECUTION_SPEED (0x1) i kontrolluar dhe i çaktivizuar.
        state = PowerThrottlingState(1, 0x1, 0x0)
        kernel32.SetProcessInformation(process, 4, ctypes.byref(state), ctypes.sizeof(state))
    except (AttributeError, OSError):
        pass


# ---------------------------------------------------------------------------
# Eksperimentet
# ---------------------------------------------------------------------------
def run_scenario(name: str, fen: str, max_depth: int, repeats: int) -> list:
    board = chess.Board(fen)
    print("=" * 100)
    print(f"  {name}    FEN: {fen}")
    print("=" * 100)
    print(board_diagram(board))
    print("\nVlerësimi statik i pozicionit fillestar:")
    for part, value in evaluation_breakdown(board).items():
        print(f"  {part:<28} {value:+d}")
    print()

    header = (f"{'Depth':>5} | {'Algorithm':<10} | {'Nodes':>10} | {'Median ms':>11} | "
              f"{'Runs':>4} | {'Best':<6} | {'Score':>9} | PV")
    print(header)
    print("-" * len(header))

    results = []
    for depth in range(1, max_depth + 1):
        pair = {}
        for algorithm in ALGORITHMS:
            result = benchmark(board, depth, algorithm, repeats=repeats)
            pair[algorithm] = result
            results.append(result)
            print(f"{depth:>5} | {algorithm:<10} | {result.nodes:>10,} | {result.time_ms:>11.1f} | "
                  f"{len(result.time_runs):>4} | {format_move(board, result.best_move):<6} | "
                  f"{format_score(result.score):>9} | {format_pv(board, result.principal_variation)}",
                  flush=True)

        # Alpha-Beta duhet të ruajë rezultatin optimal të MiniMax.
        # Kontroll i qartë (jo assert), që të mos çaktivizohet me "python -O".
        mm, ab = pair["MiniMax"], pair["Alpha-Beta"]
        if mm.score != ab.score:
            raise RuntimeError(f"Vlerat ndryshojnë në thellësinë {depth}")
        if mm.best_move != ab.best_move:
            raise RuntimeError(f"Lëvizjet ndryshojnë në thellësinë {depth}")
        if mm.principal_variation != ab.principal_variation:
            raise RuntimeError(f"PV ndryshon në thellësinë {depth}")
        if ab.nodes > mm.nodes:
            raise RuntimeError(f"Alpha-Beta vizitoi më shumë nyje në thellësinë {depth}")
    print("\n[OK] Në çdo thellësi MiniMax dhe Alpha-Beta dhanë të njëjtën vlerë, lëvizje dhe PV.\n")
    return results


def split_by_algorithm(results: list) -> tuple:
    """Ndan rezultatet në dy lista të renditura sipas thellësisë: (MiniMax, Alpha-Beta)."""
    minimax = [r for r in results if r.algorithm == "MiniMax"]
    alphabeta = [r for r in results if r.algorithm == "Alpha-Beta"]
    return minimax, alphabeta


# ---------------------------------------------------------------------------
# Tabelat (Markdown)
# ---------------------------------------------------------------------------
def comparison_table(board: chess.Board, results: list, with_spread: bool) -> list:
    """Tabela e krahasimit, në formatin e kërkuar nga detyra."""
    header = ("| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move "
              "| Evaluation Score | Principal Variation |")
    align = "|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|"
    if with_spread:
        header += " Koha min–max (ms) | Matje |"
        align += "------------------:|------:|"
    lines = [header, align]
    for r in results:
        row = (f"| **{r.depth}** | {r.algorithm} | {r.nodes:,} | {format_ms(r.time_ms)} | "
               f"{format_move(board, r.best_move)} | {format_score(r.score)} | "
               f"{format_pv(board, r.principal_variation)} |")
        if with_spread:
            row += f" {format_ms(r.time_min_ms)}–{format_ms(r.time_max_ms)} | {len(r.time_runs)} |"
        lines.append(row)
    return lines


def improvement_rows(results: list) -> list:
    """(thellësia, nyje të kursyera, reduktimi %, përshpejtimi) për çdo thellësi."""
    rows = []
    for mm, ab in zip(*split_by_algorithm(results)):
        saved = mm.nodes - ab.nodes
        rows.append((mm.depth, saved, 100 * saved / mm.nodes, mm.time_ms / ab.time_ms))
    return rows


def improvement_table(results: list) -> list:
    lines = ["| Search Depth | Nyje të kursyera | Reduktimi i nyjeve | Përshpejtimi (herë) |",
             "|:------------:|-----------------:|-------------------:|--------------------:|"]
    for depth, saved, reduction, speedup in improvement_rows(results):
        lines.append(f"| **{depth}** | {saved:,} | {reduction:.1f}% | {speedup:.1f}× |")
    return lines


def breakdown_table(board: chess.Board) -> list:
    lines = ["| Termi i vlerësimit | Vlera (centipawn) |", "|:--|--:|"]
    for part, value in evaluation_breakdown(board).items():
        label = f"**{part}**" if part == "TOTALI" else part
        lines.append(f"| {label} | {value:+d} |")
    return lines


def write_report(fixed: dict, repeats: int, path: Path) -> None:
    lines = ["# Rezultatet reale të ekzekutimit", "",
             "Vlerësimi është në centipawn (100 = një ushtar) nga ana e të Bardhit: "
             "pozitiv = avantazh i Bardhë, negativ = avantazh i Zi.", "",
             f"**Matja e kohës:** çdo kohë është **mediana** e të paktën {repeats} ekzekutimeve "
             "(kërkimet e shpejta përsëriten më shumë herë, derisa koha totale të arrijë 0.5 s, "
             "dhe ekzekutimi i tyre i parë është vetëm ngrohje që nuk numërohet). "
             "Gjatë matjes garbage collector-i i Python-it është i çaktivizuar. "
             "Kolona *min–max* tregon luhatjen mes matjeve. Nyjet, lëvizjet dhe vlerat janë "
             "identike në çdo përsëritje.", ""]

    for name, results in fixed.items():
        board = chess.Board(SCENARIOS[name])
        minimax, alphabeta = split_by_algorithm(results)
        mm_last, ab_last = minimax[-1], alphabeta[-1]

        lines += [f"## {name}", "", f"FEN: `{SCENARIOS[name]}`", "",
                  "```text", board_diagram(board), "```", ""]

        lines += ["### Vlerësimi statik i pozicionit fillestar", ""] + breakdown_table(board) + [""]

        lines += [f"### Rezultati përfundimtar (thellësia {ab_last.depth})", "",
                  "| Rezultati | Vlera |", "|:--|:--|",
                  f"| **Best Move** | {format_move(board, ab_last.best_move)} |",
                  f"| **Evaluation Score** | {format_score(ab_last.score)} |",
                  f"| **Principal Variation** | {format_pv(board, ab_last.principal_variation)} |",
                  f"| **Nodes Explored** (MiniMax / Alpha-Beta) | {mm_last.nodes:,} / {ab_last.nodes:,} |",
                  f"| **Execution Time** (MiniMax / Alpha-Beta) | "
                  f"{format_ms(mm_last.time_ms)} ms / {format_ms(ab_last.time_ms)} ms |",
                  ""]

        lines += ["### Tabela e krahasimit", ""] + comparison_table(board, results, with_spread=True) + [""]
        lines += ["### Përmirësimi nga Alpha-Beta Pruning", ""] + improvement_table(results) + [""]

    lines += ["## Grafiku", "", "![Krahasimi i performancës](grafiku_performances.png)", ""]

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def update_readme(fixed: dict, repeats: int, path: Path) -> bool:
    """Zëvendëson seksionin mes shënuesve REZULTATET:START/END në README.md,
    që tabelat në README të jenë gjithmonë të njëjta me ekzekutimin e fundit."""
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8")
    if README_START not in text or README_END not in text:
        return False

    lines = [README_START, "",
             f"> Tabelat më poshtë gjenerohen automatikisht nga `python main.py`. Çdo kohë është "
             f"**mediana** e të paktën {repeats} ekzekutimeve. Luhatja min–max e çdo matjeje "
             "është në [`rezultatet.md`](rezultatet.md).", ""]
    for name, results in fixed.items():
        board = chess.Board(SCENARIOS[name])
        lines += [f"### {name}", "", f"FEN: `{SCENARIOS[name]}`", ""]
        lines += comparison_table(board, results, with_spread=False) + [""]

    lines += ["### Përmirësimi nga Alpha-Beta", "",
              "| Depth | " + " | ".join(f"{n.split()[0]}: reduktimi i nyjeve | {n.split()[0]}: përshpejtimi"
                                        for n in fixed) + " |",
              "|:-:|" + "--:|--:|" * len(fixed)]
    per_scenario = [improvement_rows(results) for results in fixed.values()]
    for rows in zip(*per_scenario):
        cells = " | ".join(f"{reduction:.1f}% | {speedup:.1f}×" for _, _, reduction, speedup in rows)
        lines.append(f"| {rows[0][0]} | {cells} |")
    lines.append("")

    lines += ["![Krahasimi i performancës](grafiku_performances.png)", "", README_END]

    pattern = re.compile(re.escape(README_START) + ".*?" + re.escape(README_END), re.S)
    path.write_text(pattern.sub(lambda _: "\n".join(lines), text), encoding="utf-8")
    return True


# ---------------------------------------------------------------------------
# Grafiku
# ---------------------------------------------------------------------------
def plot_results(fixed: dict, path: Path) -> None:
    columns = 2
    fig, axes = plt.subplots(len(fixed), columns, figsize=(6 * columns, 9), squeeze=False)

    for row, (name, results) in enumerate(fixed.items()):
        # Nyjet dhe koha (shkallë logaritmike); shiritat tregojnë luhatjen min–max të kohës.
        for col, (attribute, label) in enumerate([("nodes", "Nodes Explored"),
                                                  ("time_ms", "Execution Time (ms)")]):
            ax = axes[row][col]
            for algorithm, data in zip(ALGORITHMS, split_by_algorithm(results)):
                depths = [r.depth for r in data]
                values = [getattr(r, attribute) for r in data]
                if attribute == "time_ms":
                    errors = [[r.time_ms - r.time_min_ms for r in data],
                              [r.time_max_ms - r.time_ms for r in data]]
                    ax.errorbar(depths, values, yerr=errors, marker="o", markersize=8, linewidth=2,
                                capsize=4, color=COLORS[algorithm], label=f"{algorithm} (mediana)")
                else:
                    ax.plot(depths, values, marker="o", markersize=8, linewidth=2,
                            color=COLORS[algorithm], label=algorithm)
                unit = "" if attribute == "nodes" else " ms"
                ax.annotate(f"{values[-1]:,.0f}{unit}", (depths[-1], values[-1]),
                            textcoords="offset points", xytext=(8, 0), va="center",
                            fontsize=9, color="#191919")
            ax.set_yscale("log")
            ax.set_ylabel(f"{label} - shkallë logaritmike")
            ax.set_title(f"{name}: {label}", color="#191919")

        for ax in axes[row]:
            depths = [r.depth for r in results if r.algorithm == "MiniMax"]
            ax.set_xticks(depths)
            ax.set_xlim(0.7, depths[-1] + 0.8)
            ax.set_xlabel("Search Depth")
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
    parser.add_argument("--repeat", type=int, default=3,
                        help="sa herë (të paktën) përsëritet çdo kërkim për medianën e kohës (default 3)")
    args = parser.parse_args()
    if args.depth < 1:
        parser.error("--depth duhet të jetë të paktën 1")
    if args.repeat < 1:
        parser.error("--repeat duhet të jetë të paktën 1")
    stabilize_timing()

    fixed = {name: run_scenario(name, fen, args.depth, args.repeat) for name, fen in SCENARIOS.items()}

    write_report(fixed, args.repeat, OUTPUT_DIR / "rezultatet.md")
    plot_results(fixed, OUTPUT_DIR / "grafiku_performances.png")
    saved = ["rezultatet.md", "grafiku_performances.png"]
    if update_readme(fixed, args.repeat, OUTPUT_DIR / "README.md"):
        saved.append("README.md (seksioni i rezultateve)")
    print("U ruajtën: " + ", ".join(saved))


if __name__ == "__main__":
    main()
