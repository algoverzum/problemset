#include <bits/stdc++.h>
using namespace std;

int N;
string aktualis;

void backtrack(int nyito, int csuko) {
    if (aktualis.size() == 2 * N) {
        cout << aktualis << "\n";
        return;
    }

    // Nyitó zárójel választása
    if (nyito < N) {
        aktualis.push_back('(');
        backtrack(nyito + 1, csuko);
        aktualis.pop_back();
    }

    // Csukó zárójel választása
    // Csak akkor lehet, ha nem lesz több csukó, mint nyitó
    if (csuko < nyito) {
        aktualis.push_back(')');
        backtrack(nyito, csuko + 1);
        aktualis.pop_back();
    }
}

int main() {
    cin >> N;
    backtrack(0, 0);
    return 0;
}
