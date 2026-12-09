#include <iostream>
#include <vector>
using namespace std;

vector<vector<int>> graph;
vector<bool> visited;

bool dfs(int u, int parent) {
    visited[u] = true;
    for (int v : graph[u]) {
        if (!visited[v]) {
            if (dfs(v, u))
                return true;
        } else if (v != parent) {
            // Már jártunk ebben a csúcsban,
            // de nem a szülőnkhöz jutottunk vissza.
            return true;
        }
    }
    return false;
}

bool hasCycle(int n) {
    visited.assign(n + 1, false);
    for (int i = 1; i <= n; i++) {
        if (!visited[i]) {
            if (dfs(i, -1))
                return true;
        }
    }
    return false;
}

int main() {
    int n, m;
    cin >> n >> m;
    graph.resize(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }
    if (hasCycle(n))
        cout << "NEM\n";
    else
        cout << "IGEN\n";

    return 0;
}
