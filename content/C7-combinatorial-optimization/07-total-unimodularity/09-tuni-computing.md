---
title: Computing
---

Solve the knapsack @eq:tuni-knapsack by hand, with the inequality $x_1 + x_2 + x_5 \le 2$ from Section 7.7. The new relaxation has the value $78.5$, but its solution is still not whole. We add two more covers, $\{2, 3, 5\}$ and $\{1, 2, 3\}$. Now the value is $\frac{235}{3} = 78.33$ at $(\frac12, 1, \frac12, \frac16, \frac12)$, and no cover inequality is violated any more. What now? We *branch*: either $x_1 = 1$ or $x_1 = 0$. The two new programs do not contain the point, and each whole solution is in one of them.

## Branch and cut

C4 solves integer programs by branch and bound (@alg:ncvx-branch-bound). If we also add valid inequalities at the nodes of the tree, the method is called **branch and cut**. We describe it for the program $\max cx$ with $Ax \le b$, $x \in \{0, 1\}^n$, where $c$ is an integer row. The cuts come from a finite family $\mathcal{A}$ of inequalities that hold for *all* solutions, with a routine that searches for one that a given point violates.

::: algorithm alg:tuni-branch-and-cut (Branch and cut) {lean="none: checked by the Go tests"}
Input: the program and the routine for $\mathcal{A}$. The *best solution* is empty at the start, with the value $-\infty$. The list contains one node: the relaxation with $0 \le x \le 1$.

1. If the list is empty, return the best solution. Otherwise take a node off the list.
2. Solve its linear program. If it has no solution, go to 1. Otherwise let $x$ be an optimal solution and $v$ its value.
3. Ask the routine for an inequality in $\mathcal{A}$ that $x$ violates. If it finds one, add it to the node, and go to 2.
4. If $\lfloor v \rfloor$ is at most the best value, go to 1.
5. If $x$ is whole, it is the new best solution. Go to 1.
6. Choose $j$ such that $x_j$ is not whole. Put two copies of the node on the list, one with $x_j = 0$ and one with $x_j = 1$. Go to 1.
:::

::: proposition prop:tuni-branch-correct (Branch and cut is correct) {lean="none: checked by the Go tests"}
The algorithm stops after at most $2^{n+1} - 1$ nodes, with at most $\lvert \mathcal{A} \rvert$ cuts on the way from the first node to any other one. It returns an optimal solution, or none if the program has no solution.
:::

::: proof
The solution at a node satisfies all inequalities that were added to it and to the nodes above it. So no inequality comes twice on such a way. A fixed unknown is whole, so it is not chosen again below. So the tree has at most the depth $n$ and at most $2^{n+1} - 1$ nodes.

If the algorithm returns a solution, it is whole and satisfies $Ax \le b$. Let $x^*$ be an optimal solution. The first node contains it. A cut does not remove it, and if a node with $x^*$ branches, one of the two new nodes contains it. So there is a node with $x^*$ that does not branch. There the linear program has a solution with $v \ge cx^*$, and at the end the best value is at least $\lfloor v \rfloor \ge cx^*$, by step 4 or by step 5.
:::

If $Ax \le b$ has too many rows, we may start with some of them and put the others into $\mathcal{A}$. The proof stays right if the routine finds a violated row for each whole $x$ that is not a solution. Chapter 12 does this for tours.

@fig:tuni-tree shows two runs. Each step is a linear program and a search, and the dual simplex method goes on from the last tableau. The number of nodes can be exponential in $n$. If P is not NP, no polynomial rule for the cuts and the unknowns keeps the numbers of nodes and cuts polynomial for all programs (@prop:tuni-binary-np-complete).

::: figure fig:tuni-tree {fig=c7-tuni-tree width=0.98}
Two runs for the knapsack. Left: without cuts there are seven nodes. Right: with three cover inequalities at the first node there are five. The number in a node is the value of its last linear program. Shaded nodes have a whole solution, and dashed nodes cannot beat the best solution so far. The nodes with a thick border have the optimal value 78.
:::

With lifted covers the first cut is $x_1 + x_2 + x_3 + x_5 \le 2$. Then the first linear program has the whole solution $\{2, 4, 5\}$, and there is only one node.

## What the cuts save

Our program chooses the unknown that is nearest to $\frac12$, and it takes the node with $x_j = 1$ first. We ran it on random programs. The entries of a row are random from 10 to 50, the right side is half of their sum, and the values are close to the weights. This makes the choice hard. Each number is the sum over five programs.

| $n$ | rows | nodes: no cuts | covers | lifted | pivots: no cuts | covers | lifted |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 1 | 183 | 37 | 17 | 451 | 137 | 88 |
| 8 | 1 | 455 | 109 | 73 | 1456 | 492 | 327 |
| 10 | 1 | 475 | 163 | 61 | 1742 | 741 | 352 |
| 12 | 1 | 1097 | 381 | 185 | 4669 | 2131 | 955 |
| 8 | 3 | 441 | 135 | 83 | 1373 | 761 | 449 |

A pivot in a program with more rows costs more, and the search costs time too. Even so, the lifted covers save most of the work here. A complete search compares the values for all these programs, and also for 150 random programs with entries of both signs, of which 45 have no solution.

A solver must also decide when a number is whole. Our program uses exact fractions, so the question has an answer. But the fractions become long. Large solvers calculate with rounded numbers and accept $x_j$ as whole if it is within a small tolerance. Then a cut can remove a solution by an error, or the answer can violate a row a little. So round the answer and check it in the original rows with exact numbers.

::: pitfall pit:tuni-local-cuts (Cuts that hold only below a node)
In @alg:tuni-branch-and-cut each cut holds for all solutions, so we may use it everywhere. A Gomory cut from the tableau of a node may use the rows $x_j \le 0$ or $x_j \ge 1$ of the branches. Then it holds only below this node, and it must be deleted when we go to another part of the tree.
:::

::: check chk:tuni-computing
1. Why does step 4 compare $\lfloor v \rfloor$ and not $v$ with the best value?
2. What does the algorithm do for $n = 1$ and the condition $2x_1 = 1$, written as two rows?
3. In the left tree of @fig:tuni-tree the node with the value $75.75$ has no nodes below it. Why?
4. Could step 3 stop before all violated inequalities are found? Does @prop:tuni-branch-correct need a search that finds every violated inequality?
:::
