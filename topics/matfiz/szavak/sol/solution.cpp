#include <bits/stdc++.h>
using namespace std;

string s;
vector<bool> used;
string akt;

void backtrack() {
    if (akt.size() == s.size()) {
        cout << akt << "\n";
        return;
    }

    for (int i = 0; i < s.size(); i++) {
        if (!used[i]) {
            used[i] = true;
            akt += s[i];

            backtrack();

            akt.pop_back();
            used[i] = false;
        }
    }
}

int main() {
    cin >> s;

    sort(s.begin(), s.end());

    used.assign(s.size(), false);

    backtrack();

    return 0;
}
