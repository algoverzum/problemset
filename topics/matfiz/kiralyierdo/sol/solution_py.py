import sys

sys.setrecursionlimit(300000)  # a rekurzió mélységét tudjunk növelni.

graph = []
visited = []


def dfs(u, parent):
    visited[u] = True
    for v in graph[u]:
        if not visited[v]:
            if dfs(v, u):
                return True
        elif v != parent:
            # Már jártunk ebben a csúcsban,
            # de nem a szülőnkhöz jutottunk vissza.
            return True
    return False


def has_cycle(n):
    global visited
    visited = [False] * (n + 1)
    for i in range(1, n + 1):
        if not visited[i]:
            if dfs(i, -1):
                return True
    return False


def main():
    data = sys.stdin.buffer.read().split()  # gyorsabb a beolvasás
    n = int(data[0])
    m = int(data[1])
    global graph
    graph = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(m):
        u = int(data[idx])
        v = int(data[idx + 1])
        idx += 2
        graph[u].append(v)
        graph[v].append(u)

    if has_cycle(n):
        print("NEM")
    else:
        print("IGEN")


main()
