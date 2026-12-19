# Detyra 3 – MiniMax me Alpha-Beta Pruning në shah

## Struktura

| Skedari | Përmbajtja |
|:--|:--|
| `evaluation.py` | Funksioni i vlerësimit: materiali, pozicioni i figurave (PST), siguria e mbretit, avantazhi pozicional |
| `search.py` | Algoritmet **MiniMax** dhe **Alpha-Beta Pruning**, numërimi i nyjeve dhe matja e kohës |
| `main.py` | Teston të dy skenarët në thellësitë 1–4, verifikon rezultatet, ruan tabelat dhe grafikun |
| `test_chess_ai.py` | Testet e korrektësisë (vlerësimi, mati, pati, MiniMax = Alpha-Beta) |
| `rezultatet.md` | Tabelat me rezultatet **reale** (krijohet nga `main.py`) |
| `grafiku_performances.png` | Krahasimi grafik (krijohet nga `main.py`) |

## Ekzekutimi

```bash
pip install -r requirements.txt
python main.py            # thellësitë 1..4 (rreth 1 minutë, MiniMax në thellësinë 4 është i ngadaltë)
python main.py --depth 3  # më shpejt
python -m unittest -v     # testet e korrektësisë
```

Biblioteka `chess` përdoret vetëm për rregullat e lojës (lëvizjet e ligjshme, mati, pati).
Algoritmet dhe funksioni i vlerësimit janë shkruar plotësisht në këtë projekt.

## Si funksionon

**Konventa:** i Bardhi është lojtari **MAX**, i Ziu lojtari **MIN**. Vlerësimi jepet gjithmonë
nga ana e të Bardhit, në *centipawn* (100 = një ushtar): pozitiv do të thotë avantazh i Bardhë,
negativ avantazh i Zi. Një **nyje** është çdo pozicion që vizitohet, përfshirë rrënjën.

**Funksioni i vlerësimit** (`evaluation.py`) mbledh katër terma:

1. **Materiali:** P=100, N=320, B=330, R=500, Q=900.
2. **Pozicioni i figurave:** tabela pozicionale (Piece-Square Tables) për çdo lloj figure.
   Mbreti ka tabelë të veçantë për fundlojë, ku shpërblehet mbreti aktiv në qendër.
3. **Siguria e mbretit:** bonus për ushtarët që e mbrojnë mbretin dhe penalitet për çdo kuti
   rreth mbretit që e sulmon kundërshtari.
4. **Avantazhi pozicional:** lëvizshmëria e figurave, si dhe struktura e ushtarëve
   (penalitet për ushtarë të dyfishtë ose të izoluar, bonus për ushtarë të kaluar).

**Gjendjet përfundimtare:** mati vlen ±(100000 − ply), që mati më i shpejtë të preferohet.
Pati dhe materiali i pamjaftueshëm vlejnë 0.

**MiniMax** i eksploron të gjitha lëvizjet deri në thellësinë e dhënë. **Alpha-Beta** mban
kufijtë α (më e mira e garantuar për MAX) dhe β (më e mira e garantuar për MIN) dhe i pret
degët kur α ≥ β, sepse ato nuk mund ta ndryshojnë rezultatin.

Që krahasimi të jetë i drejtë, të dy algoritmet përdorin **të njëjtën renditje lëvizjesh**
(kapjet e para, sipas MVV-LVA) dhe të njëjtin rregull për barazimet. I vetmi ndryshim mes tyre
është prerja. `main.py` verifikon me `assert` që në çdo thellësi vlera, lëvizja më e mirë dhe
variacioni kryesor janë **identikë**.

## Rezultatet (ekzekutim real, thellësitë 1–4)

### White to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1`

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:-:|:--|--:|--:|:-:|--:|:--|
| **1** | MiniMax    |       9 |     1.3 | Qxd5 |  +965 | 1. Qxd5 |
| **1** | Alpha-Beta |       9 |     1.1 | Qxd5 |  +965 | 1. Qxd5 |
| **2** | MiniMax    |     214 |    28.2 | Qxd5 |  +955 | 1. Qxd5 Kg8 |
| **2** | Alpha-Beta |      25 |     3.3 | Qxd5 |  +955 | 1. Qxd5 Kg8 |
| **3** | MiniMax    |   4,547 |   579.1 | Qxd5 | +1035 | 1. Qxd5 f6 2. Kf3 |
| **3** | Alpha-Beta |     151 |    16.2 | Qxd5 | +1035 | 1. Qxd5 f6 2. Kf3 |
| **4** | MiniMax    | 109,986 | 13783.8 | Qxd5 |  +989 | 1. Qxd5 f5 2. Qe6 Kh7 |
| **4** | Alpha-Beta |     491 |    44.3 | Qxd5 |  +989 | 1. Qxd5 f5 2. Qe6 Kh7 |

### Black to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1`

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:-:|:--|--:|--:|:-:|--:|:--|
| **1** | MiniMax    |      29 |     3.1 | Qxf3+ | −967 | 1... Qxf3+ |
| **1** | Alpha-Beta |      29 |     4.0 | Qxf3+ | −967 | 1... Qxf3+ |
| **2** | MiniMax    |     508 |    63.8 | Qxd4  |  +20 | 1... Qxd4 2. Qxf7+ |
| **2** | Alpha-Beta |      88 |     8.8 | Qxd4  |  +20 | 1... Qxd4 2. Qxf7+ |
| **3** | MiniMax    |  12,720 |  1588.1 | Qxd4  | −217 | 1... Qxd4 2. Kg3 Qxf2+ |
| **3** | Alpha-Beta |     646 |    73.9 | Qxd4  | −217 | 1... Qxd4 2. Kg3 Qxf2+ |
| **4** | MiniMax    | 289,748 | 37541.0 | Qxd4  |  −83 | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 |
| **4** | Alpha-Beta |   2,788 |   320.2 | Qxd4  |  −83 | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 |

### Përmirësimi nga Alpha-Beta

| Depth | White: reduktimi i nyjeve | White: përshpejtimi | Black: reduktimi i nyjeve | Black: përshpejtimi |
|:-:|--:|--:|--:|--:|
| 1 |  0.0% |   1.1× |  0.0% |   0.8× |
| 2 | 88.3% |   8.5× | 82.7% |   7.3× |
| 3 | 96.7% |  35.7× | 94.9% |  21.5× |
| 4 | 99.6% | 311.4× | 99.0% | 117.3× |

![Krahasimi i performancës](grafiku_performances.png)

> Numri i nyjeve, lëvizjet dhe vlerat janë gjithmonë të njëjta në çdo ekzekutim. Kohët varen
> nga kompjuteri dhe ndryshojnë pak nga një ekzekutim në tjetrin. Vlerat e ekzekutimit të
> fundit ruhen në `rezultatet.md`.

## Analiza

**Lëvizjet optimale.**
- **I Bardhi në radhë:** `Qxd5`. Mbretëresha e zezë në d5 nuk mbrohet nga asgjë, kështu që i
  Bardhi fiton një mbretëreshë të plotë (+989, pra rreth 10 ushtarë avantazh). E njëjta lëvizje
  zgjidhet në çdo thellësi. Mbretëresha e bardhë në f3 është e lidhur (*pinned*) te mbreti në g2
  nga mbretëresha e zezë, prandaj i Bardhi ka vetëm 8 lëvizje të ligjshme.
- **I Ziu në radhë:** në thellësinë 1 algoritmi zgjedh `Qxf3+`, sepse nuk e sheh kundërgoditjen
  `Kxf3`. Ky është *efekti i horizontit*. Që nga thellësia 2 zgjedh `Qxd4`, që fiton një ushtar
  pa humbur mbretëreshën. Në thellësinë 4 vlerësimi del −83, pra avantazh i lehtë për të Ziun.
  Vlerësimi ndryshon nga thellësia në thellësi (+20, −217, −83), sepse çdo nivel shtesë e
  kontrollon më mirë linjën e kundërshtarit.

**Ndikimi i thellësisë.** Te MiniMax numri i nyjeve rritet afërsisht me faktorin e degëzimit
për çdo nivel (17–25 herë në këto pozicione). Te Alpha-Beta rritja është shumë më e ngadaltë,
sepse në rastin më të mirë, me renditje të mirë lëvizjesh, vizitohen afërsisht √(b^d) nyje në
vend të b^d. Prandaj diferenca rritet me thellësinë: 0% në thellësinë 1 dhe mbi 99% në
thellësinë 4. Në thellësinë 1 nuk ka çfarë të pritet, sepse çdo lëvizje e rrënjës duhet
vlerësuar të paktën një herë. Kohët e dy algoritmeve aty janë praktikisht të barabarta, dhe
ndryshimi prej një milisekonde është thjesht luhatje e matjes.

## Përfundimi

Rezultatet eksperimentale vërtetojnë se Alpha-Beta Pruning:

- **redukton numrin e nyjeve:** deri në 99.6% më pak nyje në thellësinë 4;
- **ruan rezultatin optimal:** vlera, lëvizja më e mirë dhe variacioni kryesor janë identikë
  me MiniMax në çdo test. Këtë e kontrollon automatikisht `assert` në `main.py`, ndërsa testet
  e vërtetojnë edhe në pozicione të rastit;
- **përmirëson efikasitetin:** rreth 100–300 herë më shpejt në thellësinë 4, dhe përfitimi
  rritet me thellësinë.
