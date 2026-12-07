#include <bits/stdc++.h>
using namespace std;

int N, T;
vector<int> a;

vector<vector<int>> result;
vector<int> current;

/*
Backtracking kombinációs bejárás
i = aktuális index
sum = jelenlegi összeg
*/
void backtrack(int i, int sum) {

    if (sum == T) {
        result.push_back(current);
        return;
    }

    if (sum > T)
        return;

    if (i >= N)
        return;

    int prev = -1;

    for (int j = i; j < N; j++) {

        // duplikáció védelem egy szinten
        bool isDuplicate = false;
        if (j > i && a[j] == prev) {
            isDuplicate = true;
        }

        if (!isDuplicate) {

            // pruning: ha túl nagy, akkor innentől minden nagyobb is
            if (a[j] <= T - sum) {

                current.push_back(a[j]);
                backtrack(j + 1, sum + a[j]);
                current.pop_back();
            } else {
                // rendezett tömb miatt itt már nincs értelme továbbmenni
                break;
            }
            prev = a[j];
        }
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> N;
    a.resize(N);
    for (int i = 0; i < N; i++) {
        cin >> a[i];
    }
    cin >> T;
    sort(a.begin(), a.end());
    backtrack(0, 0);
    if (result.empty()) {
        cout << "Nincs megoldas\n";
        return 0;
    }
    for (auto &v : result) {
        for (int i = 0; i < (int)v.size(); i++) {
            cout << v[i];
            if (i + 1 < (int)v.size())
                cout << " ";
        }
        cout << "\n";
    }
    return 0;
}
