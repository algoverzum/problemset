// @check-accepted: *
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> p(n);
    for (int i = 0; i < n; i++) {
        cin >> p[i];
    }
    int maxi = p[0];
    for (int i = 1; i < n; i++) {
        if (p[i] > maxi) {
            maxi = p[i];
        }
    }
    int second = 0;
    for (int i = 0; i < n; i++) {
        if (p[i] != maxi && p[i] > second) {
            second = p[i];
        }
    }
    cout << second << "\n";
    return 0;
}
