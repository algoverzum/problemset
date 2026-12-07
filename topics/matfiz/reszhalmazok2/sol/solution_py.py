import sys


def backtrack(start, candidates, target, current, result):
    # Ha elértük a célt, elmentjük a megoldást
    if target == 0:
        result.append(current[:])  # másolatot mentünk!
        return

    # Ha túlléptük, ezt az ágat nem vizsgáljuk tovább (METSZÉS 1)
    if target < 0:
        return

    prev = -1
    for i in range(start, len(candidates)):
        # Duplikátumok kihagyása (METSZÉS 2) - continue nélkül
        if candidates[i] != prev:
            # Ha az aktuális elem már nagyobb, mint a maradék cél,
            # a többi elem is nagyobb (rendezés miatt) -> kilépünk (METSZÉS 3)
            if candidates[i] > target:
                break

            # Választás
            current.append(candidates[i])

            # Rekurzív hívás: i + 1, mert minden elemet csak egyszer használhatunk
            backtrack(i + 1, candidates, target - candidates[i], current, result)

            # Visszalépés
            current.pop()

            # Az aktuális érték beállítása az előzőnek a duplikátumok kihagyásához
            prev = candidates[i]


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    candidates = [int(x) for x in data[1 : 1 + N]]
    T = int(data[1 + N])

    # Rendezés: lehetővé teszi a metszést és a lexikografikus sorrendet
    candidates.sort()
    current = []
    result = []

    backtrack(0, candidates, T, current, result)

    if not result:
        print("Nincs megoldas")
    else:
        print("\n".join(" ".join(map(str, subset)) for subset in result))


main()
