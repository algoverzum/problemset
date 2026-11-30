## Silver Medal
A space pilot competition was held at the Mars base with $N$ pilots taking part. Each of them received an integer score for their performance. Everyone who scored the most points gets a gold medal - if several pilots are tied for first place, all of them do. The silver medal goes to those who scored the most points after the gold medalists, that is, whose score is the largest among the scores that are not equal to the best score.

The organizers would like to engrave the score on the silver medals. Help them: how many points did the silver medalist score?

Not everyone scored the same number of points, so there is definitely a silver medalist.

### Input
The first line of the input contains a single integer $N$ - the number of pilots. The second line contains $N$ integers separated by spaces, the scores of the pilots ($P_1, P_2, \ldots, P_N$).

### Output
You have to print a single number: the score of the silver medalist.

### Constraints
* $2 \le N \le 100$
* $1 \le P_i \le 1000$
* Not all $P_i$ are equal.

### Example input
    6
    4 9 2 9 7 1

### Example output
    7

### Explanation of the example
The highest score is 9, which was achieved by two pilots, so both of them get a gold medal. The scores of the others are 4, 2, 7 and 1, and the largest of these is 7, so the silver medalist scored 7 points.
