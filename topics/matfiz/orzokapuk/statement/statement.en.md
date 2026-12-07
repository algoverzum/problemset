# Guardian Gates (C++)

In the Kingdom of Numbers, every possible ordering represents a route through the Royal Garden.

However, only sequences approved by the Guardian Gates may enter the garden. Each gate enforces a rule: it checks whether the ordering being formed is "in harmony" with the laws of the kingdom.

As you move forward and append more numbers, you reach another gate at every step. If a gate determines that the current partial ordering can no longer be extended into a valid route, it will not let you pass: you must turn back and search for another route.

Your goal is to find every complete route that passes through all the Guardian Gates and reaches the end of the garden without breaking any rule.

The key to success is not to try every route, but to recognize dead ends before following them all the way.

- Each number must be used exactly once.
- Two equal values must not be adjacent in the permutation.
- Every adjacent pair in the permutation must satisfy the following condition: the first element is less than or equal to the second, OR the absolute difference between them is at least $K$.

Formally, a permutation $p_1, p_2, \dots, p_N$ is accepted if, for every $1 \le i < N$:

$$p_i \neq p_{i+1} \quad \text{and} \quad (p_i \le p_{i+1} \;\; \lor \;\; |p_i - p_{i+1}| \ge K)$$

**Important:**

- Elements with equal values but different indices are separate elements (so each can be used).
- Output the permutations in increasing lexicographic order.
- The same permutation must not appear more than once in the output.

## Input

The first line contains $N$ and $K$.

The second line contains $N$ integers.

**Constraints:**

- $1 \le N \le 10$
- $1 \le K \le 100$
- $1 \le A[i] \le 100$
- The number of valid permutations is guaranteed to be at most $10^5$.

## Output

Output all valid permutations, one per line, with their elements separated by spaces.

If there is no solution, output the following text:

```text
Nincs megoldas
```

## Example

### Input

```text
4 3
1 3 5 2
```

### Output

```text
1 2 3 5
1 3 5 2
1 5 2 3
2 3 5 1
2 5 1 3
3 5 1 2
5 1 2 3
```

## Explanation

The sorted input is $1, 2, 3, 5$, and $K = 3$. An adjacent pair is allowed if it is increasing or if the decrease is at least $3$. Thus, the number $3$ can only be followed by a larger number (a decrease would be at most $2$), whereas $5$ may be followed by either $1$ or $2$. For example, `2 5 3 1` is invalid because the decrease $5 \to 3$ is only $2$.

## Note

Solve the problem using backtracking.

A naive solution would generate every permutation and check it only when complete ($O(N \cdot N!)$; for $N = 10$, there are $10! = 3\,628\,800$ permutations), so it is worth applying **pruning**: discard invalid partial permutations immediately.

## Hint 1

Build the permutation step by step, checking the conditions at every step.

## Hint 2

If a partial permutation already violates the adjacency condition, prune the branch immediately.

## Hint 3

Sorting the input can help ensure lexicographic order.

## Hint 4

Take care when handling equal values: although they occur at different indices, they would produce the same permutation multiple times. Therefore, try each distinct value only once at each recursion level (remember the last value tried at that level). This avoids having to search for duplicates among completed permutations.
