import sys


def main():
    data = sys.stdin.read().split()
    N, K = int(data[0]), int(data[1])
    a = sorted(int(x) for x in data[2 : 2 + N])

    used = [False] * N
    perm = []
    result = []

    def ok(last, cur):
        if last == -1:
            return True
        if last == cur:
            return False
        if last <= cur:
            return True
        if abs(last - cur) >= K:
            return True
        return False

    def backtrack():
        if len(perm) == N:
            result.append(" ".join(map(str, perm)))
            return

        last = perm[-1] if perm else -1

        prev_used_value = None  # az ezen a szinten utoljára kipróbált érték

        for i in range(N):
            if not used[i]:
                # duplikáció pruning (azonos értékek egy szinten)
                if a[i] != prev_used_value:
                    # szomszédsági feltétel pruning
                    if ok(last, a[i]):
                        used[i] = True
                        perm.append(a[i])

                        backtrack()  # itt a rekurzió

                        perm.pop()  # "visszatörlés"
                        used[i] = False

                        prev_used_value = a[i]

    backtrack()

    if not result:
        print("Nincs megoldas")
    else:
        print("\n".join(result))


main()
