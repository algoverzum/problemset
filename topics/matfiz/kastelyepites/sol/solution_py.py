import sys

sys.setrecursionlimit(300000)  # A rekurzió mélységét tudja növelni

graph = []
visited = []
order = []


def dfs(u):
    visited[u] = True
    for v in graph[u]:
        if not visited[v]:
            dfs(v)
    # A csúcsot csak a leszármazottai után tesszük be
    order.append(u)


def main():
    data = (
        sys.stdin.buffer.read().split()
    )  # Tisztán számokból álló bemenetnél a sys.stdin.buffer.read().split() a szokásos versenyprogramozási megoldás
    n = int(data[0])
    m = int(data[1])
    global graph, visited
    graph = [[] for _ in range(n + 1)]
    visited = [False] * (n + 1)
    idx = 2
    for _ in range(m):
        u = int(data[idx])
        v = int(data[idx + 1])
        idx += 2
        graph[u].append(v)

    # DFS minden komponensre
    for i in range(1, n + 1):
        if not visited[i]:
            dfs(i)

    # A befejezési sorrend fordítottja a topológikus sorrend
    order.reverse()
    print(*order)


main()
