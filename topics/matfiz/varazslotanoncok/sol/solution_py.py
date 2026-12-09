import sys
import threading


def main():
    data = sys.stdin.buffer.read().split()  # gyorsabb a beolvasás
    n, m = int(data[0]), int(data[1])

    graph = [[] for _ in range(n + 1)]
    for i in range(m):
        a = int(data[2 + 2 * i])
        b = int(data[3 + 2 * i])
        graph[a].append(b)

    # 0 - WHITE: még nem látogatott
    # 1 - GRAY : feldolgozás alatt
    # 2 - BLACK: teljesen feldolgozott
    state = [0] * (n + 1)

    def dfs(u):
        state[u] = 1  # GRAY
        for v in graph[u]:
            if state[v] == 1:
                # visszaél egy feldolgozás alatt álló csúcsba
                return True
            if state[v] == 0:
                if dfs(v):
                    return True
        state[u] = 2  # BLACK
        return False

    def has_cycle():
        for i in range(1, n + 1):
            if state[i] == 0:
                if dfs(i):
                    return True
        return False

    if has_cycle():
        print("NEM")
    else:
        print("IGEN")


# Mély rekurzióhoz (akár 100 000 szint) megemeljük a korlátokat
sys.setrecursionlimit(1 << 25)
threading.stack_size(1 << 27)
t = threading.Thread(target=main)
t.start()
t.join()
