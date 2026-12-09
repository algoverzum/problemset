import sys

data = sys.stdin.read().split()
N, K = int(data[0]), int(data[1])
a = sorted(int(x) for x in data[2 : 2 + N])
aktualis = []
kimenet = []


def kombinacio(start):
    # Elkészült egy teljes kombináció
    if len(aktualis) == K:
        kimenet.append(" ".join(map(str, aktualis)))
        return

    # A következő elem kiválasztása
    for i in range(start, N):
        aktualis.append(a[i])
        kombinacio(i + 1)
        # visszalépés, törlés
        aktualis.pop()


kombinacio(0)
print("\n".join(kimenet))
