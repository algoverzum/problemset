#!/usr/bin/env python3
# @check-wrong-answer: *

# Off-by-one: counting starts one child too late (the first child counted is not child 1).
n, m = map(int, input().split())
children = list(range(1, n + 1))
idx = 0
order = []
while len(children) > 1:
    idx = (idx + m) % len(children)
    order.append(children.pop(idx))
print(*order)
print(children[0])
