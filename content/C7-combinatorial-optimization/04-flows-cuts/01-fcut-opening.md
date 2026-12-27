---
title: How strong is the connection between each two towns?
---

## Trucks in place of kilometers

Take the map of @sec:gopt-opening. Forget the lengths. Each road now has a *capacity*, the number of trucks per minute that it can carry in each direction.

| road | AB | AC | AH | BC | BE | BH | CD | CF | DE | DG | EH | FG |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| trucks per minute | 2 | 4 | 3 | 1 | 5 | 5 | 1 | 1 | 1 | 3 | 3 | 4 |

Can you send three trucks per minute from A to F? Try it before you read on. One solution uses the ways A, C, F and A, C, D, G, F and A, H, E, D, G, F, with one truck on each. The road AC then carries two trucks, and so do DG and FG. All other roads carry at most one.

Four trucks are impossible. Look at the towns D, F and G in @fig:fcut-opening. Each truck to F must enter this group, and only the roads CD, CF and DE lead into it. Together they carry 3. *A group of towns that contains F and not A is a proof that no more trucks can arrive.* Such a group is an [[s-t-cut|s-t cut]] of D12, with A as the source and F as the sink.

For two towns $x$ and $y$ let $\lambda(x, y)$ be the smallest capacity of a group that contains exactly one of them, where the capacity of a group is the sum over the roads that leave it. A road can be used in both directions, so the group and its complement have the same capacity, and $\lambda(x, y) = \lambda(y, x)$. Replace each road by two arcs, one in each direction. By @thm:flw-max-flow-min-cut the number $\lambda(x, y)$ is also the largest number of trucks per minute from $x$ to $y$. If trucks meet head-on on a road, turn both around: the flow stays the same, and the road has less traffic.

## Twenty-eight questions

There are 28 pairs of towns. Here is $\lambda$ for all of them.

| | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 7 | 6 | 3 | 7 | 3 | 3 | 7 |
| B | | 6 | 3 | 9 | 3 | 3 | 11 |
| C | | | 3 | 6 | 3 | 3 | 6 |
| D | | | | 3 | 4 | 4 | 3 |
| E | | | | | 3 | 3 | 9 |
| F | | | | | | 5 | 3 |
| G | | | | | | | 3 |

Check one entry by hand. The roads at H carry $3 + 5 + 3 = 11$, and the roads at B carry $2 + 1 + 5 + 5 = 13$. So $\lambda(B, H) \le 11$. And 11 trucks can go from B to H: 5 on the direct road, 3 over E, 2 over A, and one over C and A. The last one shares the road AC with nobody, and the road AH carries $2 + 1 = 3$ trucks.

The table has 28 entries but only seven different numbers: 3, 4, 5, 6, 7, 9 and 11. The number 3 appears 15 times. Is this an accident of the map? Look at three towns, for example A, B and D. The numbers are $\lambda(A, B) = 7$ and $\lambda(A, D) = \lambda(B, D) = 3$. For C, D, G they are 3, 3, 4. In each triple the two smallest numbers are equal. Here is the reason. A group that contains exactly one of $x$ and $z$ also contains exactly one of $x$ and $y$, or exactly one of $y$ and $z$, wherever the town $y$ is. So
$$ \lambda(x, z) \ge \min(\lambda(x, y), \lambda(y, z)) . $$ {#eq:fcut-ultra}
Take the smallest of the three numbers for $\lambda(x, z)$. Then the minimum on the right is not larger than it, and one of the other two numbers equals it.

## A tree with seven numbers

The inequality @eq:fcut-ultra has a surprising consequence. Draw all 28 connections between the towns, and give the connection $xy$ the weight $\lambda(x, y)$. Take a spanning tree $T$ of the largest total weight. Let $x$ and $y$ be two towns, and follow the path between them in $T$.

- By @eq:fcut-ultra, used again and again along the path, $\lambda(x, y)$ is at least the smallest weight on the path.
- If $\lambda(x, y)$ were larger than some weight on the path, we could exchange this edge of $T$ for $xy$ and get a heavier tree.

So $\lambda(x, y)$ is exactly the smallest weight on the path. A tree on eight towns has seven edges. *Hence there are at most seven different numbers, and one tree shows them all.* This holds for each graph with capacities: at most $n - 1$ different numbers for $n$ vertices.

One such tree has the edges AB 7, AC 6, CD 3, BE 9, DG 4, FG 5 and BH 11. Read off $\lambda(E, F)$: the path is E, B, A, C, D, G, F with the numbers 9, 7, 6, 3, 4, 5, and the smallest is 3. The tree shows still more. Remove the edge CD from it. The two parts are $\{A, B, C, E, H\}$ and $\{D, F, G\}$, and the second one is the group in @fig:fcut-opening. In @sec:fcut-gomory-hu we shall see that this is no accident either, and @fig:fcut-tree shows the tree.

::: pitfall pit:fcut-weak-town (Roads at a town do not tell its connections)
The roads at A carry 9 trucks and the roads at G carry 7. But $\lambda(A, G) = 3$. The capacity of the roads at $x$ and at $y$ gives an upper bound for $\lambda(x, y)$ and nothing more. The narrow place can be far away from both.
:::

## What this chapter asks

The table raises four questions, and each has its place in this chapter.

1. *One pair.* D12 found the largest flow with augmenting paths. Is there a method that does not look for paths at all? This is @sec:fcut-push-relabel.
2. *Costs.* Two plans can move the same number of trucks, and one can be cheaper. Which one is the cheapest, and what is its certificate? This is @sec:fcut-costs, and the two sections after it give the algorithms.
3. *All pairs.* The tree above came from all 28 numbers. Can we find it with seven flow computations? This is @sec:fcut-gomory-hu.
4. *No pair at all.* The smallest number in the table is 3. It is the capacity of the weakest group of all, with no source and no sink given. There are $2^7 - 1 = 127$ ways to split eight towns into two nonempty groups. Is there a direct way to the best one? This is @sec:fcut-global.

::: check chk:fcut-opening
1. Find a group that proves $\lambda(A, B) \le 7$. Which roads leave it?
2. Between three towns $x$, $y$ and $z$ somebody measures the numbers $\lambda(x, y) = 5$, $\lambda(y, z) = 8$ and $\lambda(x, z) = 6$. Why is there an error?
3. The road DE is closed. Which numbers in the row of A change, and to what?
:::
