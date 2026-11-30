#!/usr/bin/env python3
# @check-wrong-answer: *

# Wrong: the second-to-last element after sorting is the maximum again
# whenever the maximum appears more than once.
n = int(input())
a = sorted(int(x) for x in input().split())
print(a[-2])
