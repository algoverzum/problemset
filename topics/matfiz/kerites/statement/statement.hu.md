## Kerítés befestése

Adott egy $L$ hosszúságú kerítés és $N$ darab festékesdoboz. Minden festékesdobozhoz ismerjük a színét és azt, hogy hány méter kerítést lehet befesteni a teljes doboz felhasználásával.

Egy festékesdobozt legfeljebb egyszer használhatunk fel, és ha egy dobozt választunk, akkor annak teljes tartalmát fel kell használni.

Határozzuk meg, hogy mely festékesdobozok felhasználásával lehet a kerítés teljes hosszát pontosan befesteni úgy, hogy a lehető legkevesebb dobozt használjuk fel!

Ha több olyan megoldás is van, amely ugyanannyi festékdobozt használ, akkor azt kell választani, amelyikben a felhasznált dobozok (növekvő sorrendbe tett) sorszámai lexikografikusan kisebbek.

Ha nincs olyan kiválasztás, amely pontosan lefedi a kerítés hosszát, akkor írjuk ki:

``` text
NINCS MEGOLDAS
```

### Bemenet

A bemenet első sora két egész számot tartalmaz: $L$ és $N$, ahol $L$ a kerítés hossza, $N$ pedig a rendelkezésre álló festékesdobozok száma.

A következő $N$ sor mindegyike egy festékesdoboz adatait tartalmazza, szóközzel elválasztva:

$$hossz \quad szin$$

A hossz egy pozitív egész szám, a szín pedig egy karakterlánc.

### Kimenet

Ha nincs megoldás, a program egyetlen sort írjon ki:

``` text
NINCS MEGOLDAS
```

Egyébként először a felhasznált festékesdobozok számát kell kiírni.

A következő sorokban a felhasznált festékesdobozok hosszát és színét kell megadni, a dobozok bemeneti sorrendjében.

Ha több optimális megoldás is létezik, a fent leírt, lexikografikusan legkisebb sorszámsorozatot kell kiírni.

### Korlátok

- $1 \leq L \leq 1000$

- $1 \leq N \leq 30$

- Minden festékesdoboz hossza pozitív egész szám.

### Példa bemenet

``` text
100 7
30 kek
40 sarga
10 feher
80 zold
30 zold
20 smaragd
50 szurke
```

### Példa kimenet

``` text
2
80 zold
20 smaragd
```
