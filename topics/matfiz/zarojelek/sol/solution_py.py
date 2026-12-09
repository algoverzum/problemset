N = int(input())
aktualis = []
kimenet = []


def backtrack(nyito, csuko):
    if len(aktualis) == 2 * N:
        kimenet.append("".join(aktualis))
        return

    # Nyitó zárójel választása
    if nyito < N:
        aktualis.append("(")
        backtrack(nyito + 1, csuko)
        aktualis.pop()

    # Csukó zárójel választása
    # Csak akkor lehet, ha nem lesz több csukó, mint nyitó
    if csuko < nyito:
        aktualis.append(")")
        backtrack(nyito, csuko + 1)
        aktualis.pop()


backtrack(0, 0)
print("\n".join(kimenet))
