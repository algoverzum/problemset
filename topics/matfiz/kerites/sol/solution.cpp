#include <bits/stdc++.h>
using namespace std;

struct Festek {
    int hossz;
    string szin;
};

int L, N;
vector<Festek> festekek;

vector<int> aktualis; // a kiválasztott dobozok sorszámai (növekvő sorrendben)
vector<int> legjobb;  // az eddigi legjobb megoldás (üres: még nincs)

// Előfeldolgozás a vágásokhoz (az i. indextől a végéig):
//   hatralevo[i]: a hátralévő dobozok összhossza
//   maxhossz[i] : a hátralévő dobozok közül a leghosszabb
//   elerheto[i] : az s. bit akkor 1, ha az i..N-1 dobozok
//                 valamely részhalmazával pontosan s hossz festhető
vector<int> hatralevo;
vector<int> maxhossz;
vector<bitset<1001>> elerheto;

void backtrack(int index, int osszeg) {
    // Elértük a megfelelő hosszúságot. A keresés sorrendje és a
    // lenti korlát miatt ez biztosan jobb az eddigi legjobbnál.
    if (osszeg == L) {
        legjobb = aktualis;
        return;
    }

    // Elfogytak a lehetőségek
    if (index == N)
        return;

    int hiany = L - osszeg;

    // 1. vágás: a hátralévő festékekkel sem érhető el a cél
    if (hatralevo[index] < hiany)
        return;

    // 2. vágás: a hiányzó rész pontosan nem rakható ki
    if (!elerheto[index][hiany])
        return;

    // 3. vágás: legalább ennyi doboz kell még, és így nem lennénk
    // jobbak (kevesebb dobozosak) az eddigi legjobb megoldásnál
    if (!legjobb.empty()) {
        int kell = (hiany + maxhossz[index] - 1) / maxhossz[index];
        if ((int)aktualis.size() + kell >= (int)legjobb.size())
            return;
    }

    // 1. döntés: használjuk az aktuális dobozt (ha nem lógunk túl)
    if (osszeg + festekek[index].hossz <= L) {
        aktualis.push_back(index);
        backtrack(index + 1, osszeg + festekek[index].hossz);
        aktualis.pop_back();
    }

    // 2. döntés: nem használjuk az aktuális dobozt
    backtrack(index + 1, osszeg);
}

int main() {
    cin >> L >> N;
    festekek.resize(N);
    for (int i = 0; i < N; i++)
        cin >> festekek[i].hossz >> festekek[i].szin;

    // A vágásokhoz szükséges értékek kiszámítása hátulról
    hatralevo.assign(N + 1, 0);
    maxhossz.assign(N + 1, 0);
    elerheto.assign(N + 1, bitset<1001>());
    elerheto[N][0] = 1; // 0 hossz mindig elérhető

    for (int i = N - 1; i >= 0; i--) {
        int h = festekek[i].hossz;
        hatralevo[i] = hatralevo[i + 1] + h;
        maxhossz[i] = max(maxhossz[i + 1], h);
        // vagy nem használjuk az i. dobozt, vagy igen (eltolás h-val)
        elerheto[i] = elerheto[i + 1] | (elerheto[i + 1] << h);
    }

    backtrack(0, 0);

    if (legjobb.empty()) {
        cout << "NINCS MEGOLDAS\n";
    } else {
        cout << legjobb.size() << "\n";
        for (int index : legjobb)
            cout << festekek[index].hossz << " " << festekek[index].szin
                 << "\n";
    }
    return 0;
}
