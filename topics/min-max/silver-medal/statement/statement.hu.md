## Ezüstérem
A Mars-bázison űrpilóta-versenyt rendeztek, amelyen $N$ pilóta vett részt. Mindegyikük egy egész pontszámot kapott a teljesítményére. Az aranyérmet mindenki megkapja, aki a legtöbb pontot szerezte - ha többen is holtversenyben végeztek az élen, akkor mindannyian. Az ezüstérmet azok kapják, akik az aranyérmesek után a legtöbb pontot érték el, vagyis akiknek a pontszáma a legnagyobb azok közül, amelyek nem egyeznek meg a legjobb pontszámmal.

A szervezők már gravírozni szeretnék az ezüstérmekre a pontszámot. Segíts nekik: hány pontot ért el az ezüstérmes?

Nem mindenki ért el ugyanannyi pontot, így biztosan van ezüstérmes.

### Bemenet
A bemenet első sorában egyetlen egész szám van: $N$ - a pilóták száma. A második sorban $N$ egész szám van szóközzel elválasztva, az egyes pilóták pontszámai ($P_1, P_2, \ldots, P_N$).

### Kimenet
Egyetlen számot kell kiírnod: az ezüstérmes pontszámát.

### Korlátok
* $2 \le N \le 100$
* $1 \le P_i \le 1000$
* Nem minden $P_i$ egyenlő.

### Példa bemenet
    6
    4 9 2 9 7 1

### Példa kimenet
    7

### A példa magyarázata
A legtöbb pont 9, ezt két pilóta is elérte, így mindketten aranyérmet kapnak. A többiek pontszámai 4, 2, 7 és 1, ezek közül a legnagyobb a 7, tehát az ezüstérmes 7 pontot szerzett.
