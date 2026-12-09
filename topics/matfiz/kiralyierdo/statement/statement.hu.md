## A királyi erdő ösvényei

A királyi erdőben $N$ tisztás található, amelyeket kétirányú ösvények kötnek össze. Az erdészek szeretnék felmérni az ösvényhálózatot.

Ha egy kiránduló egy tisztásról elindulva az ösvényeket követve úgy tud visszatérni ugyanarra a tisztásra, hogy közben egyetlen ösvényen sem halad át kétszer, akkor az ösvényhálózat tartalmaz egy kört.

Az erdészek azt szeretnék eldönteni, hogy az ösvényhálózat körmentes-e.

### Feladat

Adott $N$ tisztás és $M$ kétirányú ösvény. Írjunk programot, amely eldönti, hogy az ösvényhálózat tartalmaz-e legalább egy kört!

Ha a gráf körmentes, akkor írjuk ki az `IGEN` szót, ellenkező esetben a `NEM` szót.

### Bemenet

A standard bemenet első sorában két egész szám található:

$$N \quad M$$

ahol

- $N$ ($1 \le N \le 100\,000$) a tisztások száma,

- $M$ ($0 \le M \le 200\,000$) az ösvények száma.

A következő $M$ sor mindegyike két egész számot tartalmaz:

$$u \quad v$$

ami azt jelenti, hogy a $u$ és $v$ sorszámú tisztás között kétirányú ösvény található.

A tisztások sorszámozása:

$$1,2,\ldots,N.$$

### Kimenet

Egyetlen sort kell kiírni.

- `IGEN`, ha az ösvényhálózat körmentes;

- `NEM`, ha legalább egy kör található benne.

### Példa

**Bemenet**

``` text
5 4
1 2
2 3
3 4
4 5
```

**Kimenet**

``` text
IGEN
```

### Másik példa

**Bemenet**

``` text
5 5
1 2
2 3
3 4
4 1
4 5
```

**Kimenet**

``` text
NEM
```

### Magyarázat

Az első példában az ösvények egy fát alkotnak, ezért nem létezik kör.

A második példában az

$$1 - 2 - 3 - 4 - 1$$

útvonal kört alkot, ezért az ösvényhálózat nem körmentes.
