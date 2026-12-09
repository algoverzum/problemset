s = sorted(input().strip())  # a karakterek ábécérendben
n = len(s)
used = [False] * n
akt = []  # az eddig elkészített részleges szó
kimenet = []


def backtrack():
    if len(akt) == n:
        kimenet.append("".join(akt))
        return

    for i in range(n):
        if not used[i]:
            used[i] = True  # tárolás
            akt.append(s[i])

            backtrack()

            akt.pop()  # törlés
            used[i] = False


backtrack()
print("\n".join(kimenet))
