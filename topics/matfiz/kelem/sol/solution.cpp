#include <bits/stdc++.h>
using namespace std;

int N, K;
vector<int> a;
vector<int> aktualis;

void kombinacio(int start) {
    // Elkészült egy teljes kombináció
    if (aktualis.size() == K) {
        for (int i = 0; i < (int)aktualis.size(); i++) {
            if (i > 0)
                cout << ' ';
            cout << aktualis[i];
        }
        cout << "\n";
        return;
    }

    // A következő elem kiválasztása
    for (int i = start; i < N; i++) {
        aktualis.push_back(a[i]);

        kombinacio(i + 1); // csak későbbi elemek jöhetnek, ezért i+1

        // visszalépés, törlés
        aktualis.pop_back();
    }
}

int main() {
    cin >> N >> K;
    a.resize(N);
    for (int i = 0; i < N; i++)
        cin >> a[i];
    sort(a.begin(), a.end());
    kombinacio(0);
    return 0;
}
