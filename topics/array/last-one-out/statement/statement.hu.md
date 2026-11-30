## Utolsó bentmaradó
$N$ gyerek kiszámolós játékot játszik. Körbe állnak, és az óramutató járásával megegyező irányban $1$-től $N$-ig vannak megszámozva. A számolás az $1$-es gyereknél kezdődik: körbe haladva minden gyereket megszámolnak, és aki az $M$-edik, az kiesik a játékból és kilép a körből. A számolás a kiesett gyerek utáni gyereknél folytatódik ismét $1$-től, és így tovább, amíg csak egy gyerek marad a körben.

Írj programot, amely megadja, hogy milyen sorrendben esnek ki a gyerekek, és ki lesz az utolsó bentmaradó!

### Bemenet
A bemenet egyetlen sorában két egész szám van szóközzel elválasztva: $N$ – a gyerekek száma, és $M$ – minden $M$-edik megszámolt gyerek esik ki.

### Kimenet
Az első sorba a kiesett gyerekek sorszámát kell kiírnod a kiesés sorrendjében, szóközzel elválasztva ($N-1$ szám).
A második sorba az utolsó bentmaradó gyerek sorszámát kell kiírnod.

### Korlátok
* $2 \le N \le 1\,000$
* $1 \le M \le 1\,000$

### Példa bemenet
    13 6

### Példa kimenet
    6 12 5 13 8 3 1 11 2 7 4 10
    9

### A példa magyarázata
A számolás az $1$-es gyereknél kezdődik: $1, 2, 3, 4, 5, 6$, tehát a $6$-os esik ki először.
Ezután a $7$-esnél folytatódik: $7, 8, 9, 10, 11, 12$, így a $12$-es esik ki.
Majd a $13$-asnál folytatódik, és körbeérve az elejére: $13, 1, 2, 3, 4, 5$, így az $5$-ös esik ki.
Ugyanígy folytatva a kiesési sorrend $6, 12, 5, 13, 8, 3, 1, 11, 2, 7, 4, 10$, és végül a $9$-es marad bent egyedül.
