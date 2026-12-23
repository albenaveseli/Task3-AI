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
është prerja. `main.py` verifikon në çdo thellësi që vlera, lëvizja më e mirë dhe variacioni
kryesor janë **identikë**, dhe ndalon me gabim nëse nuk janë.

## Plotësimi i kërkesave të detyrës

| Kërkesa | Ku plotësohet |
|:--|:--|
| Pozicioni fillestar FEN `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1` | `main.py` (`START_FEN`) |
| Të dy skenarët: White to Move dhe Black to Move | `main.py` (`SCENARIOS`), [Rezultatet](#rezultatet-ekzekutim-real-thellësitë-14) |
| Algoritmi MiniMax | `search.py` (`Searcher.minimax`) |
| Alpha-Beta Pruning | `search.py` (`Searcher.alphabeta`) |
| Evaluation Function: materiali, pozicioni i figurave, siguria e mbretit, avantazhi pozicional | `evaluation.py` (`evaluate` dhe katër termat e tij) |
| Testimi në thellësi të ndryshme kërkimi | Thellësitë 1–4 (`python main.py --depth N`) |
| Nodes Explored, Execution Time, Best Move, Principal Variation, Evaluation Score | Tabelat më poshtë dhe `rezultatet.md` |
| Rezultatet për të dy lojtarët | Një tabelë për secilin skenar |
| Krahasimi tabelar dhe grafik | Tabelat dhe `grafiku_performances.png` |
| Përmirësimi i performancës nga Alpha-Beta | Tabela [Përmirësimi nga Alpha-Beta](#përmirësimi-nga-alpha-beta) |
| Ndikimi i thellësisë së kërkimit | [Analiza](#analiza) |
| Tabela e plotësuar me rezultate **reale** | Gjenerohet automatikisht nga ekzekutimi i `main.py` |
| Alpha-Beta ruan rezultatin optimal | Kontrolli në `main.py` dhe `test_chess_ai.py` (12 pozicione të rastit, thellësitë 1–3) |

## Rezultatet (ekzekutim real, thellësitë 1–4)

### White to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1`

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:-:|:--|--:|--:|:-:|--:|:--|
| **1** | MiniMax    |       9 |     1.3 | Qxd5 |  +965 | 1. Qxd5 |
| **1** | Alpha-Beta |       9 |     1.3 | Qxd5 |  +965 | 1. Qxd5 |
| **2** | MiniMax    |     214 |    31.0 | Qxd5 |  +955 | 1. Qxd5 Kg8 |
| **2** | Alpha-Beta |      25 |     4.1 | Qxd5 |  +955 | 1. Qxd5 Kg8 |
| **3** | MiniMax    |   4,547 |   626.0 | Qxd5 | +1035 | 1. Qxd5 f6 2. Kf3 |
| **3** | Alpha-Beta |     151 |    38.6 | Qxd5 | +1035 | 1. Qxd5 f6 2. Kf3 |
| **4** | MiniMax    | 109,986 | 13300.9 | Qxd5 |  +989 | 1. Qxd5 f5 2. Qe6 Kh7 |
| **4** | Alpha-Beta |     491 |    47.5 | Qxd5 |  +989 | 1. Qxd5 f5 2. Qe6 Kh7 |

### Black to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1`

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:-:|:--|--:|--:|:-:|--:|:--|
| **1** | MiniMax    |      29 |     4.3 | Qxf3+ | −967 | 1... Qxf3+ |
| **1** | Alpha-Beta |      29 |     4.5 | Qxf3+ | −967 | 1... Qxf3+ |
| **2** | MiniMax    |     508 |    71.3 | Qxd4  |  +20 | 1... Qxd4 2. Qxf7+ |
| **2** | Alpha-Beta |      88 |    10.0 | Qxd4  |  +20 | 1... Qxd4 2. Qxf7+ |
| **3** | MiniMax    |  12,720 |  1567.3 | Qxd4  | −217 | 1... Qxd4 2. Kg3 Qxf2+ |
| **3** | Alpha-Beta |     646 |    84.5 | Qxd4  | −217 | 1... Qxd4 2. Kg3 Qxf2+ |
| **4** | MiniMax    | 289,748 | 35535.3 | Qxd4  |  −83 | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 |
| **4** | Alpha-Beta |   2,788 |   314.8 | Qxd4  |  −83 | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 |

### Përmirësimi nga Alpha-Beta

| Depth | White: reduktimi i nyjeve | White: përshpejtimi | Black: reduktimi i nyjeve | Black: përshpejtimi |
|:-:|--:|--:|--:|--:|
| 1 |  0.0% |   1.0× |  0.0% |   1.0× |
| 2 | 88.3% |   7.6× | 82.7% |   7.2× |
| 3 | 96.7% |  16.2× | 94.9% |  18.5× |
| 4 | 99.6% | 280.0× | 99.0% | 112.9× |

![Krahasimi i performancës](grafiku_performances.png)

> Numri i nyjeve, lëvizjet dhe vlerat janë gjithmonë të njëjta në çdo ekzekutim. Kohët varen
> nga kompjuteri dhe ndryshojnë pak nga një ekzekutim në tjetrin. Kohët këtu janë nga i njëjti
> ekzekutim si `rezultatet.md` dhe grafiku. Një ekzekutim i ri i `main.py` i përditëson
> `rezultatet.md` dhe grafikun me kohët e reja.

## Analiza

**Lëvizjet optimale.**
- **I Bardhi në radhë:** `Qxd5`. Mbretëresha e zezë në d5 nuk mbrohet nga asgjë, kështu që i
  Bardhi fiton një mbretëreshë të plotë (+989, pra rreth 10 ushtarë avantazh). E njëjta lëvizje
  zgjidhet në çdo thellësi. Mbretëresha e bardhë në f3 është e lidhur (*pinned*) te mbreti në g2
  nga mbretëresha e zezë, prandaj i Bardhi ka vetëm 8 lëvizje të ligjshme.
- **I Ziu në radhë:** që nga thellësia 2 zgjedh `Qxd4`. Kjo lëvizje fiton një ushtar pa humbur
  mbretëreshën, pra materiali bëhet −100 (një ushtar avantazh për të Ziun). Në thellësinë 1
  zgjedh `Qxf3+`, që është gabim. Arsyeja shpjegohet më poshtë.

**Efekti i horizontit.** Kërkimi ndalet në një thellësi fikse dhe pozicioni i fundit vlerësohet
statikisht, edhe kur aty sapo është bërë një kapje. Algoritmi nuk sheh asgjë përtej këtij
"horizonti". Kështu, kapja e fundit në variacion duket falas edhe kur kundërshtari mund ta
rikapë menjëherë. Në skenarin e të Ziut kjo duket në çdo thellësi:

| Thellësia | PV | Vlerësimi | Çfarë nuk shihet pas horizontit | Vlera reale e linjës |
|:-:|:--|--:|:--|:--|
| 1 | 1... Qxf3+ | −967 | `2. Kxf3`: mbreti e rikap mbretëreshën | Materiali barabartë (Q↔Q) |
| 2 | 1... Qxd4 2. Qxf7+ | +20 | `2... Kxf7`: ushtari f7 mbrohet nga mbreti | I Ziu fiton mbretëreshën |
| 3 | 1... Qxd4 2. Kg3 Qxf2+ | −217 | `3. Kxf2`: ushtari f2 mbrohet nga mbreti në g3 | I Bardhi fiton mbretëreshën |
| 4 | 1... Qxd4 2. Kh3 Qd7+ 3. Qf5 | −83 | `3... gxf5`: mbretëresha në f5 mbetet pa mbrojtje | I Ziu fiton mbretëreshën |

Kjo shpjegon pse vlerësimi lëkundet (−967, +20, −217, −83). Te thellësitë tek, lëvizjen e fundit
e bën i Ziu, i cili duket më i fortë se ç'është. Te thellësitë çift, lëvizjen e fundit e bën i
Bardhi, dhe ndodh e kundërta. Kjo njihet si *efekti tek-çift* (*odd-even effect*). Edhe vlerësimi
−83 në thellësinë 4 vjen nga një variacion me gabim në fund: `3. Qf5` zgjidhet sepse vlerësimi
statik nuk e sheh `gxf5`. Vlera −83 është afër −100 vetëm sepse në atë gjethe materiali është
ende i barabartë me pozicionin pas `1... Qxd4`.

Ajo që mbetet e qëndrueshme është **lëvizja e parë**. `Qxd4` zgjidhet në çdo thellësi nga 2 deri
në 4. Edhe një kontroll shtesë me Alpha-Beta në thellësinë 5 jep `Qxd4` (−199). PV-ja e saj
mbaron sërish me një kapje pas horizontit (`3. Kf3 Qxf2+`). Variacioni kryesor është pra i
besueshëm vetëm në lëvizjet e para, ndërsa lëvizjet e fundit të tij mund të jenë gabime të
horizontit.

E njëjta lëkundje, por më e vogël, shihet edhe kur i Bardhi është në radhë
(+965, +955, +1035, +989). Atje nuk ka kapje që e kthejnë rezultatin, prandaj `Qxd5` mbetet qartë fitues.

Kjo nuk është gabim i implementimit. MiniMax dhe Alpha-Beta llogarisin saktë vlerën optimale të
pemës deri në thellësinë e dhënë, dhe të dy japin të njëjtin rezultat. Kufizimi qëndron te
thellësia fikse. Zgjidhja standarde është **kërkimi i qetësisë** (*quiescence search*): në
gjethe kërkimi vazhdon vetëm me kapje, derisa pozicioni të bëhet "i qetë", dhe vetëm atëherë
vlerësohet. Ky përmirësim nuk kërkohej në detyrë dhe nuk është implementuar, që krahasimi
MiniMax kundrejt Alpha-Beta të mbetet i pastër në thellësi fikse.

**Ndikimi i thellësisë.** Te MiniMax numri i nyjeve rritet afërsisht me faktorin e degëzimit
për çdo nivel (17–25 herë në këto pozicione). Te Alpha-Beta rritja është shumë më e ngadaltë,
sepse në rastin më të mirë, me renditje të mirë lëvizjesh, vizitohen afërsisht √(b^d) nyje në
vend të b^d. Prandaj diferenca rritet me thellësinë: 0% në thellësinë 1 dhe mbi 99% në
thellësinë 4. Në thellësinë 1 nuk ka çfarë të pritet, sepse çdo lëvizje e rrënjës duhet
vlerësuar të paktën një herë. Kohët e dy algoritmeve aty janë praktikisht të barabarta, dhe
ndryshimi prej disa të dhjetave të milisekondës është thjesht luhatje e matjes.

## Përfundimi

Rezultatet eksperimentale vërtetojnë se Alpha-Beta Pruning:

- **redukton numrin e nyjeve:** deri në 99.6% më pak nyje në thellësinë 4;
- **ruan rezultatin optimal:** vlera, lëvizja më e mirë dhe variacioni kryesor janë identikë
  me MiniMax në çdo test. Këtë e kontrollon automatikisht `main.py`, ndërsa testet e
  vërtetojnë edhe në pozicione të rastit;
- **përmirëson efikasitetin:** rreth 100–300 herë më shpejt në thellësinë 4, dhe përfitimi
  rritet me thellësinë.
