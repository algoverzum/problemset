## Parentheses

A natural number is entered from the keyboard. Generate all strings that contain exactly $N$ opening parentheses and $N$ closing parentheses and form a valid parenthesis sequence.

A parenthesis sequence is valid if every prefix contains at least as many opening parentheses as closing parentheses, and the total numbers of opening and closing parentheses are equal.

Output the solutions in lexicographic order.

### Input

The only line of input contains an integer:

$$N$$

### Output

Output all possible valid parenthesis sequences, one solution per line.

### Constraints

- $1 \leq N \leq 12$
- The length of each string is $2N$.

### Sample Input

```text
3
```

### Sample Output

```text
((()))
(()())
(())()
()(())
()()()
```
