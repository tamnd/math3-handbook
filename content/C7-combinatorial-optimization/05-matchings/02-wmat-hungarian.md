---
title: Two sides
---

Four persons share four jobs. Each person gets one job, and the table says how many hours each person needs for each job.

| | a | b | c | d |
| --- | --- | --- | --- | --- |
| 1 | 3 | 1 | 4 | 2 |
| 2 | 3 | 3 | 1 | 4 |
| 3 | 7 | 2 | 3 | 1 |
| 4 | 7 | 1 | 5 | 3 |

Try to find an assignment with few hours in total. If the persons choose one after the other, then 1 takes b, 2 takes c, 3 takes d, and 4 must take a. This costs $1 + 1 + 1 + 7 = 10$ hours. The persons 1 and 4 both want job b, and it is not clear who should get it.

This is a cheapest perfect matching in a [[bipartite-graph|bipartite graph]]: the persons are on one side and the jobs on the other. It is also a [[transportation-problem|transportation problem]] in which each supply and each demand is 1.

## Prices

Imagine an agency that offers to do all the work. It asks the price $u_i$ for the time of person $i$ and the price $v_j$ for job $j$, and both prices are in hours. Person $i$ and job $j$ would leave the agency if they could do better together. So the agency needs
$$ u_i + v_j \le c_{ij} \qquad \text{for each allowed pair } ij . $$ {#eq:wmat-prices}
Add this over the pairs of an assignment. Each person and each job is there once. So each assignment costs at least $\sum_i u_i + \sum_j v_j$. This is the argument with the circles again, only with two sorts of points.

::: figure fig:wmat-prices {fig=c7-wmat-prices width=0.75}
The table of hours with a price at each row and at each column. A place has a frame when the two prices give exactly the number in it. The filled places form an assignment.
:::

@fig:wmat-prices has prices with the sum $3 + 1 + 2 + 3 + 0 - 2 + 0 - 1 = 6$. For example, the pair 3b has $2 - 2 = 0 \le 2$. The filled places are 1a, 2c, 3d and 4b, with the cost $3 + 1 + 1 + 1 = 6$. So 6 hours is the least cost.

Again we call a pair *tight* if @eq:wmat-prices is an equality for it. The number $c_{ij} - u_i - v_j$ is the *slack* of the pair. An assignment of tight pairs has the cost of all prices together, so it is a cheapest one. This gives a plan: keep prices that fulfill @eq:wmat-prices, keep a matching of tight pairs, and make the matching larger. If the tight pairs do not suffice, change the prices so that a new pair becomes tight.

## One phase by hand

We start with the prices $v_j = 0$ and $u_i = \min_j c_{ij}$. In the table this is $u = (1, 1, 1, 1)$, and the tight pairs are 1b, 2c, 3d and 4b. The first three persons take 1b, 2c and 3d. Person 4 is still free. @fig:wmat-hungarian shows what happens now.

::: figure fig:wmat-hungarian {fig=c7-wmat-hungarian width=1.0}
The phase of person 4. Matched pairs are thick, other tight pairs are thin, and the pair that becomes tight next is dashed. The persons and jobs in the tree are filled, and the numbers are the prices. In the last panel job a is free, and the matching changes along the path 4, b, 1, a.
:::

1. Person 4 has only one tight pair, 4b, and b belongs to person 1. So the tree has the persons $P = \{4, 1\}$ and the job $J = \{b\}$. No other pair at 4 or 1 is tight.
2. The persons in $P$ raise their prices by the same $\varepsilon$, and the job in $J$ lowers its price by $\varepsilon$. The tight pairs 4b and 1b stay tight. The smallest slack of a pair between $P$ and the other jobs is $2 - 1 - 0 = 1$, at the pair 1d. With $\varepsilon = 1$ we get $u = (2, 1, 1, 2)$ and $v = (0, -1, 0, 0)$, and 1d is tight.
3. Job d belongs to person 3. Now $P = \{4, 1, 3\}$ and $J = \{b, d\}$. The smallest slack is $3 - 2 - 0 = 1$, at the pair 1a. With $\varepsilon = 1$ again we get $u = (3, 1, 2, 3)$ and $v = (0, -2, 0, -1)$.
4. Job a is free, and we got there from person 1, who has b, and b was reached from person 4. So person 1 moves to job a, and person 4 takes b.

These are the prices of @fig:wmat-prices. The path 4, b, 1, a is an [[augmenting-path|augmenting path]] of tight pairs.

## The method

Now we write this down for $n$ persons, $n$ jobs and real costs. Some pairs may be forbidden. If a graph has parallel edges, keep the cheapest one of them.

::: algorithm alg:wmat-hungarian (Hungarian method) {lean="none: checked by the Go tests"}
1. put $v_j = 0$ and $u_i = \min_j c_{ij}$, and start with the empty matching; if person $i$ has no allowed pair, return $P = \{i\}$
2. while a person $s$ is free, start a phase with $P = \{s\}$ and $J = \emptyset$
3. $\quad$ let $\varepsilon$ be the smallest slack of an allowed pair $ij$ with $i \in P$ and $j \notin J$; if there is no such pair, return $P$
4. $\quad$ add $\varepsilon$ to $u_i$ for $i \in P$, and subtract $\varepsilon$ from $v_j$ for $j \in J$
5. $\quad$ take a pair $ij$ with $i \in P$, $j \notin J$ that has the slack 0 now; write $i$ at $j$ and put $j$ into $J$
6. $\quad$ if $j$ belongs to a person, put this person into $P$ and go to step 3
7. $\quad$ otherwise go back from $j$ to $s$: give $j$ to the person written at it, then do the same with the job that this person had, until $s$ has a job
8. return the matching and the prices
:::

This is the **Hungarian method**. Harold Kuhn chose the name, since the idea of the proof comes from the work of Kőnig and Egerváry.

::: theorem thm:wmat-egervary (Egerváry's theorem with the algorithm) {lean="none: the statement is about an algorithm and its number of steps"}
Let $n$ persons and $n$ jobs have a real cost $c_{ij}$ for each allowed pair. @alg:wmat-hungarian stops after at most $n$ phases with one of two answers.

1. An assignment and prices that fulfill @eq:wmat-prices, with equality for each pair of the assignment. Then the assignment is a cheapest one, and
$$ \min_M \sum_{ij \in M} c_{ij} = \max \Bigl\{ \sum_i u_i + \sum_j v_j : u_i + v_j \le c_{ij} \text{ for each allowed pair } ij \Bigr\} . $$ {#eq:wmat-egervary}
2. A set $P$ of persons who have allowed pairs with fewer than $\lvert P \rvert$ jobs. Then there is no assignment.

If all costs are integers, then all prices are integers at each step. The method takes $O(n^3)$ steps, where a step is an addition, a comparison or an assignment of a number.
:::

::: proof
*The invariants.* We claim that three things hold after each step: the prices fulfill @eq:wmat-prices, each pair of the matching is tight, and so is each pair $ij$ where $i$ is written at $j \in J$. They hold at the start. Each person in $P$ other than $s$ came in together with its job in $J$. So a pair of the matching has both ends in the tree or none. A written pair has both ends in the tree. In step 4 a pair with both ends in the tree keeps its slack, since $+\varepsilon$ and $-\varepsilon$ cancel. A pair with no end in the tree does not change. If only the job is in $J$, the slack grows by $\varepsilon$. If only the person is in $P$, the slack falls by $\varepsilon$, and by the choice of $\varepsilon$ it does not become negative.

*A phase ends.* Step 5 finds a pair, since a pair with the smallest slack has the slack 0 after step 4. Each round puts a new job into $J$, so there are at most $n$ rounds.

*A free job.* In step 7 the path from $j$ back to $s$ changes between written pairs and pairs of the matching. All of them are tight. After the exchange all persons who had a job have one, and $s$ has one too. So the matching has one more pair, and there are at most $n$ phases. At the end the assignment has the cost $\sum_i u_i + \sum_j v_j$. By the addition of @eq:wmat-prices, no assignment costs less and no other prices have a larger sum. This is part 1.

*No pair in step 3.* The set $P$ has the person $s$ and the persons of the jobs in $J$. So $\lvert P \rvert = \lvert J \rvert + 1$. If there is no pair between $P$ and the other jobs, then the persons in $P$ have allowed pairs only with jobs in $J$. These are too few jobs, and by the easy half of @thm:hall there is no assignment.

*Integers.* The start prices are integers, each slack is an integer, and so is each $\varepsilon$.

*The time.* For each job $j \notin J$ we keep the smallest slack of a pair between $P$ and $j$, and the person that has it. When a person comes into $P$, we compare $n$ new slacks with the stored ones. We find $\varepsilon$ among at most $n$ numbers. After a change we subtract $\varepsilon$ from the stored numbers. So each round takes $O(n)$ steps, a phase $O(n^2)$, and all phases $O(n^3)$.
:::

Without the stored slacks each round would look at all pairs between $P$ and the other jobs. That gives $O(n^4)$ steps. Here is the heart of a round in the program. The number `None` stands for a forbidden pair.

```go file=examples/C7/matching/hungarian.go region=round-of-prices
i := tree[len(tree)-1] // the new person makes some slacks smaller
next := -1
for k := range n {
    if in[k] {
        continue
    }
    if c[i][k] < None && c[i][k]-u[i]-v[k] < slack[k] {
        slack[k], from[k] = c[i][k]-u[i]-v[k], i
    }
    if slack[k] < None && (next < 0 || slack[k] < slack[next]) {
        next = k
    }
}
if next < 0 {
    return nil, nil, nil, tree, log // Hall: the tree knows only the jobs in it
}
by := slack[next]
for _, i := range tree {
    u[i] += by
}
for k := range n {
    if in[k] {
        v[k] -= by
    } else if slack[k] < None {
        slack[k] -= by
    }
}
j, in[next] = next, true
```

What do the prices say when there is no assignment? In that case step 4 is allowed for *each* $\varepsilon > 0$. The sum of the prices grows by $\varepsilon \lvert P \rvert - \varepsilon \lvert J \rvert = \varepsilon$. So the prices have no largest sum. This is how a dual program says that the other program has no solution.

## The linear program

Let $x_{ij}$ be 1 if person $i$ gets job $j$, and 0 otherwise. The relaxation is to minimize $\sum c_{ij} x_{ij}$ subject to
$$ \sum_j x_{ij} = 1 \ \text{ for each } i, \qquad \sum_i x_{ij} = 1 \ \text{ for each } j, \qquad x_{ij} \ge 0 . $$
Its dual by @prop:pldy-duality has a free variable for each equation. The dual is to maximize $\sum_i u_i + \sum_j v_j$ subject to @eq:wmat-prices. In @prop:lpsx-transport-dual the letters $w_i = -u_i$ stand for the same prices. The theorem says more than duality: there is an optimal solution of the relaxation with entries 0 and 1. So the relaxation has no gap in a bipartite graph. For integer costs there is even an integer solution of the dual. Chapter 4 finds the general reason for this in the matrix of the program.

::: pitfall pit:wmat-prices (Prices below zero)
Job b has the price $-2$ in the example. This is no mistake, since the variables are free. Add a number $t$ to all $v_j$ and subtract it from all $u_i$: nothing changes in @eq:wmat-prices or in the sum. So you can make all $v_j$ nonnegative. But you cannot always make all prices nonnegative. Let person 1 need 0 hours for a and for b, let 2 and 3 need 0 hours for c, and let all other pairs cost 1. If no price is negative, then all prices are 0. But each assignment costs at least 1, since 2 and 3 cannot both have c.
:::

::: check chk:wmat-hungarian
1. In the example, which pairs are tight at the end? Is there a second assignment with 6 hours?
2. Find prices with the sum 1 for the table in the pitfall.
3. All costs of person 2 go up by 5. How do the prices and the best assignment change?
4. In which rounds of the example is $\varepsilon = 0$? What does the method gain in such a round?
:::
