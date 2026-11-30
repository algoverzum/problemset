#!/usr/bin/env python3
# @check-accepted: *

n = int(input())
p = [int(x) for x in input().split()]
maxi = p[0]
for i in range(1, n):
    if p[i] > maxi:
        maxi = p[i]
second = 0
for i in range(n):
    if p[i] != maxi and p[i] > second:
        second = p[i]
print(second)
