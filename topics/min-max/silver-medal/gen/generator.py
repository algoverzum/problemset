#!/usr/bin/env python3

from limits import *
from sys import argv, exit, stderr
import os
from random import random, randint, choice, sample, shuffle, seed
from inspect import signature

usage = """Generator for "silver-medal".

Parameters:
* N (array length)
* V (maximum value)
* mult (how many times the maximum appears)
* order (0: shuffled, 1: descending, 2: ascending)
* S (seed)

Constraint:
* 2 <= N <= %d
* 2 <= V <= %d
* 1 <= mult <= N - 1
* 0 <= order <= 2
""" % (
    MAX_N,
    MAX_V,
)


def run(N, V, mult, order):
    for row in reversed(usage.split("\n")[:-1]):
        if row[0] != "*":
            break
        assert eval(row[2:]), row[2:]

    rest = [randint(1, V - 1) for _ in range(N - mult)]
    M = randint(max(rest) + 1, V)
    A = rest + [M] * mult

    if order == 0:
        shuffle(A)
    elif order == 1:
        A.sort(reverse=True)
    else:
        A.sort()

    print(N)
    print(*A)


if __name__ == "__main__":
    num_args = len(signature(run).parameters) + 2
    if len(argv) != num_args:
        print("Got %d parameters, expecting %d" % (len(argv), num_args), file=stderr)
        print(usage, file=stderr)
        exit(1)

    def tryconv(x):
        for t in [int, float, str]:
            try:
                return t(x)
            except:
                pass

    *args, S = map(tryconv, argv[1:])
    seed(S)
    run(*args)
