// @check-accepted: *
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> children(n);
    for (int i = 0; i < n; i++) {
        children[i] = i + 1;
    }
    // index of the child who leaves next (counting starts at children[0])
    int idx = 0;
    while (children.size() > 1) {
        idx = (idx + m - 1) % children.size();
        cout << children[idx] << (children.size() > 2 ? " " : "\n");
        // after erasing, idx already points to the next child in the circle
        children.erase(children.begin() + idx);
    }
    cout << children[0] << "\n";
}
