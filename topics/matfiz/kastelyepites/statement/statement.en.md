## Building the Castle

The king wants to have a new castle built. The construction consists of $N$ different work phases. Some phases can only start once certain other phases have been completed.

For example, the roof can only be built once the walls are finished.

The site manager wants to determine a possible execution order of the phases such that all prerequisites are satisfied.

It is guaranteed that the prerequisites are consistent, i.e. the graph is acyclic, and also that they are such that exactly one valid execution order exists.

### Task

Given $N$ work phases and $M$ prerequisite relations.

Write a program that determines a valid execution order!

### Input

The first line of the standard input contains two integers:

$$N \quad M$$

where

- $1 \le N \le 100\,000$ is the number of work phases,

- $0 \le M \le 200\,000$ is the number of prerequisites.

Each of the next $M$ lines contains two integers:

$$u \quad v$$

meaning that work phase $u$ must be completed before work phase $v$.

The work phases are numbered:

$$1,2,\ldots,N.$$

### Output

Print an order in which every work phase appears exactly once and every prerequisite is satisfied.

### Example

**Input**

``` text
6 5
1 2
2 3
3 4
4 5
5 6
```

**Output**

``` text
1 2 3 4 5 6
```

### Explanation

The given prerequisites form a simple chain:

$$1 \rightarrow 2 \rightarrow 3 \rightarrow 4 \rightarrow 5 \rightarrow 6$$

Only work phase 1 can be started first, because every other phase has a prerequisite.

After that, exactly one next phase becomes available at each step:

$$1,\ 2,\ 3,\ 4,\ 5,\ 6$$

Therefore the work has exactly one possible execution order.
