import sys

data = sys.stdin.read().split()  # a beolvasás gyorsítása
L, N = int(data[0]), int(data[1])
hossz = [int(data[2 + 2 * i]) for i in range(N)]
szin = [data[3 + 2 * i] for i in range(N)]

# Előfeldolgozás a vágásokhoz (az i. indextől a végéig):
#   hatralevo[i]: a hátralévő dobozok összhossza
#   maxhossz[i] : a hátralévő dobozok közül a leghosszabb
#   elerheto[i] : bitmaszk, amelynek s. bitje akkor 1, ha az i..N-1
#                 dobozok valamely részhalmazával pontosan s hossz festhető
hatralevo = [0] * (N + 1)
maxhossz = [0] * (N + 1)
elerheto = [0] * (N + 1)
elerheto[N] = 1  # 0 hossz mindig elérhető
maszk = (1 << (L + 1)) - 1  # csak a 0..L hosszak érdekesek
for i in range(N - 1, -1, -1):
    hatralevo[i] = hatralevo[i + 1] + hossz[i]
    maxhossz[i] = max(maxhossz[i + 1], hossz[i])
    elerheto[i] = (elerheto[i + 1] | (elerheto[i + 1] << hossz[i])) & maszk

aktualis = []  # a kiválasztott dobozok sorszámai (növekvő sorrendben)
legjobb = None  # az eddigi legjobb megoldás


def backtrack(index, osszeg):
    global legjobb

    # Elértük a megfelelő hosszúságot. A keresés sorrendje és a
    # lenti korlát miatt ez biztosan jobb az eddigi legjobbnál.
    if osszeg == L:
        legjobb = aktualis[:]  # másolatot mentünk!
        return

    # Elfogytak a lehetőségek
    if index == N:
        return

    hiany = L - osszeg

    # 1. vágás: a hátralévő festékekkel sem érhető el a cél
    if hatralevo[index] < hiany:
        return

    # 2. vágás: a hiányzó rész pontosan nem rakható ki
    if not (elerheto[index] >> hiany) & 1:
        return

    # 3. vágás: legalább ennyi doboz kell még, és így nem lennénk
    # jobbak (kevesebb dobozosak) az eddigi legjobb megoldásnál
    if legjobb is not None:
        kell = (hiany + maxhossz[index] - 1) // maxhossz[index]
        if len(aktualis) + kell >= len(legjobb):
            return

    # 1. döntés: használjuk az aktuális dobozt (ha nem lógunk túl)
    if osszeg + hossz[index] <= L:
        aktualis.append(index)
        backtrack(index + 1, osszeg + hossz[index])
        aktualis.pop()

    # 2. döntés: nem használjuk az aktuális dobozt
    backtrack(index + 1, osszeg)


backtrack(0, 0)

if legjobb is None:
    print("NINCS MEGOLDAS")
else:
    print(len(legjobb))
    for index in legjobb:
        print(hossz[index], szin[index])
