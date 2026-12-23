# Rezultatet reale të ekzekutimit

Vlerësimi është në centipawn (100 = një ushtar) nga ana e të Bardhit: pozitiv = avantazh i Bardhë, negativ = avantazh i Zi.

**Matja e kohës:** çdo kohë është **mediana** e të paktën 3 ekzekutimeve (kërkimet e shpejta përsëriten më shumë herë, derisa koha totale të arrijë 0.5 s, dhe ekzekutimi i tyre i parë është vetëm ngrohje që nuk numërohet). Gjatë matjes garbage collector-i i Python-it është i çaktivizuar. Kolona *min–max* tregon luhatjen mes matjeve. Nyjet, lëvizjet dhe vlerat janë identike në çdo përsëritje.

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

### Vlerësimi statik i pozicionit fillestar

| Termi i vlerësimit | Vlera (centipawn) |
|:--|--:|
| Materiali | +0 |
| Pozicioni i figurave (PST) | +25 |
| Siguria e mbretit | +10 |
| Avantazhi pozicional | -31 |
| **TOTALI** | +4 |

### Rezultati përfundimtar (thellësia 4)

| Rezultati | Vlera |
|:--|:--|
| **Best Move** | Qxd5 |
| **Evaluation Score** | +1001 |
| **Principal Variation** | 1. Qxd5 f5 2. Kf3 Kf6 |
| **Nodes Explored** (MiniMax / Alpha-Beta) | 109,986 / 523 |
| **Execution Time** (MiniMax / Alpha-Beta) | 13,172.1 ms / 46.3 ms |

### Tabela e krahasimit

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation | Koha min–max (ms) | Matje |
|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|------------------:|------:|
| **1** | MiniMax | 9 | 1.3 | Qxd5 | +965 | 1. Qxd5 | 1.0–1.3 | 25 |
| **1** | Alpha-Beta | 9 | 1.0 | Qxd5 | +965 | 1. Qxd5 | 1.0–1.3 | 25 |
| **2** | MiniMax | 214 | 25.3 | Qxd5 | +975 | 1. Qxd5 Kh7 | 24.8–31.1 | 20 |
| **2** | Alpha-Beta | 25 | 2.4 | Qxd5 | +975 | 1. Qxd5 Kh7 | 2.4–2.9 | 25 |
| **3** | MiniMax | 4,547 | 550.0 | Qxd5 | +1045 | 1. Qxd5 f6 2. Kf3 | 531.7–569.6 | 3 |
| **3** | Alpha-Beta | 151 | 15.5 | Qxd5 | +1045 | 1. Qxd5 f6 2. Kf3 | 15.3–18.8 | 25 |
| **4** | MiniMax | 109,986 | 13,172.1 | Qxd5 | +1001 | 1. Qxd5 f5 2. Kf3 Kf6 | 13,091.6–13,559.1 | 3 |
| **4** | Alpha-Beta | 523 | 46.3 | Qxd5 | +1001 | 1. Qxd5 f5 2. Kf3 Kf6 | 45.7–50.8 | 11 |

### Përmirësimi nga Alpha-Beta Pruning

| Search Depth | Nyje të kursyera | Reduktimi i nyjeve | Përshpejtimi (herë) |
|:------------:|-----------------:|-------------------:|--------------------:|
| **1** | 0 | 0.0% | 1.2× |
| **2** | 189 | 88.3% | 10.4× |
| **3** | 4,396 | 96.7% | 35.5× |
| **4** | 109,463 | 99.5% | 284.3× |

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

### Vlerësimi statik i pozicionit fillestar

| Termi i vlerësimit | Vlera (centipawn) |
|:--|--:|
| Materiali | +0 |
| Pozicioni i figurave (PST) | +25 |
| Siguria e mbretit | +10 |
| Avantazhi pozicional | -51 |
| **TOTALI** | -16 |

### Rezultati përfundimtar (thellësia 4)

| Rezultati | Vlera |
|:--|:--|
| **Best Move** | Qxd4 |
| **Evaluation Score** | -89 |
| **Principal Variation** | 1... Qxd4 2. Kg1 Qa1+ 3. Kh2 |
| **Nodes Explored** (MiniMax / Alpha-Beta) | 289,748 / 2,860 |
| **Execution Time** (MiniMax / Alpha-Beta) | 35,577.0 ms / 292.5 ms |

### Tabela e krahasimit

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation | Koha min–max (ms) | Matje |
|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|------------------:|------:|
| **1** | MiniMax | 29 | 3.6 | Qxf3+ | -947 | 1... Qxf3+ | 3.5–4.4 | 25 |
| **1** | Alpha-Beta | 29 | 3.6 | Qxf3+ | -947 | 1... Qxf3+ | 3.5–4.4 | 25 |
| **2** | MiniMax | 508 | 62.1 | Qg5+ | +19 | 1... Qg5+ 2. Kf1 | 61.6–63.6 | 9 |
| **2** | Alpha-Beta | 90 | 9.2 | Qg5+ | +19 | 1... Qg5+ 2. Kf1 | 8.9–9.7 | 25 |
| **3** | MiniMax | 12,720 | 1,545.6 | Qxd4 | -197 | 1... Qxd4 2. Kg3 Qxf2+ | 1,530.8–1,555.2 | 3 |
| **3** | Alpha-Beta | 646 | 72.7 | Qxd4 | -197 | 1... Qxd4 2. Kg3 Qxf2+ | 72.0–73.5 | 7 |
| **4** | MiniMax | 289,748 | 35,577.0 | Qxd4 | -89 | 1... Qxd4 2. Kg1 Qa1+ 3. Kh2 | 34,926.2–35,674.8 | 3 |
| **4** | Alpha-Beta | 2,860 | 292.5 | Qxd4 | -89 | 1... Qxd4 2. Kg1 Qa1+ 3. Kh2 | 284.5–295.0 | 3 |

### Përmirësimi nga Alpha-Beta Pruning

| Search Depth | Nyje të kursyera | Reduktimi i nyjeve | Përshpejtimi (herë) |
|:------------:|-----------------:|-------------------:|--------------------:|
| **1** | 0 | 0.0% | 1.0× |
| **2** | 418 | 82.3% | 6.7× |
| **3** | 12,074 | 94.9% | 21.3× |
| **4** | 286,888 | 99.0% | 121.6× |

## Grafiku

![Krahasimi i performancës](grafiku_performances.png)
