---
title: What an instance is
---

## Four towns

Take only the towns A, B, C and H, and ask for the best pairs. There are six distances between them.
$$
AB\ 5, \quad AC\ 6, \quad AH\ 5, \quad BC\ 5, \quad BH\ 4, \quad CH\ 9.
$$
Three sets of distances are pairings: $\{AB, CH\}$, $\{AC, BH\}$ and $\{AH, BC\}$. Their sums are 14, 10 and 10. So the smallest sum is 10, and two sets have it.

This small question has three parts. There is a finite set, here of six pairs of towns. Some of its subsets are allowed, here three of the 64 subsets. Each element has a cost, and the cost of a subset is the sum of the costs of its elements.

## The definition

::: definition def:gopt-problem (Combinatorial optimization problem) {lean="none: Mathlib has no optimization problems over families of finite sets"}
An *instance* has three parts: a finite set $E$, the *ground set*; a family $\mathcal{F}$ of subsets of $E$, the *feasible sets*; and a number $c(e)$ for each $e \in E$, the *cost* of $e$. The cost of a set $F \subseteq E$ is
$$
c(F) = \sum_{e \in F} c(e) .
$$
The task is to find a feasible set $F$ of the smallest cost, or to say that $\mathcal{F}$ is empty. Such a set is an *optimal solution*. Its cost is the *optimal value* $\operatorname{opt}$. In a problem of maximization the task is to find a feasible set of the largest cost.

A **combinatorial optimization problem** is a collection of instances in which one rule gives $\mathcal{F}$ from the data of the instance.
:::

The definition allows more than the map needs. A cost can be negative or zero. Several sets can be optimal, as for the four towns. One feasible set can contain another one. The empty set can be feasible, and then its cost is 0. If at least one set is feasible, then an optimal solution exists, since $E$ has only finitely many subsets. If no set is feasible, there is no optimal value.

A maximum for the costs $c$ is a minimum for the costs $-c$: the same sets are optimal, and the two values differ only in the sign. So a theorem about all costs, negative ones included, speaks about both directions at once. A theorem about nonnegative costs does not.

## The five questions as instances

| Question | Ground set $E$ | A set $F$ is feasible if | Goal |
| --- | --- | --- | --- |
| route from A to G | the 12 roads | $F$ is the set of the roads of a path from A to G | minimum |
| network | the 12 roads | the roads of $F$ connect all towns | minimum |
| pairs | the 28 pairs of towns | each town is in exactly one pair of $F$ | minimum |
| tour | the 28 pairs of towns | $F$ is the set of the $n$ pairs of a tour | minimum |
| split | the 12 roads | $F = \delta(U)$ for a set $U$ of towns | maximum |

Here $\delta(U)$ is the set of the edges with exactly one end in $U$, the [[graph-cut|cut]] of $U$. In the third and the fourth row the cost of a pair is the distance of its two towns.

Each row makes sense for every graph with costs. If the graph is not connected, no set of edges connects all vertices, and the family of the second row is empty. A graph with an odd number of vertices has no perfect matching, so the third family is empty. In the last row the family is never empty, because $U = \emptyset$ gives the feasible set $\emptyset$.

Look again at the first row. A path visits no vertex twice. With negative costs this condition has an effect. A walk could run around a cycle of negative cost again and again, and there would be no shortest walk. The paths are finitely many, so a cheapest path always exists. But for negative costs no fast algorithm is known that finds it. In the exercises of D12 you show that it is hard to find a path through all vertices (@exr:ckl-ham-path). With the cost $-1$ on each edge, a cheapest path is a path with the most edges. So a fast algorithm for cheapest paths, used for all pairs of ends, would find such a path.

The elements of $E$ need not be edges. In the knapsack problem (@def:dyp-knapsack) $E$ is a set of things, a set is feasible if its weight is at most the limit, and the values are the costs of a maximization. In @sec:gopt-ratio the ground set is the set of the vertices.

## The rule is the input, and not the list

The program can list the 105 pairings of the eight towns. Nobody writes such a list for thirty towns, where there are $29 \cdot 27 \cdots 3 \cdot 1 > 6 \cdot 10^{15}$ pairings. What you give to an algorithm is the graph with its costs. The rule "each vertex is in exactly one pair" belongs to the problem.

An algorithm is fast or slow in comparison with the size of its input. A computer writes the input in bits, so we count bits. An integer $a$ takes one bit for the sign and at most $\log_2 (\lvert a \rvert + 1) + 1$ bits for its binary digits. The *size* of $a$ is the number of these bits. The size of a rational number in lowest terms is the size of its numerator plus the size of its denominator. The size of a matrix or a list is the sum of the sizes of its entries. A graph with $n$ vertices and $m$ edges is the list of the numbers 1 to $n$ and a list of $m$ pairs of these numbers.

The *size of an instance* is the size of the data that the rule needs, plus the size of the costs. For the map these are 8 towns, 12 pairs of towns and 12 small numbers. Three bits name a town, and three bits write a length up to 7, so about $8 \cdot 3 + 12 \cdot (3 + 3 + 3) = 132$ bits describe the whole map.

::: example ex:gopt-sizes (Thirty towns)
Thirty towns have $30 \cdot 29 / 2 = 435$ distances. If each distance is less than 1000, it has at most 10 binary digits, and the input of the tour question has about 4350 digits. The family has more than $10^{30}$ sets. An algorithm with $n^3$ steps makes 27000 steps for $n = 30$.
:::

Some families have no short description. The rule is then a routine, called an *oracle*: you give it a set, and it says if the set is feasible. Chapters 8 and 9 use oracles, and there the size counts the elements of $E$ and the bits of the costs, and each call of the oracle is one step.

::: pitfall pit:gopt-size-of-numbers (The value of a number is not its size)
The number 1000000 has the size 21, and not a million. An algorithm that makes one step for each unit of a cost is slow on short inputs. This is why the table for the knapsack problem over all weights up to $W$ is not a polynomial algorithm (@def:dyp-pseudo-polynomial). Section 1.8 comes back to it.
:::

::: check chk:gopt-instance
1. Write "find a matching of the largest total weight in a graph" as an instance. Is the empty set feasible?
2. In the network row of the table, replace the lengths by costs of which some are negative. Can a cheapest network contain a cycle?
3. How many bits has the binary form of 57, without the sign? How many has $2^{57}$?
:::
