---
title: Exercises
---

::: exercise exr:mpol-quarter {level=1}
Write the $4 \times 4$ matrix with all entries $\frac14$ as a mixture of four permutation matrices. Why are three not enough?
:::

::: exercise exr:mpol-fractional-triangle {level=1}
Let $P$ be the set of all $x \ge 0$ in $\mathbb{R}^3$ with $x_1 + x_2 \le 1$, $x_1 + x_3 \le 1$ and $x_2 + x_3 \le 1$. Show that $P$ has exactly the five corners of @fig:mpol-triangle.
:::

::: exercise exr:mpol-five-cycle {level=1}
Write the blossom inequality of all vertices of a cycle with five vertices. Which corner of the program with $x \ge 0$ and $x(\delta(v)) \le 1$ violates it? Which matchings are on its face, and is the face a facet?
:::

::: exercise exr:mpol-square-slack {level=1}
Write the slack matrix of a square with the side 1. Show that its rank is 3 and that its nonnegative rank is 4.
:::

::: exercise exr:mpol-neighbors {level=2}
Let $G$ be a graph without parallel edges, and let $M$ and $N$ be two different perfect matchings. Show that the segment from $\chi^M$ to $\chi^N$ is a face of $\operatorname{PM}(G)$ if and only if $M \cup N$ contains exactly one cycle.
:::

::: exercise exr:mpol-birkhoff-count {level=2}
Show that each doubly stochastic $n \times n$ matrix is a mixture of at most $(n-1)^2 + 1$ permutation matrices.
:::

::: exercise exr:mpol-regular {level=2}
Let $r \ge 1$, let $G$ be a graph without loops in which each vertex has $r$ edges, and let the number of the vertices be even. Suppose that each cut $\delta(U)$ with $\lvert U \rvert$ odd has at least $r$ edges. Show that each edge of $G$ is in a perfect matching.
:::

::: exercise exr:mpol-cubic {level=2}
Let $G$ be a graph without loops in which each vertex has three edges, and let no edge be a bridge. Show with the point $x_e = \frac13$ that each edge is in a perfect matching. So Petersen's theorem (@thm:match-petersen) follows from the theorem of Edmonds.
:::

::: exercise exr:mpol-half-integral {level=2}
Let $G$ be a graph without loops, and let $x$ be a corner of $\{x \in \mathbb{R}^E : x \ge 0, \ x(\delta(v)) = 1 \ (v \in V)\}$. Show that all entries of $x$ are 0, $\frac12$ or 1, and that the edges with the value $\frac12$ form odd cycles without common vertices.
:::

::: exercise exr:mpol-two-forms {level=2}
1. Let $x(\delta(v)) = 1$ for each vertex $v$, and let $U$ be an odd set. Show that $x(\delta(U)) \ge 1$ holds if and only if $x(E[U]) \le \frac12(\lvert U \rvert - 1)$.
2. Let now only $x \ge 0$ and $x(\delta(v)) \le 1$. Which of the two inequalities implies the other one? Give a counterexample for the other direction.
:::

::: exercise exr:mpol-edge-cover {level=2}
Let $G$ be a graph without loops in which each vertex has an edge. The *edge cover polytope* is the hull of the vectors $\chi^F$ of all [[edge-cover|edge covers]] $F$ (@def:gmat-edge-cover).

1. Show that each point of it satisfies $0 \le x_e \le 1$ and, for each odd set $U$, $x(E[U]) + x(\delta(U)) \ge \frac12 (\lvert U \rvert + 1)$.
2. Let $G$ be bipartite. Show that $0 \le x_e \le 1$ and $x(\delta(v)) \ge 1$ for each $v$ describe the polytope.
3. Show for a triangle that the system of part 1 describes the polytope. Which corner does the odd set $V$ cut off?

(The system of part 1 is right for each graph [@schrijver2003, Chapter 27].)
:::

::: exercise exr:mpol-rank-side {level=2}
Let $S$ be a nonnegative matrix with $p$ rows and $q$ columns. Show that $\operatorname{rank}(S) \le \operatorname{rk}_+(S) \le \min(p, q)$. Which two bounds for $\operatorname{xc}(P)$ does the second inequality give?
:::

::: exercise exr:mpol-isolation {level=3}
Prove the isolation lemma of Section 6.9. For an element $e$ fix the weights of all other elements, and let $w_e$ grow. Show that there is at most one value $\alpha_e$ of $w_e$ for which both a lightest set with $e$ and a lightest set without $e$ exist. What follows if two sets are the lightest?
:::

::: exercise exr:mpol-join-from-matching {level=3}
Derive @thm:mpol-t-join from @thm:mpol-edmonds. Let $x$ satisfy @eq:mpol-join-system, and let $N \ge 4$ be an even number with $x_e \le N/16$ for each $e$. Replace each edge $uv$ by $N$ edges between new vertices, all without common ends. For each vertex $v$ of $G$ let $C_v$ be the set of the new ends at $v$, with one more vertex $v^*$ if $v \in T$. Join each two vertices of $C_v$. Call the new graph $G'$.

1. Show that each perfect matching of $G'$ gives a $T$-join $J$ of $G$, such that each edge of $J$ has at least one of its $N$ copies in the matching.
2. Give each copy of $e$ the value $x_e / N$. Find positive values for the edges inside $C_v$, so that the sum at each vertex of $G'$ is 1. (Try $\alpha + \beta_p + \beta_q$ for the edge $pq$.)
3. Show that the new point satisfies all odd cut inequalities of $G'$, and finish the proof.
:::

::: exercise exr:mpol-tree-extension {level=3}
Let $G = (V, E)$ be a connected graph with $n$ vertices and without loops and parallel edges. For each vertex $k$ and each edge $ij$ take two unknowns $\lambda_{kij} \ge 0$ and $\lambda_{kji} \ge 0$, and the equations
$$ x_{ij} = \lambda_{kij} + \lambda_{kji}, \qquad \sum_{j} \lambda_{kij} = 1 \ (i \ne k), \qquad \sum_j \lambda_{kkj} = 0 . $$
The sums are over the neighbors $j$ of $i$ and of $k$. Show that this is an extended formulation of the spanning tree polytope with $O(n^3)$ inequalities.
:::

::: exercise exr:mpol-general-facets {level=4 source=pulleyblankedmonds1974}
Prove @thm:mpol-general-facets for a graph $G$ without loops and parallel edges. Use that $\operatorname{M}(G)$ has the dimension $\lvert E \rvert$. So a facet has only one inequality up to a factor, and if a valid inequality is the sum of two others that are not its multiples, it gives no facet.

1. Show that $x_e \ge 0$ always gives a facet.
2. Show that $x(\delta(v)) \le 1$ gives a facet exactly for the vertices and the edges in item 2 of the theorem.
3. Let the blossom inequality of $U$ with $\lvert U \rvert \ge 3$ give a facet that is not given by a vertex. Show that $G[U]$ is factor-critical and stays connected without any one vertex.
4. Let now $H = G[U]$ have both properties, and let $ax = \beta$ hold for all matchings on the face. Show that $a_f = 0$ for each $f \notin E[U]$. Show that $a_{px} = a_{pz}$ if some matching with $\frac12(\lvert U \rvert - 1)$ edges in $H$ misses $x$ and contains $pz$, where $px$ is an edge of $H$.
5. Suppose that not all edges of $H$ at $p$ have the same $a$. Split $p$ into two vertices, one with the edges of one value and one with the others. Use the Tutte-Berge formula to find a contradiction, and finish the proof.
:::

::: exercise exr:mpol-forty-points {level=2 compute=true}
Choose 40 random points in a square with the side 1000, and take the distances, rounded up, as costs. Run the loop of Section 6.9. How many rounds does it need, how many inequalities does it add, and how far is the first value from the last one? Repeat this for several sets of points. Look at the edges with the value $\frac12$ in the first round.
:::

::: exercise exr:mpol-lean-birkhoff {level=3 lean=true}
Mathlib has the Birkhoff-von Neumann theorem. Use it in Lean to prove: if $M$ is a doubly stochastic $n \times n$ matrix and $c$ is any table of costs, then some permutation $\sigma$ has $\sum_i c_{i \sigma(i)} \le \sum_{i,j} c_{ij} M_{ij}$.
:::

## Talk about it

- *Teach it.* Draw two triangles on paper and give a friend twelve half pairs. Ask why six players cannot play like this, and find the missing inequality together.
- A polytope with more than $10^{17}$ facets is easy to work with, and one with few unknowns can be hard. What makes a description useful?
- A doubly stochastic matrix is a fair plan for a week. Which wishes of the people get lost when you split it into days?
- Project: Make the timetable of a small club, in which each pair of players meets for a given part of the season. Find out if it is a mixture of rounds, and if not, find the odd set that shows it.
