## Painting a Fence

You are given a fence of length $L$ and $N$ cans of paint. For each can, you know its color and how many meters of fence can be painted using the entire can.

Each can may be used at most once, and if a can is selected, its entire contents must be used.

Determine which cans can paint exactly the full length of the fence while using as few cans as possible.

If several solutions use the same number of cans, choose the one whose sequence of selected can indices, sorted in increasing order, is lexicographically smallest.

If no selection covers exactly the length of the fence, output:

```text
NINCS MEGOLDAS
```

### Input

The first line contains two integers, $L$ and $N$, where $L$ is the length of the fence and $N$ is the number of available cans of paint.

Each of the next $N$ lines describes one can, with its data separated by a space:

$$length \quad color$$

The length is a positive integer, and the color is a string.

### Output

If there is no solution, output a single line:

```text
NINCS MEGOLDAS
```

Otherwise, first output the number of selected cans.

On the following lines, output the length and color of each selected can, in the order in which the cans appear in the input.

If several optimal solutions exist, output the cans corresponding to the lexicographically smallest index sequence, as described above.

### Constraints

- $1 \leq L \leq 1000$
- $1 \leq N \leq 30$
- The length associated with each can is a positive integer.

### Sample Input

```text
100 7
30 kek
40 sarga
10 feher
80 zold
30 zold
20 smaragd
50 szurke
```

### Sample Output

```text
2
80 zold
20 smaragd
```
