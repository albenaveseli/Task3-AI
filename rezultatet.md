# Rezultatet reale të ekzekutimit

Vlerësimi është në centipawn (100 = një ushtar) nga ana e të Bardhit: pozitiv = avantazh i Bardhë, negativ = avantazh i Zi.

## White to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1`

```text
    a   b   c   d   e   f   g   h
  +---+---+---+---+---+---+---+---+
8 |   |   |   |   |   |   |   |   | 8
  +---+---+---+---+---+---+---+---+
7 |   |   |   |   |   | p | k |   | 7
  +---+---+---+---+---+---+---+---+
6 |   |   |   |   |   |   | p |   | 6
  +---+---+---+---+---+---+---+---+
5 |   |   |   | q |   |   |   |   | 5
  +---+---+---+---+---+---+---+---+
4 |   |   |   | P |   |   |   |   | 4
  +---+---+---+---+---+---+---+---+
3 |   |   |   |   |   | Q |   |   | 3
  +---+---+---+---+---+---+---+---+
2 |   |   |   |   |   | P | K |   | 2
  +---+---+---+---+---+---+---+---+
1 |   |   |   |   |   |   |   |   | 1
  +---+---+---+---+---+---+---+---+
    a   b   c   d   e   f   g   h
```

### Rezultati përfundimtar (thellësia 4)

| Rezultati | Vlera |
|:--|:--|
| **Best Move** | Qxd5 |
| **Evaluation Score** | +989 |
| **Principal Variation** | 1. Qxd5 f5 2. Qe6 Kh7 |
| **Nodes Explored** (MiniMax / Alpha-Beta) | 109,986 / 491 |
| **Execution Time** (MiniMax / Alpha-Beta) | 13300.9 ms / 47.5 ms |

### Tabela e krahasimit

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|
| **1** | MiniMax | 9 | 1.3 | Qxd5 | +965 | 1. Qxd5 |
| **1** | Alpha-Beta | 9 | 1.3 | Qxd5 | +965 | 1. Qxd5 |
| **2** | MiniMax | 214 | 31.0 | Qxd5 | +955 | 1. Qxd5 Kg8 |
| **2** | Alpha-Beta | 25 | 4.1 | Qxd5 | +955 | 1. Qxd5 Kg8 |
| **3** | MiniMax | 4,547 | 626.0 | Qxd5 | +1035 | 1. Qxd5 f6 2. Kf3 |
| **3** | Alpha-Beta | 151 | 38.6 | Qxd5 | +1035 | 1. Qxd5 f6 2. Kf3 |
| **4** | MiniMax | 109,986 | 13300.9 | Qxd5 | +989 | 1. Qxd5 f5 2. Qe6 Kh7 |
| **4** | Alpha-Beta | 491 | 47.5 | Qxd5 | +989 | 1. Qxd5 f5 2. Qe6 Kh7 |

### Përmirësimi nga Alpha-Beta Pruning

| Search Depth | Nyje të kursyera | Reduktimi i nyjeve | Përshpejtimi (herë) |
|:------------:|-----------------:|-------------------:|--------------------:|
| **1** | 0 | 0.0% | 1.0× |
| **2** | 189 | 88.3% | 7.6× |
| **3** | 4,396 | 96.7% | 16.2× |
| **4** | 109,495 | 99.6% | 280.0× |

## Black to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1`

```text
    a   b   c   d   e   f   g   h
  +---+---+---+---+---+---+---+---+
8 |   |   |   |   |   |   |   |   | 8
  +---+---+---+---+---+---+---+---+
7 |   |   |   |   |   | p | k |   | 7
  +---+---+---+---+---+---+---+---+
6 |   |   |   |   |   |   | p |   | 6
  +---+---+---+---+---+---+---+---+
5 |   |   |   | q |   |   |   |   | 5
  +---+---+---+---+---+---+---+---+
4 |   |   |   | P |   |   |   |   | 4
  +---+---+---+---+---+---+---+---+
3 |   |   |   |   |   | Q |   |   | 3
  +---+---+---+---+---+---+---+---+
2 |   |   |   |   |   | P | K |   | 2
  +---+---+---+---+---+---+---+---+
1 |   |   |   |   |   |   |   |   | 1
  +---+---+---+---+---+---+---+---+
    a   b   c   d   e   f   g   h
```

### Rezultati përfundimtar (thellësia 4)

| Rezultati | Vlera |
|:--|:--|
| **Best Move** | Qxd4 |
| **Evaluation Score** | -83 |
| **Principal Variation** | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 |
| **Nodes Explored** (MiniMax / Alpha-Beta) | 289,748 / 2,788 |
| **Execution Time** (MiniMax / Alpha-Beta) | 35535.3 ms / 314.8 ms |

### Tabela e krahasimit

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|
| **1** | MiniMax | 29 | 4.3 | Qxf3+ | -967 | 1... Qxf3+ |
| **1** | Alpha-Beta | 29 | 4.5 | Qxf3+ | -967 | 1... Qxf3+ |
| **2** | MiniMax | 508 | 71.3 | Qxd4 | +20 | 1... Qxd4 2. Qxf7+ |
| **2** | Alpha-Beta | 88 | 10.0 | Qxd4 | +20 | 1... Qxd4 2. Qxf7+ |
| **3** | MiniMax | 12,720 | 1567.3 | Qxd4 | -217 | 1... Qxd4 2. Kg3 Qxf2+ |
| **3** | Alpha-Beta | 646 | 84.5 | Qxd4 | -217 | 1... Qxd4 2. Kg3 Qxf2+ |
| **4** | MiniMax | 289,748 | 35535.3 | Qxd4 | -83 | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 |
| **4** | Alpha-Beta | 2,788 | 314.8 | Qxd4 | -83 | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 |

### Përmirësimi nga Alpha-Beta Pruning

| Search Depth | Nyje të kursyera | Reduktimi i nyjeve | Përshpejtimi (herë) |
|:------------:|-----------------:|-------------------:|--------------------:|
| **1** | 0 | 0.0% | 1.0× |
| **2** | 420 | 82.7% | 7.2× |
| **3** | 12,074 | 94.9% | 18.5× |
| **4** | 286,960 | 99.0% | 112.9× |

## Grafiku

![Krahasimi i performancës](grafiku_performances.png)
