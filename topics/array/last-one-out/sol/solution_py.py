#!/usr/bin/env python3
# @check-accepted: *

n, m = map(int, input().split())
children = list(range(1, n + 1))
# index of the child who leaves next (counting starts at children[0])
idx = 0
order = []
while len(children) > 1:
    idx = (idx + m - 1) % len(children)
    # after popping, idx already points to the next child in the circle
    order.append(children.pop(idx))
print(*order)
print(children[0])
