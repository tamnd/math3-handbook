---
title: Few fractions at a corner
---

Two machines must do four jobs. A job runs on one machine, and the machines are different: the table has the hours. When can all work be finished, at the earliest?

| | Job 1 | Job 2 | Job 3 | Job 4 |
| --- | ---: | ---: | ---: | ---: |
| Machine 1 | 4 | 6 | 2 | 6 |
| Machine 2 | 7 | 7 | 7 | 5 |

In general there are $m$ machines and $n$ jobs, and $p_{ij} \ge 0$ is the time of the job $j$ on the machine $i$. The times are integers. We may leave out pairs that are impossible, but each job has at least one possible machine. The *makespan* of a plan is the largest load of a machine, and we want a plan with the smallest makespan $\operatorname{opt}$. This problem is NP-hard.

## The right program

The first idea for a program is to minimize $T$ subject to loads of at most $T$. This is too weak. One job that takes $m$ hours on each of $m$ machines can be split into $m$ equal parts. Then each machine works one hour, and $T = 1$, though the job needs $m$ hours. A job that takes more than $T$ hours cannot be part of a plan with the makespan $T$. So we forbid such pairs. For a given integer $T$ we ask for a solution of
$$ \sum_i x_{ij} = 1 \ \text{ for each job } j, \qquad \sum_j p_{ij} x_{ij} \le T \ \text{ for each machine } i, \qquad x \ge 0 , $$ {#eq:lpro-jobs}
where only the pairs with $p_{ij} \le T$ have an unknown. A plan with the makespan $\operatorname{opt}$ is a solution for $T = \operatorname{opt}$. If $T$ has a solution, then so has $T + 1$. So let $T^*$ be the smallest integer with a solution. We have $T^* \le \operatorname{opt}$.

For our jobs $T^* = 9$. The jobs 1 and 3 go to the machine 1. The jobs 2 and 4 are split: $\frac14$ on the machine 1 and $\frac34$ on the machine 2. The loads are $4 + 2 + \frac14 (6 + 6) = 9$ and $\frac34 (7 + 5) = 9$. Only two jobs are split. This is no accident if we take a corner.

## The graph of the split jobs

For a solution $x$ draw a graph $B$. Its vertices are the jobs and the machines, and $ij$ is an edge if $x_{ij} > 0$. A job with one edge is *whole*, and a job with two or more edges is *split*. @fig:lpro-jobs shows the graph for the example.

::: figure fig:lpro-jobs {fig=c7-lpro-jobs width=0.95}
(a) The graph $B$ of the corner for $T = 9$, with the machines as squares and the jobs as circles. The jobs 1 and 3 are whole. The split jobs 2 and 4 and the two machines form a cycle. (b) The thick edges are a matching that covers the split jobs. With the whole jobs this is a plan with the loads 12 and 7.
:::

::: lemma lem:lpro-split-jobs (Each split job gets its own machine) {lean="none: a step in the proof of the theorem"}
Let $x$ be a corner of the set of the solutions of @eq:lpro-jobs.

1. Each set of edges of $B$ has at most as many elements as it has ends.
2. $B$ has a matching that covers all split jobs.
:::

::: proof
*Part 1.* Suppose that a set $E'$ of edges has more elements than ends. We look for numbers $z_{ij}$ with $ij \in E'$, not all of them 0, with $\sum_i z_{ij} = 0$ for each job $j$ and $\sum_j p_{ij} z_{ij} = 0$ for each machine $i$ at the ends of $E'$. These are fewer equations than unknowns, so such a $z$ exists. Put $z_{ij} = 0$ for all other pairs. Then $x + \varepsilon z$ and $x - \varepsilon z$ are solutions of @eq:lpro-jobs for a small $\varepsilon > 0$: all sums stay the same, and an entry that changes is positive. So $x$ is no corner.

*Part 2.* Let $J'$ be a set of split jobs, and $N(J')$ the set of their neighbors in $B$. Let $E'$ be the set of all edges at $J'$. Each split job has at least two edges, so $2 \lvert J' \rvert \le \lvert E' \rvert$. By part 1 $\lvert E' \rvert \le \lvert J' \rvert + \lvert N(J') \rvert$. Hence $\lvert N(J') \rvert \ge \lvert J' \rvert$. This holds for each $J'$, so by Hall's theorem (@thm:hall) there is a matching that covers all split jobs.
:::

Part 1 says that each component of $B$ is a tree or has exactly one cycle. If there are $m$ machines, then at most $m$ jobs are split, for any number of jobs.

::: theorem thm:lpro-scheduling (Lenstra, Shmoys and Tardos) {lean="none: the statement is about an algorithm and corners of a program; checked by the Go tests"}
Take a corner $x$ of the solutions of @eq:lpro-jobs for $T = T^*$. Give each whole job to its machine, and each split job to its machine in a matching of @lem:lpro-split-jobs. The makespan of this plan is at most
$$ 2 T^* \le 2 \operatorname{opt} . $$
The plan can be found in polynomial time.
:::

::: proof
Let $i$ be a machine. Its whole jobs have $x_{ij} = 1$, so their total time is at most $\sum_j p_{ij} x_{ij} \le T^*$. The matching gives $i$ at most one more job $j$. The pair $ij$ has an unknown in the program, so $p_{ij} \le T^*$. Together the load is at most $2 T^*$.

*The time.* Give each job to its fastest machine. The makespan is at most the sum $W$ of these times, so $0 \le T^* \le W$. We find $T^*$ by halving this interval, with $O(\log (W + 2))$ programs. Each one has polynomial size and is decided in polynomial time, for example by the ellipsoid method (Section 2.8). A solution becomes a corner in few steps: as long as a direction $z \ne 0$ exists that keeps all equations and all loads that are equal to $T^*$, and is 0 where $x$ is 0, we go along $z$ or $-z$. We stop when one more entry is 0 or one more load is equal to $T^*$. The set of solutions is bounded, so this happens. There are at most $mn + m$ steps. A matching is easy to find.
:::

In the example the plan gives the job 2 to the machine 2 and the job 4 to the machine 1. The loads are $4 + 2 + 6 = 12$ and 7. The makespan 12 is less than $2 T^* = 18$, and the search over all 16 plans shows that it is optimal.

The proof rounds almost nothing. A corner is determined by equations, and there are only $n + m$ of them besides the entries that are 0. So most jobs are whole. This is a general idea: *if a program has few rows, its corners have few fractions.*

## Round a little, and solve again

What if a corner has many fractions? Sometimes at least one entry is large. Then we round this one up, fix it, and solve the program for the rest. This is called [iterative rounding]{.idx}. The most famous case is a network that must survive failures. Each pair $\{s, t\}$ of vertices has a requirement $r(s, t)$, an integer that is at least 0. We look for a cheapest set of edges that contains at least $r(s, t)$ paths between $s$ and $t$ without a common edge. For the requirements 0 and 1 this is the Steiner forest problem. Let $g(U)$ be the largest requirement of a pair that is separated by $U$. By Menger's theorem the program is
$$ \min \sum_e c_e x_e \quad \text{subject to} \quad x(\delta(U)) \ge g(U) \ \text{ for all } U \text{ with } \emptyset \ne U \subsetneq V , \qquad 0 \le x_e \le 1 . $$ {#eq:lpro-network}

::: theorem thm:lpro-jain (Jain, stated) {lean="none: stated with its source"}
Let @eq:lpro-network have a solution, and let some requirement be positive. Then each corner of the set of its solutions has an entry $x_e \ge \frac12$. This is still true for the programs that arise when some edges are bought and the numbers $g(U)$ are lowered by the bought edges in $\delta(U)$, as long as some of these numbers are positive.
:::

The proof is in [@jain2001]. It counts, as we did for the jobs, but it needs a family of nested sets for the count. The consequence is easy. Solve the program, buy all edges with $x_e \ge \frac12$, lower the numbers, and repeat. Each edge is bought for at most twice its part in the program, and the rest of $x$ is still feasible for the next program. So the total cost is at most $2L$. The book [@lauravisingh2011] is about this method.

::: check chk:lpro-corner
1. Find the other matching in the graph of the example. Which makespan does it give?
2. There are 3 machines and 100 jobs. How many jobs of a corner are whole, at least?
3. One job takes 5 hours on each of 5 machines. What is $T^*$?
4. Where would the proof of the theorem fail without the rule that only pairs with $p_{ij} \le T$ have an unknown?
:::
