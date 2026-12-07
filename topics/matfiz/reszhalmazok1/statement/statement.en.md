# Subsets with a Given Sum – I. (Python)

## Note

In this problem, pruning plays a particularly important role, as it significantly reduces the search space explored when generating subsets.

You are given an array of $N$ positive integers and a target value $T$. The array may contain duplicate values.

Your task is to find all subsets whose elements sum to exactly $T$, using efficient backtracking.

Pay particular attention to **pruning techniques**, as a naive traversal will not finish within the time limit.

**Important rules:**

- Each array element may be used at most once in a subset.
- The elements of each subset must appear in **non-decreasing order**. (Since values may be repeated, a subset may contain equal values, such as `1 1 6`.)
- Output the subsets in **lexicographic order**.
- Do not output the same subset twice, even if the input contains duplicate values.

## Input

The first line of standard input contains an integer $N$.

The second line contains $N$ positive integers.

The third line contains the target sum $T$.

**Constraints:**

- $1 \le N \le 100$
- $1 \le A[i] \le 50$
- $1 \le T \le 100$
- The number of solutions is guaranteed to be at most $10^5$.

## Output

Output all valid subsets, one per line, with their elements separated by spaces.

If there is no solution, output the following text:

```text
Nincs megoldas
```

## Example

### Input

```text
7
10 1 2 7 6 1 5
8
```

### Output

```text
1 1 6
1 2 5
1 7
2 6
```

## Solution Notes

An efficient solution requires backtracking optimized with pruning at several levels:

- If the current partial sum exceeds $T$, the branch cannot be continued.
- After sorting the input, if an element is greater than the remaining target sum, all subsequent elements can be skipped.
- Skip duplicate values at the same recursion level to avoid duplicate subsets.

