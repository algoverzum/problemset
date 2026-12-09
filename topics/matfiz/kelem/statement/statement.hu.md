## K elem

Adott $N$ különböző egész szám. Írjuk ki az összes olyan $K$ elemű kombinációt, amely az adott számokból kiválasztható!

Egy kombinációban az elemek sorrendje nem számít, ezért két kiválasztás akkor és csak akkor különböző, ha legalább egy elemben eltérnek.

A kombinációkat növekvő sorrendben, lexikografikus sorrend szerint kell kiírni.

### Bemenet

A bemenet első sora két egész számot tartalmaz:

$$N \quad K$$

ahol $N$ az elemek száma, $K$ pedig a kiválasztandó elemek száma.

A második sor $N$ különböző egész számot tartalmaz.

### Kimenet

A kimenetre írjuk ki az összes lehetséges $K$ elemű kombinációt.

Minden kombináció külön sorban jelenjen meg, az elemek növekvő sorrendben.

A kombinációkat lexikografikus sorrendben kell megadni.

### Korlátok

- $1 \leq K \leq N \leq 15$

- Az elemek különböző egész számok.

- Az elemek abszolút értéke legfeljebb $10^6$.

### Példa bemenet

``` text
5 3
1 2 3 4 5
```

### Példa kimenet

``` text
1 2 3
1 2 4
1 2 5
1 3 4
1 3 5
1 4 5
2 3 4
2 3 5
2 4 5
3 4 5
```
