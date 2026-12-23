# Detyra 3 – MiniMax me Alpha-Beta Pruning në shah

## Struktura

| Skedari | Përmbajtja |
|:--|:--|
| `evaluation.py` | Funksioni i vlerësimit: materiali, pozicioni i figurave (PST), siguria e mbretit, avantazhi pozicional |
| `search.py` | Algoritmet **MiniMax** dhe **Alpha-Beta Pruning**, numërimi i nyjeve dhe matja e kohës |
| `main.py` | Teston të dy skenarët në thellësitë 1–4, verifikon rezultatet, ruan tabelat, grafikun dhe përditëson këtë README |
| `test_chess_ai.py` | Testet e korrektësisë (vlerësimi, mati, pati, MiniMax = Alpha-Beta, matja e kohës) |
| `rezultatet.md` | Tabelat e plota me rezultatet **reale**, përfshirë luhatjen min–max të kohës (krijohet nga `main.py`) |
| `grafiku_performances.png` | Krahasimi grafik (krijohet nga `main.py`) |

## Ekzekutimi

```bash
pip install -r requirements.txt
python main.py                  # thellësitë 1..4, 3 matje për test (rreth 3 minuta)
python main.py --depth 3        # më shpejt
python main.py --repeat 1       # një matje për test (më shpejt, por kohët kanë më shumë zhurmë)
python -m unittest -v           # testet e korrektësisë (rreth 20 sekonda)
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
3. **Siguria e mbretit:** penalitet për çdo kuti rreth mbretit që e sulmon kundërshtari. Në
   mesloje shpërblehen edhe ushtarët që e mbrojnë mbretin. Në fundlojë ky bonus nuk jepet,
   sepse aty mbreti duhet të dalë në qendër dhe jo të fshihet.
4. **Avantazhi pozicional:**
   - lëvizshmëria e figurave; një figurë e lidhur (*pinned*) te mbreti numëron vetëm kutitë
     në vijën e lidhjes;
   - struktura e ushtarëve: penalitet për ushtarë të dyfishtë ose të izoluar, bonus për
     ushtarë të kaluar;
   - një bonus i vogël (*tempo*, 10) për lojtarin që është në radhë.

Ndarja e vlerësimit sipas termave për pozicionin fillestar është në `rezultatet.md`.

**Gjendjet përfundimtare:** mati vlen ±(100000 − ply), që mati më i shpejtë të preferohet.
Pati dhe materiali i pamjaftueshëm vlejnë 0.

**MiniMax** i eksploron të gjitha lëvizjet deri në thellësinë e dhënë. **Alpha-Beta** mban
kufijtë α (më e mira e garantuar për MAX) dhe β (më e mira e garantuar për MIN) dhe i pret
degët kur α ≥ β, sepse ato nuk mund ta ndryshojnë rezultatin.

Që krahasimi të jetë i drejtë, të dy algoritmet përdorin **të njëjtën renditje lëvizjesh**
(kapjet e para, sipas MVV-LVA) dhe të njëjtin rregull për barazimet. I vetmi ndryshim mes tyre
është prerja. `main.py` verifikon në çdo thellësi që vlera, lëvizja më e mirë dhe variacioni
kryesor janë **identikë**, dhe ndalon me gabim nëse nuk janë.

**Matja e kohës.** Çdo kërkim ekzekutohet të paktën 3 herë dhe raportohet **mediana**.
Kërkimet e shpejta përsëriten derisa koha totale të arrijë 0.5 s, sepse kohët e vogla janë më
të ndjeshme ndaj zhurmës së sistemit, dhe ekzekutimi i tyre i parë është vetëm ngrohje që nuk
numërohet. Gjatë matjes garbage collector-i i Python-it është i
çaktivizuar. Luhatja min–max e çdo matjeje është në `rezultatet.md` dhe në grafik.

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
| Tabela e plotësuar me rezultate **reale** | Gjenerohet automatikisht nga `main.py`, edhe në këtë README |
| Alpha-Beta ruan rezultatin optimal | Kontrolli në `main.py` dhe `test_chess_ai.py` (pozicione të rastit dhe fundlojëra) |

## Rezultatet (ekzekutim real, thellësitë 1–4)

<!-- REZULTATET:START -->

> Tabelat më poshtë gjenerohen automatikisht nga `python main.py`. Çdo kohë është **mediana** e të paktën 3 ekzekutimeve. Luhatja min–max e çdo matjeje është në [`rezultatet.md`](rezultatet.md).

### White to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1`

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|
| **1** | MiniMax | 9 | 1.3 | Qxd5 | +965 | 1. Qxd5 |
| **1** | Alpha-Beta | 9 | 1.0 | Qxd5 | +965 | 1. Qxd5 |
| **2** | MiniMax | 214 | 25.3 | Qxd5 | +975 | 1. Qxd5 Kh7 |
| **2** | Alpha-Beta | 25 | 2.4 | Qxd5 | +975 | 1. Qxd5 Kh7 |
| **3** | MiniMax | 4,547 | 550.0 | Qxd5 | +1045 | 1. Qxd5 f6 2. Kf3 |
| **3** | Alpha-Beta | 151 | 15.5 | Qxd5 | +1045 | 1. Qxd5 f6 2. Kf3 |
| **4** | MiniMax | 109,986 | 13,172.1 | Qxd5 | +1001 | 1. Qxd5 f5 2. Kf3 Kf6 |
| **4** | Alpha-Beta | 523 | 46.3 | Qxd5 | +1001 | 1. Qxd5 f5 2. Kf3 Kf6 |

### Black to Move

FEN: `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1`

| Search Depth | Algorithm | Nodes Explored | Execution Time (ms) | Best Move | Evaluation Score | Principal Variation |
|:------------:|:----------|---------------:|--------------------:|:---------:|-----------------:|:--------------------|
| **1** | MiniMax | 29 | 3.6 | Qxf3+ | -947 | 1... Qxf3+ |
| **1** | Alpha-Beta | 29 | 3.6 | Qxf3+ | -947 | 1... Qxf3+ |
| **2** | MiniMax | 508 | 62.1 | Qg5+ | +19 | 1... Qg5+ 2. Kf1 |
| **2** | Alpha-Beta | 90 | 9.2 | Qg5+ | +19 | 1... Qg5+ 2. Kf1 |
| **3** | MiniMax | 12,720 | 1,545.6 | Qxd4 | -197 | 1... Qxd4 2. Kg3 Qxf2+ |
| **3** | Alpha-Beta | 646 | 72.7 | Qxd4 | -197 | 1... Qxd4 2. Kg3 Qxf2+ |
| **4** | MiniMax | 289,748 | 35,577.0 | Qxd4 | -89 | 1... Qxd4 2. Kg1 Qa1+ 3. Kh2 |
| **4** | Alpha-Beta | 2,860 | 292.5 | Qxd4 | -89 | 1... Qxd4 2. Kg1 Qa1+ 3. Kh2 |

### Përmirësimi nga Alpha-Beta

| Depth | White: reduktimi i nyjeve | White: përshpejtimi | Black: reduktimi i nyjeve | Black: përshpejtimi |
|:-:|--:|--:|--:|--:|
| 1 | 0.0% | 1.2× | 0.0% | 1.0× |
| 2 | 88.3% | 10.4× | 82.3% | 6.7× |
| 3 | 96.7% | 35.5× | 94.9% | 21.3× |
| 4 | 99.5% | 284.3× | 99.0% | 121.6× |

![Krahasimi i performancës](grafiku_performances.png)

<!-- REZULTATET:END -->

## Analiza

> Numrat në këtë analizë (nyjet, lëvizjet, vlerësimet, PV) janë deterministë: dalin njësoj në
> çdo ekzekutim. Vetëm kohët ndryshojnë pak nga një kompjuter ose ekzekutim në tjetrin.

**Lëvizjet optimale.**
- **I Bardhi në radhë:** `Qxd5`. Mbretëresha e zezë në d5 nuk mbrohet nga asgjë, kështu që i
  Bardhi fiton një mbretëreshë të plotë (+1001 në thellësinë 4, pra rreth 10 ushtarë avantazh).
  E njëjta lëvizje zgjidhet në çdo thellësi. Mbretëresha e bardhë në
  f3 është e lidhur (*pinned*) te mbreti në g2 nga mbretëresha e zezë, prandaj i Bardhi ka
  vetëm 8 lëvizje të ligjshme.
- **I Ziu në radhë:** në thellësitë 3 dhe 4 zgjedh `Qxd4`. Kjo lëvizje fiton një ushtar pa
  humbur mbretëreshën, pra materiali bëhet −100 (një ushtar avantazh për të Ziun). Në thellësitë
  1 dhe 2 zgjidhen `Qxf3+` dhe `Qg5+`. Arsyeja shpjegohet më poshtë.

**Efekti i horizontit.** Kërkimi ndalet në një thellësi fikse dhe pozicioni i fundit vlerësohet
statikisht, edhe kur aty sapo është bërë një kapje. Algoritmi nuk sheh asgjë përtej këtij
"horizonti". Kështu, kapja e fundit në variacion duket falas edhe kur kundërshtari mund ta
rikapë menjëherë. Në skenarin e të Ziut kjo duket qartë:

| Thellësia | PV | Vlerësimi | Çfarë nuk shihet pas horizontit |
|:-:|:--|--:|:--|
| 1 | 1... Qxf3+ | −947 | `2. Kxf3`: mbreti e rikap mbretëreshën, materiali mbetet i barabartë (Q↔Q). |
| 2 | 1... Qg5+ 2. Kf1 | +19 | Pas çdo lëvizjeje tjetër, `2. Qxf7+` duket sikur fiton një ushtar, sepse nuk shihet `2... Kxf7`. Kështu `1... Qxd4 2. Qxf7+` merr +20. `Qg5+` është shah, prandaj i Bardhi nuk mund të luajë `Qxf7+`, dhe kjo e bën lëvizjen 1 centipawn "më të mirë". |
| 3 | 1... Qxd4 2. Kg3 Qxf2+ | −197 | `3. Kxf2`: ushtari f2 mbrohet nga mbreti në g3, pra i Bardhi fiton mbretëreshën. |
| 4 | 1... Qxd4 2. Kg1 Qa1+ 3. Kh2 | −89 | Asgjë: linja mbaron në një pozicion të qetë, prandaj vlera është afër −100 (një ushtar). |

Kjo shpjegon pse vlerësimi lëkundet (−947, +19, −197, −89). Te thellësitë tek,
lëvizjen e fundit e bën i Ziu, i cili duket më i fortë se ç'është. Te thellësitë çift, lëvizjen e
fundit e bën i Bardhi, dhe ndodh e kundërta. Kjo njihet si *efekti tek-çift* (*odd-even effect*).
Lëkundje më e vogël shihet edhe kur i Bardhi është në radhë (+965, +975, +1045, +1001). Atje nuk ka
kapje që e kthejnë rezultatin, prandaj `Qxd5` mbetet qartë fitues.

Kjo nuk është gabim i implementimit. MiniMax dhe Alpha-Beta llogarisin saktë vlerën optimale të
pemës deri në thellësinë e dhënë, dhe të dy japin të njëjtin rezultat. Kufizimi qëndron te
thellësia fikse. Me thellësi më të madhe kërkimi, efekti zvogëlohet: në thellësinë 4 vlerësimi
(−89) është afër vlerës reale të pozicionit (një ushtar avantazh për të Ziun).

**Ndikimi i thellësisë.** Te MiniMax numri i nyjeve rritet afërsisht me faktorin e degëzimit
për çdo nivel (17–25 herë në këto pozicione). Te Alpha-Beta rritja është shumë më e ngadaltë,
sepse në rastin më të mirë, me renditje të mirë lëvizjesh, vizitohen afërsisht √(b^d) nyje në
vend të b^d. Prandaj diferenca rritet me thellësinë: 0% në thellësinë 1 dhe rreth 99% në
thellësinë 4. Në thellësinë 1 nuk ka çfarë të pritet, sepse çdo lëvizje e rrënjës duhet
vlerësuar të paktën një herë. Të dy algoritmet vizitojnë saktësisht të njëjtat nyje, prandaj
kohët e tyre janë në fakt të barabarta. Nëse tabela tregon aty një "përshpejtim" të vogël
(p.sh. 1.2×), ai është zhurmë matjeje: kohët janë vetëm disa milisekonda dhe intervalet min–max të dy algoritmeve
mbivendosen (shih `rezultatet.md`).
Koha ndjek nga afër numrin e nyjeve, sepse pjesën më të madhe të kohës e zë gjenerimi i
lëvizjeve dhe vlerësimi i çdo nyjeje.

**Shënim për reduktimin 99%.** Kjo vlerë vlen për këtë pozicion dhe nuk duhet përgjithësuar.
Mbretëresha e zezë në d5 nuk mbrohet nga asgjë, kështu që njëra lëvizje (`Qxd5`) është shumë
më e mirë se të gjitha të tjerat. Renditja MVV-LVA e shqyrton të parën, sepse është kapje e
mbretëreshës. Pas saj, çdo lëvizje tjetër e rrënjës hidhet poshtë pas pak nyjeve. Për më tepër,
i Bardhi ka vetëm 8 lëvizje të ligjshme (mbretëresha e lidhur), dhe pas `Qxd5` i Ziu ka vetëm 9.
Prandaj Alpha-Beta vizitoi vetëm 523 nyje, më pak se vlerësimi √(b^d). Në pozicione ku asnjë
lëvizje nuk është kaq dominuese, reduktimi pritet të jetë më i vogël. Për krahasim, në
thellësinë 3 (ku pozicioni i detyrës jep 96.7% për të Bardhin dhe 94.9% për të Ziun), një matje
e veçantë me të njëjtin kod dha:

| Pozicioni (i Bardhi në radhë), thellësia 3 | MiniMax | Alpha-Beta | Reduktimi |
|:--|--:|--:|--:|
| Hapja italiane: `r1bqkb1r/pppp1ppp/2n2n2/4p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4` | 31,506 | 1,845 | 94.1% |
| Pas `1... Qxd4`: `8/5pk1/6p1/8/3q4/5Q2/5PK1/8 w - - 0 2` | 18,507 | 1,634 | 91.2% |

Këto dy rreshta nuk gjenerohen nga `main.py`. Numri i nyjeve është determinist, prandaj
del i njëjtë në çdo ekzekutim.

## Përfundimi

Rezultatet eksperimentale vërtetojnë se Alpha-Beta Pruning:

- **redukton numrin e nyjeve:** rreth 99% më pak nyje në thellësinë 4 në pozicionin e detyrës (109,986 → 523 për
  të Bardhin, 289,748 → 2,860 për të Ziun), dhe përfitimi rritet me thellësinë;
- **ruan rezultatin optimal:** vlera, lëvizja më e mirë dhe variacioni kryesor janë identikë
  me MiniMax në çdo test. Këtë e kontrollon automatikisht `main.py`,
  ndërsa testet e vërtetojnë edhe në pozicione të rastit;
- **përmirëson efikasitetin:** në thellësinë 4 Alpha-Beta është rreth dy rende madhësie (100+
  herë) më i shpejtë se MiniMax. Vlerat e sakta, si mediana e disa matjeve, janë në tabelën
  [Përmirësimi nga Alpha-Beta](#përmirësimi-nga-alpha-beta).
