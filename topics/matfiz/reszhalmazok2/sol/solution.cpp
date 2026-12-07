#include <algorithm>
#include <fstream>
#include <iostream>
#include <vector>

using namespace std;

void backtrack(int start, vector<int> &candidates, int target,
               vector<int> &current, vector<vector<int>> &result) {
    // Ha elértük a célt, elmentjük a megoldást
    if (target == 0) {
        result.push_back(current);
        return;
    }

    // Ha túlléptük, ezt az ágat nem vizsgáljuk tovább (METSZÉS 1)
    if (target < 0) {
        return;
    }

    int prev = -1;
    for (int i = start; i < candidates.size(); i++) {
        // Duplikátumok kihagyása (METSZÉS 2) - continue nélkül
        if (candidates[i] != prev) {
            // Ha az aktuális elem már nagyobb, mint a maradék cél,
            // a többi elem is nagyobb (rendezés miatt) -> kilépünk (METSZÉS 3)
            if (candidates[i] > target) {
                break;
            }

            // Választás
            current.push_back(candidates[i]);

            // Rekurzív hívás: i+1, mert minden elemet csak egyszer
            // használhatunk
            backtrack(i + 1, candidates, target - candidates[i], current,
                      result);

            // Visszalépés
            current.pop_back();

            // Az aktuális érték beállítása az előzőnek a duplikátumok
            // kihagyásához
            prev = candidates[i];
        }
    }
}

int main() {

    int N;
    cin >> N;
    vector<int> candidates(N);
    for (int i = 0; i < N; i++) {
        cin >> candidates[i];
    }

    int T;
    cin >> T;
    // Rendezés: lehetővé teszi a metszést és a lexikografikus sorrendet
    sort(candidates.begin(), candidates.end());
    vector<int> current;
    vector<vector<int>> result;

    backtrack(0, candidates, T, current, result);

    if (result.empty()) {
        cout << "Nincs megoldas" << endl;
    } else {
        for (const auto &subset : result) {
            for (int i = 0; i < subset.size(); i++) {
                cout << subset[i];
                if (i < subset.size() - 1) {
                    cout << " ";
                }
            }
            cout << endl;
        }
    }
    return 0;
}
