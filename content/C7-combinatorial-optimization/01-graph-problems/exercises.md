---
title: Exercises
---

::: exercise exr:gopt-k8 {level=1}
Count the perfect matchings of the complete graph with 8 vertices. Then give a formula for $2k$ vertices.
:::

::: exercise exr:gopt-independent {level=1}
Write "find a largest independent set in a graph" as an instance: ground set, feasible sets, costs, goal. What is the size of the instance? Can the family be empty?
:::

::: exercise exr:gopt-half-matching {level=1}
Find a graph with a maximal matching that has half as many edges as a largest one. Show that a maximal matching never has fewer than half.
:::

::: exercise exr:gopt-path-closure {level=1}
A path $a, b, c, d$ has the costs $ab = 2$, $bc = 3$ and $cd = 1$. Draw its metric closure, and find the shortest tour and the matching closed walk.
:::

::: exercise exr:gopt-add-constant {level=2}
Add a constant to the cost of each element. Show that the optimal solutions stay the same if all feasible sets have the same size. Give an instance in which they change. Which of the five questions of @sec:gopt-opening are safe?
:::

::: exercise exr:gopt-rational-costs {level=2}
A routine for the optimal value accepts only integer costs. The costs of your instance are rational. Find an optimal solution with $\lvert E \rvert + 1$ calls, and bound the size of the costs in the calls.
:::

::: exercise exr:gopt-cover-tight {level=2}
Find for each $k \ge 1$ a connected graph with $2k$ vertices in which the algorithm of @thm:gopt-vertex-cover-two returns a cover of size $2 \beta(G)$, whichever maximal matching it takes.
:::

::: exercise exr:gopt-greedy-cover {level=2}
The greedy algorithm for vertex covers takes a vertex with the most edges, deletes its edges and repeats. Let $L$ be a set of $k$ vertices. For each $i = 2, \dots, k$ add $\lfloor k / i \rfloor$ new vertices, and join each of them to $i$ vertices of $L$, so that no two of these new vertices for the same $i$ share a neighbor. Show that the greedy algorithm can take all new vertices and none of $L$. Conclude that it has no constant ratio.
:::

::: exercise exr:gopt-integer-np {level=2}
The input is a rational matrix $A$, a rational vector $b$ and an integer $U \ge 0$. Show that the question "Is there an integer vector $x$ with $Ax \le b$ and $\lvert x_j \rvert \le U$ for all $j$?" is in NP. Why does your argument not show that it is in coNP?
:::

::: exercise exr:gopt-fractions {level=2}
An elimination of an $n \times n$ matrix with integer entries of at most $\ell$ bits keeps each entry as a pair (numerator, denominator) and never reduces. Show that the bound that you get for the length grows by a factor of about 4 with each pivot. Compare with the numbers of @fig:gopt-squaring, and with the bound of @thm:gopt-gauss.
:::

::: exercise exr:gopt-value-table {level=2}
Fill the table $L(i, p)$ of @sec:gopt-knapsack for three things with the values 3, 2, 4 and the weights 4, 3, 6. Which set is the best for the limit 9?
:::

::: exercise exr:gopt-greedy-knapsack {level=2}
All weights are positive and at most $W$. Sort the things by falling $v_i / w_i$ and take them in this order until one, the thing $j$, does not fit. Return the better one of two sets: the things before $j$, and $\{j\}$. Show that the ratio is $\frac12$. What do you get for the five things of @sec:gopt-knapsack?
:::

::: exercise exr:gopt-bareiss {level=3 source=bareiss1968}
Let $A$ be an $n \times n$ integer matrix whose upper left subdeterminants $d_1, \dots, d_{n-1}$ are not 0, and $d_0 = 1$. Put $a^{(0)} = A$ and, for $i, j > k$,
$$
a^{(k)}_{ij} = \frac{a^{(k-1)}_{kk} a^{(k-1)}_{ij} - a^{(k-1)}_{ik} a^{(k-1)}_{kj}}{d_{k-1}} .
$$
Show that all these numbers are integers, that $a^{(k-1)}_{kk} = d_k$, and that $a^{(n-1)}_{nn} = \det A$. Run it on the matrix of @ex:gopt-elimination.
:::

::: exercise exr:gopt-some-towns {level=3}
Let $G$ be a connected graph with $n$ vertices and nonnegative costs, and $T$ a set of $k \ge 2$ vertices. Find a shortest closed walk that visits all vertices of $T$ with $O(n^3 + 2^k k^2)$ steps, and prove that it is correct. What is the answer for the towns A, F and H of the map?
:::

::: exercise exr:gopt-small-values {level=3}
In a maximization problem all costs are nonnegative integers, each instance has a feasible set, and $\operatorname{opt}$ is at most $q(L)$ for a polynomial $q$ and the size $L$ of the instance. Show that a fully polynomial time approximation scheme would give a polynomial algorithm that solves the problem exactly. Apply this to the largest independent set.
:::

::: exercise exr:gopt-three-families {level=4 source=garey1979}
In a directed graph $D = (V, A)$ with $n$ vertices consider three families of sets of arcs. A set is in $\mathcal{F}_1$ if it has at most one arc *out of* each vertex. It is in $\mathcal{F}_2$ if it has at most one arc *into* each vertex. It is in $\mathcal{F}_3$ if it has no cycle, where the directions do not count and two arcs between the same two vertices form a cycle.

1. Show that a test for each of the three families is easy, and that each family contains all subsets of its members.
2. For one family, find a member with the most arcs by a greedy algorithm.
3. Show that a set in $\mathcal{F}_1 \cap \mathcal{F}_2 \cap \mathcal{F}_3$ is a union of directed paths without common vertices. When does it have $n - 1$ arcs?
4. Reduce the directed Hamiltonian cycle (@thm:ckl-hamiltonian) to the question "Is there a common member with $n - 1$ arcs?" Split one vertex into two.
5. Conclude that it is NP-hard to find a largest common member of three such families. What does Chapter 8 say about two families?
:::

::: exercise exr:gopt-own-map {level=2 compute=true}
Draw a map with six to nine towns and choose the lengths of its roads. Answer the five questions of @sec:gopt-opening by hand as well as you can. Then use the package `examples/C7/bruteforce` for the exact answers. How far from the best were you, and for which question?
:::

::: exercise exr:gopt-lean-cover {level=2 lean=true}
Prove in Lean: if $M$ is a matching of a finite simple graph and $C$ is a vertex cover, then the number of the vertices of $M$ is at most $2 \lvert C \rvert$. Combine it with the other half of @thm:gopt-vertex-cover-two: if no edge can be added to $M$, its vertices are a cover.
:::

## Talk about it

- Which question of your daily life has too many candidates for complete search, and how do you decide it?
- A friend says: "Computers get faster each year, so exponential algorithms are no problem." What do you answer?
- *Teach it.* Explain with the two graphs of @fig:gopt-certificates why "no" needs another kind of certificate than "yes".
- Project: Take the towns around your home, find the distances, and compute the shortest tour. Compare it with the tour that your family would drive.
