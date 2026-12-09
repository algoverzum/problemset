## A kastély építése

A király új kastélyt szeretne építtetni. Az építkezés során $N$ különböző munkafázist kell elvégezni. Egyes munkafázisok azonban csak akkor kezdhetők meg, ha bizonyos más munkák már befejeződtek.

Például a tető építését csak akkor lehet elkezdeni, ha a falak már elkészültek.

Az építésvezető szeretné meghatározni a munkafázisok egy lehetséges végrehajtási sorrendjét úgy, hogy minden előfeltétel teljesüljön.

Garantált, hogy a megadott előfeltételek nem tartalmaznak ellentmondást, vagyis a gráf körmentes, valamint az is, hogy a megadott előfeltételek olyanok, hogy a munkafolyamatnak pontosan egy lehetséges végrehajtási sorrendje létezik.

### Feladat

Adott $N$ munkafázis és $M$ előfeltétel-kapcsolat.

Írjunk programot, amely meghatároz egy lehetséges végrehajtási sorrendet!

### Bemenet

A standard bemenet első sorában két egész szám található:

$$N \quad M$$

ahol

- $1 \le N \le 100\,000$ a munkafázisok száma,

- $0 \le M \le 200\,000$ az előfeltételek száma.

A következő $M$ sor mindegyike két egész számot tartalmaz:

$$u \quad v$$

ami azt jelenti, hogy a $u$ sorszámú munkafázist a $v$ sorszámú munkafázis előtt kell elvégezni.

A munkafázisok sorszámozása:

$$1,2,\ldots,N.$$

### Kimenet

Írjunk ki egy olyan sorrendet, amelyben minden munkafázis pontosan egyszer szerepel, és minden előfeltétel teljesül.

### Példa

**Bemenet**

``` text
6 5
1 2
2 3
3 4
4 5
5 6
```

**Kimenet**

``` text
1 2 3 4 5 6
```

### Magyarázat

A megadott előfeltételek egy egyszerű láncot alkotnak:

$$1 \rightarrow 2 \rightarrow 3 \rightarrow 4 \rightarrow 5 \rightarrow 6$$

Az első munkafázist csak az 1-es számú munkafázis kezdheti meg, mert minden más munkafázisnak van előfeltétele.

Ezután mindig pontosan egy következő munkafázis válik elérhetővé:

$$1,\ 2,\ 3,\ 4,\ 5,\ 6$$

Ezért a munkafolyamatnak pontosan egy lehetséges végrehajtási sorrendje van.
