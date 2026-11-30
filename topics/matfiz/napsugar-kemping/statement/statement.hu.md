## Napsugár Kemping
A Napsugár Kemping $K$ darab faházat üzemeltet az év minden napján. Minden vendég pontosan $M$ napra foglalhat egy faházat. A vendég egyetlen számot ad meg: annak a napnak a sorszámát, amelyen a foglalása kezdődik. Egy foglalás tehát a kezdőnapot és az azt követő $M-1$ napot foglalja le.A kemping az összes foglalási igényt előre ismeri. Egy faházban egyszerre legfeljebb egy vendég tartózkodhat.

Határozzuk meg, hogy legfeljebb hány foglalási igény teljesíthető!

### Bemenet
A standard bemenet első sora két egész számot tartalmaz:
* $K$ -- a faházak száma,
* $M$ -- egy foglalás hossza napokban.

A második sor egyetlen egész számot tartalmaz: a foglalási igények száma.
A következő $N$ sor mindegyike egyetlen egész számot tartalmaz: a foglalás kezdőnapja.

### Kimenet
A kimenet egyetlen egész számot tartalmazzon: a maximálisan teljesíthető foglalások számát.

### Korlátok
* $1 \le K \le 100$,
* $1 \le M \le 14$,
* $1 \le N \le 1000$,
* $1 \le d_i \le 365$.

### Példa bemenet
    2 7
    8
    1
    10
    2
    11
    1
    3
    4
    18

### Példa kimenet
    5

### A példa magyarázata
Két faház áll rendelkezésre, és minden foglalás 7 napig tart.
A foglalásokat kezdőnap szerint vizsgálva mindig azt kell eldönteni, hogy felszabadul-e valamelyik faház a vendég érkezéséig. A maximálisan elfogadható foglalások száma ebben a példában $5$.
