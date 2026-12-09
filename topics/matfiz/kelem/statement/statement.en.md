## K Elements

You are given $N$ distinct integers. Output all combinations of $K$ elements that can be selected from these numbers.

The order of elements within a combination does not matter, so two selections are different if and only if they differ in at least one element.

Output the combinations in lexicographic order, with the elements of each combination in increasing order.

### Input

The first line contains two integers:

$$N \quad K$$

Here, $N$ is the number of elements and $K$ is the number of elements to select.

The second line contains $N$ distinct integers.

### Output

Output all possible combinations of $K$ elements.

Each combination must appear on a separate line, with its elements in increasing order.

Output the combinations in lexicographic order.

### Constraints

- $1 \leq K \leq N \leq 15$
- The elements are distinct integers.
- The absolute value of each element is at most $10^6$.

### Sample Input

```text
5 3
1 2 3 4 5
```

### Sample Output

```text
1 2 3
1 2 4
1 2 5
1 3 4
1 3 5
1 4 5
2 3 4
2 3 5
2 4 5
3 4 5
```
