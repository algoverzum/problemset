#include <bits/stdc++.h>
using namespace std;

int N, M;
vector<int> a;
vector<int> akt;

void backtrack(int start, int sum) {
    if (sum == M) {
        for (int i = 0; i < (int)akt.size(); i++) {
            if (i > 0)
                cout << ' ';
            cout << akt[i];
        }
        cout << '\n';
        return;
    }

    for (int i = start; i < N; i++) {
        if (sum + a[i] <= M) {
            akt.push_back(a[i]); // rögzítés

            // ugyanazzal az indexszel is folytatható
            backtrack(i, sum + a[i]);

            akt.pop_back(); // törlés
        }
    }
}

int main() {
    cin >> N >> M;
    a.resize(N);
    for (int i = 0; i < N; i++)
        cin >> a[i];
    sort(a.begin(), a.end());
    backtrack(0, 0);
    return 0;
}
