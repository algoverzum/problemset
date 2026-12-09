#include <iostream>
#include <vector>

using namespace std;

vector<vector<int>> graph;
vector<int> state;

// 0 - WHITE: még nem látogatott
// 1 - GRAY : feldolgozás alatt
// 2 - BLACK: teljesen feldolgozott

bool dfs(int u) {
    state[u] = 1; // GRAY
    for (int v : graph[u]) {
        if (state[v] == 1) {
            // visszaél egy feldolgozás alatt álló csúcsba
            return true;
        }
        if (state[v] == 0) {
            if (dfs(v))
                return true;
        }
    }

    state[u] = 2; // BLACK
    return false;
}

bool hasCycle(int n) {
    state.assign(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        if (state[i] == 0) {
            if (dfs(i))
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
        int a, b;
        cin >> a >> b;

        graph[a].push_back(b);
    }
    if (hasCycle(n))
        cout << "NEM\n";
    else
        cout << "IGEN\n";
    return 0;
}
