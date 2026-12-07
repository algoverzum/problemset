#include <bits/stdc++.h>
using namespace std;

int N, K;
vector<int> a;

vector<bool> used;
vector<int> perm;
vector<vector<int>> result;

bool ok(int last, int cur) {
    if (last == -1)
        return true;

    if (last == cur)
        return false;

    if (last <= cur)
        return true;

    if (abs(last - cur) >= K)
        return true;

    return false;
}

void backtrack() {
    if ((int)perm.size() == N) {
        result.push_back(perm);
        return;
    }

    int last = perm.empty() ? -1 : perm.back();

    int prevUsedValue = INT_MIN;
    bool hasPrev = false;

    for (int i = 0; i < N; i++) {

        if (!used[i]) {

            // duplikáció pruning (azonos értékek egy szinten)
            bool duplicateSkip = false;
            if (hasPrev && a[i] == prevUsedValue) {
                duplicateSkip = true;
            }

            if (!duplicateSkip) {

                // szomszédsági feltétel pruning
                if (ok(last, a[i])) {

                    used[i] = true;
                    perm.push_back(a[i]);

                    backtrack(); // itt a rekurzió

                    perm.pop_back(); //"visszatörlés"
                    used[i] = false;

                    prevUsedValue = a[i];
                    hasPrev = true;
                }
            }
        }
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> N >> K;

    a.resize(N);
    used.assign(N, false);

    for (int i = 0; i < N; i++) {
        cin >> a[i];
    }

    sort(a.begin(), a.end());

    backtrack();

    if (result.empty()) {
        cout << "Nincs megoldas\n";
        return 0;
    }

    for (auto &v : result) {
        for (int i = 0; i < (int)v.size(); i++) {
            cout << v[i] << (i + 1 < (int)v.size() ? ' ' : '\n');
        }
    }

    return 0;
}
