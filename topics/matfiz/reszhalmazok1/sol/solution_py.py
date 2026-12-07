import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    a = sorted(int(x) for x in data[1 : 1 + N])
    T = int(data[1 + N])

    result = []
    current = []

    def backtrack(i, osszeg):
        """Backtracking kombinációs bejárás.
        i      = aktuális index
        osszeg = jelenlegi összeg
        """
        if osszeg == T:
            result.append(" ".join(map(str, current)))
            return

        if osszeg > T:
            return

        if i >= N:
            return

        prev = -1
        for j in range(i, N):
            # duplikáció védelem egy szinten
            is_duplicate = j > i and a[j] == prev

            if not is_duplicate:
                # pruning: ha túl nagy, akkor innentől minden nagyobb is
                if a[j] <= T - osszeg:
                    current.append(a[j])
                    backtrack(j + 1, osszeg + a[j])
                    current.pop()
                else:
                    # rendezett lista miatt itt már nincs értelme továbbmenni
                    break
                prev = a[j]

    backtrack(0, 0)

    if not result:
        print("Nincs megoldas")
    else:
        print("\n".join(result))


main()
