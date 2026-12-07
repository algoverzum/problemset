# Adott összegű részhalmazok – I. (C++)

## Megjegyzés

A következő feladatban a pruning különösen fontos szerepet játszik, mivel a részhalmazok generálása során jelentősen csökkenti a bejárandó állapottér méretét.

Adott egy $N$ darab pozitív egész számot tartalmazó tömb, valamint egy $T$ célérték. A tömbben ismétlődő elemek is előfordulhatnak.

Feladatod, hogy hatékony visszalépéses kereséssel (backtracking) keresd meg az összes olyan részhalmazt, amelyek elemeinek összege pontosan $T$.

A megoldás során különös figyelmet kell fordítani a **pruning technikák** alkalmazására, mivel a naiv bejárás időben nem fér bele.

**Fontos szabályok:**

- Minden elemet legfeljebb egyszer használhatsz fel egy részhalmazban.

- A részhalmazok elemei mindig **növekvő (nem csökkenő) sorrendben** szerepeljenek. (Ismétlődő értékek miatt egy részhalmazban azonos értékek is lehetnek, például `1 1 6`.)

- Az eredményben a részhalmazokat **lexikografikus sorrendben** kell kiírni.

- Azonos részhalmaz nem szerepelhet kétszer, még ha az input tartalmaz ismétlődő értékeket is.

## Bemenet

A standard input első sora egy $N$ egész szám.

A második sor $N$ darab pozitív egész számot tartalmaz.

A harmadik sor a célösszeget, $T$-t tartalmazza.

**Korlátok:**

- $1 \le N \le 100$

- $1 \le A[i] \le 50$

- $1 \le T \le 100$

- Garantált, hogy a megoldások száma legfeljebb $10^5$.

## Kimenet

Az összes megfelelő részhalmaz kiírása soronként, elemek szóközzel elválasztva.

Ha nincs megoldás, akkor:

``` text
Nincs megoldas
```

szöveget kell kiírni.

## Példa

### Bemenet

``` text
7
10 1 2 7 6 1 5
8
```

### Kimenet

``` text
1 1 6
1 2 5
1 7
2 6
```

## Megjegyzés a megoldáshoz

A feladat hatékony megoldásához backtracking szükséges, amelyet több szinten is pruning technikákkal kell optimalizálni:

- Ha az aktuális részösszeg meghaladja $T$-t, az ág nem folytatható.

- A bemenet rendezése után, ha egy elem nagyobb, mint a fennmaradó célösszeg, a további elemek vizsgálata elhagyható.

- Az azonos értékű elemeket egy rekurziós szinten belül ki kell hagyni a duplikációk elkerülésére.

