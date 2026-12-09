## Training Wizard Apprentices

At the Academy of Wizards, apprentices can learn different spells. However, some spells can only be learned if certain other spells have already been learned.

For example, learning the *Fireball* spell requires *Flame Summoning*, so there is the following dependency between the two spells:

$$\text{Flame Summoning} \rightarrow \text{Fireball}$$

Such a relation means that following the direction of the arrow gives the learning order.

The teachers fear that a contradiction may have appeared among the spell requirements. If there is a sequence of spells that eventually leads back to a spell that was required earlier, then the training cannot begin.

For example, in the case of

$$A \rightarrow B \rightarrow C \rightarrow A$$

the three spells depend on each other, so none of them can be learned first.

### Task

Given $N$ spells and $M$ prerequisite relations. Write a program that decides whether the learning system of the spells is feasible!

The program should print `IGEN` (yes) if the graph is acyclic, i.e. there is no dependency cycle among the spells that would make learning impossible.

The program should print `NEM` (no) if there is at least one cycle.

### Input

The first line of the standard input contains two integers:

$$N \quad M$$

where

- $N$ ($1 \leq N \leq 100\,000$) is the number of spells,

- $M$ ($0 \leq M \leq 200\,000$) is the number of prerequisite relations.

Each of the next $M$ lines contains two integers:

$$a \quad b$$

meaning that learning spell $a$ is required for spell $b$.

The spells are numbered:

$$1,2,\ldots,N$$

### Output

Print a single line.

- `IGEN`, if the dependency system is acyclic.

- `NEM`, if the graph contains a cycle.

### Example

**Input**

``` text
5 5
1 2
2 3
3 4
1 5
5 4
```

**Output**

``` text
IGEN
```

### Explanation

The resulting graph:

$$1 \rightarrow 2 \rightarrow 3 \rightarrow 4$$

and

$$1 \rightarrow 5 \rightarrow 4$$

contains no cycle, so a learning order can be determined.

If, for example, the following relation were also present in the input:

$$4 \rightarrow 2$$

then a cycle would appear:

$$2 \rightarrow 3 \rightarrow 4 \rightarrow 2,$$

so the correct answer would be:

`NEM`
