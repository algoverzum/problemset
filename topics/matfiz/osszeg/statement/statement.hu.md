## Összeg előállítása

Adott $N$ különböző pozitív egész szám. Minden szám tetszőleges számú alkalommal felhasználható.

Határozzuk meg az összes olyan kombinációt, amelynek elemeinek összege pontosan $M$!

A kombinációkban az elemek növekvő sorrendben szerepeljenek, és minden kombinációt pontosan egyszer kell kiírni.

### Bemenet

Az első sor két egész számot tartalmaz:

$$N \quad M$$

A második sor $N$ különböző pozitív egész számot tartalmaz.

### Kimenet

Írjuk ki az összes olyan kombinációt, amelynek elemeinek összege pontosan $M$.

A kombinációk elemei növekvő sorrendben szerepeljenek, minden kombináció külön sorba kerüljön.

A kombinációkat lexikografikus sorrendben kell kiírni.

### Korlátok

- $1 \le N \le 15$

- $1 \le M \le 100$

- Minden szám pozitív.

- A bemenetben szereplő számok különbözőek.

### Példa bemenet

``` text
3 7
5 2 3
```

### Példa kimenet

``` text
2 2 3
2 5
```
