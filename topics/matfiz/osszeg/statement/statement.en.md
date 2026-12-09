## Forming a Sum

You are given $N$ distinct positive integers. Each number may be used any number of times.

Find all combinations whose elements sum to exactly $M$.

The elements of each combination must appear in non-decreasing order, and each combination must be output exactly once.

### Input

The first line contains two integers:

$$N \quad M$$

The second line contains $N$ distinct positive integers.

### Output

Output all combinations whose elements sum to exactly $M$.

The elements of each combination must appear in non-decreasing order, with each combination on a separate line.

Output the combinations in lexicographic order.

### Constraints

- $1 \le N \le 15$
- $1 \le M \le 100$
- All numbers are positive.
- The numbers in the input are distinct.

### Sample Input

```text
3 7
5 2 3
```

### Sample Output

```text
2 2 3
2 5
```
