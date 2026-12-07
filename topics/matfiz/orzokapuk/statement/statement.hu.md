\# Őrzőkapuk (C++)



A Számok Királyságában minden lehetséges sorrend egy-egy útvonalat jelent a Királyi Kertben.



A kertbe azonban csak olyan sorozatok léphetnek be, amelyeket az Őrzőkapuk engedélyeznek. Minden kapu egy szabályt figyel: azt vizsgálja, hogy az éppen kialakuló sorrend „összhangban van-e” a királyság törvényeivel.



Ahogy haladsz előre és egyre több számot fűzöl össze, minden lépésnél újabb kapuhoz érsz. Ha a kapu úgy látja, hogy a jelenlegi részleges sorrend már biztosan nem folytatható érvényes úttá, akkor nem enged tovább — vissza kell fordulnod, és másik utat keresned.



A célod, hogy megtaláld az összes olyan teljes útvonalat, amely végig átjut az összes őrzőkapun, és eléri a kert végpontját anélkül, hogy bármelyik szabályt megsértené.



A siker kulcsa nem az, hogy minden utat kipróbálj, hanem hogy felismerd, mely utak vezetnek zsákutcába még azelőtt, hogy végigjárnád őket.



\- Minden számot pontosan egyszer kell felhasználni.



\- A permutációban nem állhat két azonos érték egymás mellett.



\- A permutációban minden szomszédos párra igaz kell legyen, hogy az első elem kisebb vagy egyenlő a másodiknál VAGY a különbségük legalább $K$.



Formálisan, egy $p\_1, p\_2, \\dots, p\_N$ permutáció akkor elfogadott, ha minden $1 \\le i < N$ esetén:



$$p\_i \\neq p\_{i+1} \\quad \\text{és} \\quad (p\_i \\le p\_{i+1} \\;\\; \\lor \\;\\; |p\_i - p\_{i+1}| \\ge K)$$



\*\*Fontos:\*\*



\- Azonos értékű elemek esetén különböző indexű elemeknek számítanak (tehát külön felhasználhatók).



\- A kimenetben a permutációkat lexikografikusan növekvő sorrendben kell kiírni.



\- A megoldás során azonos permutáció nem szerepelhet többször.



\## Bemenet



Az első sorban $N$ és $K$ található.



A második sor $N$ darab egész számot tartalmaz.



\*\*Korlátok:\*\*



\- $1 \\le N \\le 10$



\- $1 \\le K \\le 100$



\- $1 \\le A\[i] \\le 100$



\- Garantált, hogy a megfelelő permutációk száma legfeljebb $10^5$.



\## Kimenet



Írd ki az összes megfelelő permutációt soronként, szóközökkel elválasztva.



Ha nincs megoldás, akkor az alábbi szöveget:



``` text

Nincs megoldas

```



\## Példa



\### Bemenet



``` text

4 3

1 3 5 2

```



\### Kimenet



``` text

1 2 3 5

1 3 5 2

1 5 2 3

2 3 5 1

2 5 1 3

3 5 1 2

5 1 2 3

```



\## Magyarázat



A rendezett bemenet: $1, 2, 3, 5$, és $K = 3$. Egy szomszédos pár akkor megengedett, ha növekvő, vagy ha a csökkenés legalább $3$. A $3$-as szám után tehát csak nagyobb szám állhat (a csökkenés legfeljebb $2$ lenne), az $5$-ös után viszont az $1$ és a $2$ is következhet. Ezért például a `2 5 3 1` nem megfelelő, mert az $5 \\to 3$ csökkenés csak $2$.



\## Megjegyzés



A feladatot visszalépéses kereséssel (backtracking) oldjuk meg.



A naiv megoldás minden permutációt előállítana, és csak a végén ellenőrizné ($O(N \\cdot N!)$, $N = 10$ esetén $10! = 3\\,628\\,800$ permutáció), ezért érdemes a \*\*pruning alkalmazása\*\*: a hibás részleges permutációkat azonnal elvetjük.



\## Hint 1



A megoldás során építsd fel a permutációt lépésről lépésre, és minden lépésnél ellenőrizd a feltételeket.



\## Hint 2



Ha egy részleges permutáció már sérti a szomszédsági feltételt, az ágat azonnal el lehet vetni (pruning).



\## Hint 3



A bemenet rendezése segíthet a lexikografikus sorrend biztosításában.



\## Hint 4



Az azonos értékű elemek kezelésére figyelj: bár külön indexen szerepelnek, ugyanazt a permutációt adnák többször. Ezért egy rekurziós szinten belül egy adott értéket csak egyszer próbáljunk ki (jegyezzük meg az ezen a szinten utoljára kipróbált értéket). Így nem kell a kész permutációk között utólag keresni a duplikátumokat.



