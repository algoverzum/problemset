## Varázslótanoncok képzése

A Varázslók Akadémiáján a tanoncok különböző varázslatokat tanulhatnak meg. Egyes varázslatok azonban csak akkor sajátíthatók el, ha bizonyos más varázslatokat már korábban megtanultak.

Például a *Tűzgolyó* varázslat megtanulásához szükséges a *Lángidézés*, ezért a két varázslat között a következő függőség van:

$$\text{Lángidézés} \rightarrow \text{Tűzgolyó}$$

Egy ilyen kapcsolat azt jelenti, hogy a nyíl irányába haladva a tanulási sorrendet követjük.

A tanárok attól tartanak, hogy a varázslatok követelményei között ellentmondás alakulhatott ki. Ha ugyanis létezik olyan varázslatsorozat, amely végül visszavezet egy korábban szükséges varázslathoz, akkor a képzés nem kezdhető el.

Például:

$$A \rightarrow B \rightarrow C \rightarrow A$$

esetén a három varázslat egymástól függ, ezért egyik sem tanulható meg először.

### Feladat

Adott $N$ varázslat és $M$ előfeltétel-kapcsolat. Írjunk programot, amely eldönti, hogy a varázslatok tanulási rendszere megvalósítható-e!

A program akkor írjon `IGEN` értéket, ha a gráf körmentes, vagyis a varázslatok között nincs olyan függőségi kör, amely lehetetlenné tenné a tanulást.

A program akkor írjon `NEM` értéket, ha található legalább egy kör.

### Bemenet

A standard bemenet első sorában két egész szám található:

$$N \quad M$$

ahol

- $N$ ($1 \leq N \leq 100\,000$) a varázslatok száma,

- $M$ ($0 \leq M \leq 200\,000$) az előfeltétel-kapcsolatok száma.

A következő $M$ sor mindegyikében két egész szám szerepel:

$$a \quad b$$

ami azt jelenti, hogy az $a$ sorszámú varázslat megtanulása szükséges a $b$ sorszámú varázslathoz.

A varázslatok sorszámozása:

$$1,2,\ldots,N$$

### Kimenet

Egyetlen sort kell kiírni.

- `IGEN`, ha a függőségi rendszer körmentes.

- `NEM`, ha a gráf tartalmaz kört.

### Példa

**Bemenet**

``` text
5 5
1 2
2 3
3 4
1 5
5 4
```

**Kimenet**

``` text
IGEN
```

### Magyarázat

A létrejövő gráf:

$$1 \rightarrow 2 \rightarrow 3 \rightarrow 4$$

és

$$1 \rightarrow 5 \rightarrow 4$$

nem tartalmaz kört, ezért a tanulási sorrend meghatározható.

Ha például a bemenetben szerepelne még a következő kapcsolat:

$$4 \rightarrow 2$$

akkor létrejönne a kör:

$$2 \rightarrow 3 \rightarrow 4 \rightarrow 2,$$

ezért a helyes válasz:

`NEM`
