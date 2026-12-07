# Adott összegű részhalmazok – II. (C++)

Adott egy $N$ darab pozitív egész számot tartalmazó tömb, valamint egy $T$ célérték. A tömbben előfordulhatnak ismétlődő elemek is. Feladatod, hogy megtaláld az összes olyan részhalmazt (az elemek sorrendje nem számít), amelyek elemeinek összege pontosan $T$-vel egyenlő.

**Fontos szabályok:**

- Minden elemet legfeljebb egyszer használhatsz fel egy részhalmazban.

- A talált részhalmazokat **növekvő (nem csökkenő)** sorrendben kell tárolni (azaz minden részhalmaz elemei növekvő sorrendben legyenek).

- A végeredményben a részhalmazok **lexikografikusan** (szótárrendszerűen) növekvő sorrendben jelenjenek meg.

- A megoldásod ne tartalmazzon duplikált részhalmazokat!

## Bemenet

A standard input első sorában egy $N$ egész szám található, amely a tömb elemeinek számát jelöli.

A második sorban $N$ darab szóközzel elválasztott pozitív egész szám található (a tömb elemei).

A harmadik sorban egyetlen $T$ egész szám található (a célösszeg).

**Korlátok:**

- $1 \le N \le 100$

- $1 \le A[i] \le 50$

- $1 \le T \le 100$

- Garantált, hogy a megoldások száma legfeljebb $10^5$.

## Kimenet

A standard kimenetre írd ki az összes olyan részhalmazt, amelyek összege $T$-vel egyenlő! Minden részhalmazt külön sorba írj, az elemeket szóközzel elválasztva!

Ha nincs egyetlen megfelelő részhalmaz sem, a kimenet egyetlen sort tartalmazzon:

``` text
Nincs megoldas
```

## Példa

### Példa bemenet

``` text
7
10 1 2 7 6 1 5
8
```

### Példa kimenet

``` text
1 1 6
1 2 5
1 7
2 6
```

## Magyarázat

A bemeneti tömb: $[10, 1, 2, 7, 6, 1, 5]$, a célösszeg $T = 8$.

A lehetséges részhalmazok, amelyek összege $8$:

- $[1, 1, 6]$ (az első és a második 1-es, valamint a 6-os)

- $[1, 2, 5]$ (az egyik 1-es, a 2-es és az 5-ös)

- $[1, 7]$ (az egyik 1-es és a 7-es)

- $[2, 6]$ (a 2-es és a 6-os)

A $[10]$ nem jöhet szóba, mert $10 > 8$. A részhalmazok lexikografikusan növekvő sorrendben jelennek meg. Nincs két egyforma részhalmaz, annak ellenére, hogy két darab 1-es is van a tömbben.

