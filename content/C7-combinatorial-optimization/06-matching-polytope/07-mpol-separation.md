---
title: To find a violated odd cut
---

<<<<<<< HEAD
A program gives the edges between six vertices $0, \dots, 5$ the following values. All other edges have the value 0.
=======
A program gives the six vertices $0, \dots, 5$ the following values. All other edges have the value 0.
>>>>>>> origin/main

| edge | 01 | 02 | 12 | 03 | 24 | 34 | 35 | 45 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $10 x_e$ | 8 | 1 | 2 | 1 | 7 | 1 | 8 | 2 |

The sum at each vertex is 1. Does $x$ lie in $\operatorname{PM}(K_6)$? By @thm:mpol-edmonds we have to look at the ten splits into $3 + 3$. Try to find the violated one. The set $\{0, 1, 2\}$ has the cut $\{03, 24\}$ with the value $\frac{1 + 7}{10} = \frac{8}{10} < 1$. So $x$ is not a mixture of perfect matchings.

For 60 vertices there are more than $10^{17}$ splits. A smallest cut of any kind is easy to find, but it can have even sides.

## The smallest odd cut in the tree

Let $u_e \ge 0$ be capacities, and let $T$ be a nonempty set with an even number of vertices. We look for a set $U$ with $\lvert U \cap T \rvert$ odd for which $u(\delta(U))$ is as small as possible. For matchings we take $u = x$ and $T = V$. A Gomory-Hu tree (@def:fcut-gomory-hu-tree) has for each two vertices a smallest cut between them. It has only $n - 1$ edges.

::: theorem thm:mpol-padberg-rao (Padberg and Rao) {lean="none: Mathlib has no Gomory-Hu trees; checked by the Go tests"}
Let $G = (V, E)$ be a graph with capacities $u \ge 0$, let $T \subseteq V$ have an even number $\lvert T \rvert \ge 2$ of vertices, and let $H$ be a Gomory-Hu tree of $G$ on $V$. Consider the edges of $H$ whose removal splits $T$ into two odd parts. There is at least one, and one with the smallest label gives a smallest cut $\delta(U)$ of $G$ with $\lvert U \cap T \rvert$ odd.
:::

::: proof
Let $F$ be the set of the tree edges that split $T$ oddly. First, a vertex $v$ has an odd number of edges in $F$ exactly if $v \in T$. For the branches of $H$ at $v$ contain together $\lvert T \rvert$ or $\lvert T \rvert - 1$ vertices of $T$, and the second number, the odd one, occurs for $v \in T$. So the number of the branches with an odd number of vertices of $T$ is odd exactly for $v \in T$.

Now let $\delta(U)$ be any cut of $G$ with $\lvert U \cap T \rvert$ odd. Add the numbers of edges in $F$ over all $v \in U$. The sum is odd, and an edge of $F$ with both ends in $U$ counts twice. So some edge $xy \in F$ has exactly one end in $U$. A set $U$ of this kind exists, for example $U = \{t\}$ with $t \in T$, so $F$ is not empty. The set $U$ separates $x$ from $y$, and the label of $xy$ is the capacity of a smallest cut between $x$ and $y$. So the label is at most $u(\delta(U))$. The edge $xy$ itself gives a cut that splits $T$ oddly. So no such cut is smaller than the smallest label in $F$.
:::

::: algorithm alg:mpol-odd-cut (Smallest odd cut) {lean="none: checked by the Go tests"}
Input: a graph $G$ with capacities $u \ge 0$, and a set $T$ of vertices with $\lvert T \rvert \ge 2$ even.
<<<<<<< HEAD

=======
>>>>>>> origin/main
1. Find a Gomory-Hu tree $H$ of $G$ with @alg:fcut-gomory-hu.
2. For each edge $e$ of $H$ find one of the two parts of $H$ without $e$, and count its vertices in $T$.
3. Among the edges with an odd count choose one with the smallest label. Return its part $U$ and its label.
:::

The algorithm stops, since $H$ has $n - 1$ edges. The theorem says that its answer is right. It computes $n - 1$ largest flows, and steps 2 and 3 take $O(n^2)$ steps more, with one search through the tree for each edge.

```go file=examples/C7/matchpoly/oddcut.go region=odd-cut
tree, _ := flows.CutTree(n, edges)
best := -1
splits := Splits(n, tree, inT)
for i, s := range splits {
    if s.Odd && (best < 0 || s.Edge.Cap < splits[best].Edge.Cap) {
        best = i
    }
}
return splits[best]
```

::: example ex:mpol-odd-cut (The tree of six vertices)
For the values of this section the program finds the tree in @fig:mpol-odd-cut. In tenths its labels are 10 for 01 and 35, 4 for 12 and 45, and 8 for 24. The two smallest labels belong to the even splits $\{0, 1\}$ and $\{3, 5\}$ against the rest. They are of no use. Among the three odd edges the smallest label is 8, for the split $\{0, 1, 2\}$ and $\{3, 4, 5\}$. As $8 < 10$, this inequality is violated.
:::

::: figure fig:mpol-odd-cut {fig=c7-mpol-odd-cut width=0.95}
Left: the point of this section, with the values in tenths. The dashed line is the violated cut. Right: a Gomory-Hu tree with its labels. Solid edges split the six vertices into two odd parts, dotted edges into two even parts. The smallest label of a solid edge is 8.
:::

## What it gives

Let $y \in \mathbb{Q}^E$ be a point, and let $n$ be even. To separate $y$ from $\operatorname{PM}(G)$, first test $y \ge 0$ and the equations of the vertices. If they hold, run @alg:mpol-odd-cut with $u = y$ and $T = V$. If the smallest odd cut has at least the capacity 1, then $y$ is in the polytope. Otherwise we have a violated inequality. This solves the separation problem (@def:pldy-separation-problem) in polynomial time. All inequalities have the coefficients 0 and 1. So @thm:pldy-gls says that a cheapest perfect matching can be found in polynomial time from the theorem of Edmonds and flows. The algorithm of Chapter 5 is faster.

The other two theorems have the same consequence.

- For the $T$-join polyhedron with $\lvert T \rvert$ even test $y \ge 0$, and then use the algorithm with the set $T$. If $T$ is empty, the first test is enough.
- For the matching polytope test $y \ge 0$ and the vertices, and build the point $\widehat y$ on two copies as in the proof of @thm:mpol-matching-polytope. If an odd set $W = A \cup B'$ has a cut below 1, then by the proof the odd one of $A \setminus B$ and $B \setminus A$ violates its blossom inequality.

::: pitfall pit:mpol-terminals (The right labels are not enough)
In the prism with $1/3$ on each edge, a smallest cut between any two vertices has the capacity $1$. So the path $a, b, c, d, e, f$ with the label $1$ on each edge gives the right number for each pair. But it is no Gomory-Hu tree: its edge $bc$ splits off the set $\{a, b\}$, and $u(\delta(\{a, b\})) = 4/3$. For $T = \{b, c\}$ this edge is the only odd one, and its set is not a smallest odd cut. The proof needs that each edge of the tree gives a cut of its label.
:::

::: check chk:mpol-separation
1. In the example, let $T = \{0, 5\}$. Which edges of the tree split $T$ oddly? What is the smallest such cut?
2. Why does the theorem need $u \ge 0$?
3. A tree has only labels of at least 1. Is $x$ then in the polytope, if the equations hold? Must a point of the polytope have a tree with labels of at least 1?
4. The equations of the vertices hold. Why does one tree give at most $n - 3$ violated odd cuts?
:::
