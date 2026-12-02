# Task II – The King's Watchtowers (C++)

The king has reviewed all possible guard assignments and wants to choose the one in which the greatest possible number of towers are guarded.

Your task is to determine a guard assignment

- in which no forbidden pair of towers appears together;

- which contains as many towers as possible.

If several maximum guard assignments exist, output the **lexicographically smallest** one.

When comparing two guard assignments, the one with the smaller tower number at the first position where they differ is considered lexicographically smaller. If one is a prefix of the other, the shorter one is considered smaller.

## Input

The first line of standard input contains two integers, $N$ and $M$, where

- $N$ is the number of watchtowers,

- $M$ is the number of forbidden tower pairs.

Each of the next $M$ lines contains two integers, $a$ and $b$, meaning that towers $a$ and $b$ cannot be guarded at the same time.

**Constraints**

- $1 \le N \le 25$

- $0 \le M \le 100$

## Output

On the first line, output the size of the maximum guard assignment.

On the second line, output the numbers of the selected towers in increasing order.

## Example

### Input

``` text
6 5
1 2
1 4
2 3
3 6
5 6
```

### Output

``` text
3
1 3 5
```

## Explanation

In the example, no valid guard assignment has more than three towers. There are four valid assignments with three elements: $\{1, 3, 5\}$, $\{2, 4, 5\}$, $\{2, 4, 6\}$ and $\{3, 4, 5\}$. Among these, $\{1, 3, 5\}$ is lexicographically smallest, so this is the one to output.

