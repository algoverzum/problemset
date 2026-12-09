## Zárójelek

Begépelünk egy természetes számot a billentyűzetről. Állítsuk elő az összes olyan karakterláncot, amely pontosan $N$ darab nyitózárójelet és $N$ darab csukózárójelet tartalmaz, és a zárójelezés helyes!

Egy zárójelezés akkor helyes, ha a karakterlánc bármely részében a nyitózárójelek száma legalább akkora, mint a csukózárójelek száma, és a teljes karakterláncban a két zárójeltípus száma megegyezik.

A megoldásokat lexikografikus sorrendben kell kiírni.

### Bemenet

A bemenet egyetlen sora egy egész számot tartalmaz:

$$N$$

### Kimenet

A kimenetre írjuk ki az összes lehetséges helyes zárójelezést. Minden megoldás külön sorban jelenjen meg.

### Korlátok

- $1 \leq N \leq 12$

- A karakterlánc hossza $2N$.

### Példa bemenet

``` text
3
```

### Példa kimenet

``` text
((()))
(()())
(())()
()(())
()()()
```

