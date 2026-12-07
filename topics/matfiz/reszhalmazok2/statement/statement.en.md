# Subsets with a Given Sum – II. (C++)

You are given an array of $N$ positive integers and a target value $T$. The array may contain duplicate values. Your task is to find all subsets (where the order of elements does not matter) whose elements sum to exactly $T$.

**Important rules:**

- Each array element may be used at most once in a subset.
- Store the elements of each subset in **non-decreasing order**.
- In the final output, the subsets must appear in increasing **lexicographic** (dictionary) order.
- Your solution must not contain duplicate subsets!

## Input

The first line of standard input contains an integer $N$, the number of elements in the array.

The second line contains $N$ space-separated positive integers: the elements of the array.

The third line contains a single integer $T$, the target sum.

**Constraints:**

- $1 \le N \le 100$
- $1 \le A[i] \le 50$
- $1 \le T \le 100$
- The number of solutions is guaranteed to be at most $10^5$.

## Output

Output all subsets whose elements sum to $T$ to standard output. Print each subset on a separate line, with its elements separated by spaces.

If there is no valid subset, output a single line containing:

```text
Nincs megoldas
```

## Example

### Sample Input

```text
7
10 1 2 7 6 1 5
8
```

### Sample Output

```text
1 1 6
1 2 5
1 7
2 6
```

## Explanation

The input array is $[10, 1, 2, 7, 6, 1, 5]$, and the target sum is $T = 8$.

The subsets whose elements sum to $8$ are:

- $[1, 1, 6]$ (the first and second occurrences of 1, and the 6)
- $[1, 2, 5]$ (one of the 1s, the 2, and the 5)
- $[1, 7]$ (one of the 1s and the 7)
- $[2, 6]$ (the 2 and the 6)

The subset $[10]$ is not valid because $10 > 8$. The subsets appear in increasing lexicographic order. No subset appears twice, even though the array contains two occurrences of 1.

