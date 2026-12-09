import sys

data = sys.stdin.read().split()
N, M = int(data[0]), int(data[1])
a = sorted(int(x) for x in data[2 : 2 + N])
akt = []
kimenet = []


def backtrack(start, osszeg):
    if osszeg == M:
        kimenet.append(" ".join(map(str, akt)))
        return

    for i in range(start, N):
        if osszeg + a[i] <= M:
            akt.append(a[i])  # rögzítés

            # ugyanazzal az indexszel is folytatható
            backtrack(i, osszeg + a[i])

            akt.pop()  # törlés


backtrack(0, 0)
print("\n".join(kimenet))
