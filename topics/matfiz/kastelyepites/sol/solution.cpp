#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

vector<vector<int>> graph;
vector<bool> visited;
vector<int> order;

void dfs(int u) {
    visited[u] = true;
    for (int v : graph[u]) {
        if (!visited[v])
            dfs(v);
    }
    // A csúcsot csak a leszármazottai után tesszük be
    order.push_back(u);
}

int main() {
    int n, m;
    cin >> n >> m;
    graph.resize(n + 1);
    visited.assign(n + 1, false);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
    }
    // DFS minden komponensre
    for (int i = 1; i <= n; i++) {
        if (!visited[i])
            dfs(i);
    }

    // A befejezési sorrend fordítottja a topológikus sorrend
    reverse(order.begin(), order.end());
    for (int i = 0; i < (int)order.size(); i++) {
        if (i > 0)
            cout << ' ';
        cout << order[i];
    }
    cout << '\n';
    return 0;
}
