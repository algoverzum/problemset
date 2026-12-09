## Paths of the Royal Forest

There are $N$ clearings in the royal forest, connected by bidirectional paths. The foresters want to survey the path network.

If a hiker can start from a clearing and follow the paths so that they return to the same clearing without using any path twice, then the path network contains a cycle.

The foresters want to decide whether the path network is acyclic.

### Task

Given $N$ clearings and $M$ bidirectional paths. Write a program that decides whether the path network contains at least one cycle!

If the graph is acyclic, print the word `IGEN` (yes), otherwise print the word `NEM` (no).

### Input

The first line of the standard input contains two integers:

$$N \quad M$$

where

- $N$ ($1 \le N \le 100\,000$) is the number of clearings,

- $M$ ($0 \le M \le 200\,000$) is the number of paths.

Each of the next $M$ lines contains two integers:

$$u \quad v$$

meaning that there is a bidirectional path between clearings $u$ and $v$.

The clearings are numbered:

$$1,2,\ldots,N.$$

### Output

Print a single line.

- `IGEN`, if the path network is acyclic;

- `NEM`, if it contains at least one cycle.

### Example

**Input**

``` text
5 4
1 2
2 3
3 4
4 5
```

**Output**

``` text
IGEN
```

### Another example

**Input**

``` text
5 5
1 2
2 3
3 4
4 1
4 5
```

**Output**

``` text
NEM
```

### Explanation

In the first example the paths form a tree, so there is no cycle.

In the second example the route

$$1 - 2 - 3 - 4 - 1$$

forms a cycle, so the path network is not acyclic.
