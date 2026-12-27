---
title: The milestone
---

The algorithm of Section 12.3 never solves a linear program. It finds a tree and a matching. Now we show that its tour is close to the value $\operatorname{sub}$ of the subtour relaxation. This is stronger than a comparison with $\operatorname{opt}$, because $\operatorname{sub} \le \operatorname{opt}$. And it says something about the program itself: its value is never far from the truth.

In Section 12.3 we took a best tour apart. It gave us a tree, and it gave us two matchings. A solution $x$ of the relaxation is not a tour, and it can have fractions. We need two other ways to take $x$ apart. Both come from theorems about polytopes that we have already proved.

## A point with halves

::: example ex:trsp-prism (The prism)
Take two triangles 0, 1, 2 and 3, 4, 5 and the three edges 03, 14 and 25 between them. Each of these nine edges has the cost 1, and other pairs cost the length of a shortest path. Let $x_e = 1$ on the three edges between the triangles and $x_e = \frac12$ on the six edges of the triangles. Each vertex has the sum $1 + \frac12 + \frac12 = 2$. A cut around one vertex has the value 2, a cut around two vertices has at least 2, and a cut around three vertices has at least 3. So $x$ is a solution of the relaxation with $cx = 3 + 6 \cdot \frac12 = 6$.

*The tree.* A spanning tree has five edges, but $x$ has the sum 6. So we take $\frac56 x$, which has the sum 5. In @fig:trsp-milestone it is written as a mixture of six spanning trees. Each tree costs 5, and $\frac56 cx = 5$.

*The matching.* The tree with the edges 02, 14, 25, 34, 45 has odd degrees at the vertices 0, 1, 3 and 4. To repair them we need edges in each cut that has an odd number of these four vertices on each side. Take $\frac12 x$, with $\frac12$ and $\frac14$ on the edges. Each cut of $x$ has at least the value 2, so each cut of $\frac12 x$ has at least the value 1. By @thm:mpol-t-join this is enough for a mixture of joins. The cost of $\frac12 x$ is 3, and in fact two edges, 03 and 14, are enough.
:::

::: figure fig:trsp-milestone {fig=c7-trsp-milestone width=0.98}
The two ways to use the point $x$ of the prism. (a) The point $x$, with 1 on the thick edges and $\frac12$ on the thin ones. (b) The point $\frac56 x$ is a mixture of six spanning trees. The number under each tree is its weight. (c) The point $\frac12 x$ has at least the value 1 on each cut. The squares are the odd vertices of the second tree, and the dashed curve is a cut with one of them on its inner side.
:::

You can check the mixture by hand. Each of the three edges between the triangles must have the total weight $\frac56 = \frac{10}{12}$. The edge 03 is in all trees except the second one, which has the weight $\frac{2}{12}$. That is right.

## The theorem

::: theorem thm:trsp-milestone (Wolsey 1980, Shmoys and Williamson 1990) {lean="none: Mathlib has no spanning tree polytope and no T-joins; the Go tests check the bound for random points"}
Let $c$ be the costs of an instance of the metric travelling salesman problem with $n \ge 3$ vertices, and let $\operatorname{sub}$ be the value of its subtour relaxation. The tour of @alg:trsp-christofides costs at most
$$ \Bigl( \frac32 - \frac1n \Bigr) \operatorname{sub} . $$ {#eq:trsp-milestone}
So $\operatorname{sub} \le \operatorname{opt} \le ( \frac32 - \frac1n ) \operatorname{sub}$.
:::

::: proof
Let $x$ be a best solution of the relaxation, so $cx = \operatorname{sub}$. Let $G$ be the complete graph on $V$. For a set $U$ let $E[U]$ be the set of the edges with both ends in $U$. Add the equations $x(\delta(v)) = 2$ over all $v \in U$. Each edge in $E[U]$ is counted twice, and each edge in $\delta(U)$ once. So
$$ 2 x(E[U]) + x(\delta(U)) = 2 \lvert U \rvert \qquad \text{for each } U \subseteq V . $$ {#eq:trsp-inside}

*Step 1: the tree costs at most $\frac{n-1}{n} cx$.* Let $z = \frac{n-1}{n} x$. We show that $z$ is in the spanning tree polytope of $G$. By @thm:spst-tree-polytope we have to check three things.

- We have $z \ge 0$.
- For $U = V$ the cut is empty, so @eq:trsp-inside gives $x(E) = n$ and $z(E) = n - 1$.
- For $\emptyset \neq U \subsetneq V$ we have $x(\delta(U)) \ge 2$. So @eq:trsp-inside gives $x(E[U]) \le \lvert U \rvert - 1$. The factor $\frac{n-1}{n}$ is less than 1, and so $z(E[U]) \le \lvert U \rvert - 1$ too.

So $z$ is a convex combination of the incidence vectors of spanning trees. By @prop:pldy-linear-over-hull some spanning tree has a cost of at most $cz$. The tree $T$ of the algorithm is a cheapest one, so $c(T) \le cz = \frac{n-1}{n} \, cx$.

*Step 2: the matching costs at most $\frac12 cx$.* Let $S$ be the set of the vertices with an odd degree in $T$. We do not know which set it is, and we do not have to know it. The point $\frac12 x$ is nonnegative, and $\frac12 x(\delta(U)) \ge 1$ for each $U$ with $\emptyset \neq U \subsetneq V$. If $\lvert U \cap S \rvert$ is odd, then $U$ is not empty, and $U \neq V$ because $\lvert S \rvert$ is even. So $\frac12 x$ satisfies the system @eq:mpol-join-system for the set $S$ in the place of $T$. Now $c \ge 0$, and @thm:mpol-t-join gives an $S$-join $J$ with $c(J) \le \frac12 cx$.

It remains to compare the join with the matching $M$. By @thm:wmat-t-join a cheapest $S$-join costs as much as a cheapest perfect matching on $S$ with the distances $d(s, t)$ of $G$ as costs. The triangle inequality says that no path in $G$ from $s$ to $t$ is cheaper than the edge $st$, so $d(s, t) = c(st)$. So $M$ is such a matching, and $c(M) \le c(J) \le \frac12 cx$.

*Step 3: together.* The Euler circuit costs $c(T) + c(M)$, and the shortcuts do not make it more expensive (@lem:trsp-shortcut). So the tour costs at most
$$ \frac{n-1}{n} \, cx + \frac12 \, cx = \Bigl( \frac32 - \frac1n \Bigr) \operatorname{sub} . $$
The tour also costs at least $\operatorname{opt}$. This proves the last line.
:::

This is the milestone of the volume. Look at what the proof uses. The spanning tree polytope came from the greedy algorithm in Chapter 3. The $T$-join polyhedron has the same proof as the polytope of the perfect matchings in Chapter 6, by shrinking a cut. The matching itself comes from the algorithm of Edmonds in Chapter 5, and the Euler circuit from D1. Each piece is about an easy problem, and together they measure a hard one.

## What the proof does not do

*Nobody writes down the mixtures.* We used that $z$ is a mixture of trees and that some join costs at most $\frac12 cx$. We never computed one of them. The theorems about the polytopes say that they exist, and the algorithm then finds a tree and a matching that are at least as good.

*The two steps do not know each other.* Step 2 works for each tree $T$, because $\frac12 x$ is large on all cuts. This is generous. A cut with an even number of odd vertices on each side needs no edge of the join. If we could choose a tree that has many such cuts among the cuts with $x(\delta(U)) = 2$, a smaller point than $\frac12 x$ would do. This idea leads below $\frac32$, and Section 12.9 says how far.

*The triangle inequality is used in two places.* It is used for the shortcuts and for the equation $d(s, t) = c(st)$. Step 1 does not need it, and it is true for all costs, also for negative ones.

*The degree equations are used in step 1.* Section 3.6 has a weaker relaxation for spanning trees, with cuts only. The proof needs the inequalities $x(E[U]) \le \lvert U \rvert - 1$, and these follow from the cuts together with the degrees.

## A number for each run

The theorem gives $\operatorname{opt} / \operatorname{sub} \le \frac32 - \frac1n$ for each instance. The least upper bound of these quotients is the *integrality gap* of the relaxation, so this gap is at most $\frac32$. There is a second use that is more practical. After one run you have a tour $C$ and the number $\operatorname{sub}$, and $c(C) / \operatorname{sub}$ is a ratio for this one instance. On the map it is $\frac{42}{38} \approx 1.105$, and the theorem promises $\frac{11}{8} = 1.375$. For the 40 random towns of Section 12.9 the program finds $5469 : 5075.5 \approx 1.078$.

::: check chk:trsp-milestone
1. For a tour $x$ of five vertices, write $\frac45 x$ as a mixture of spanning trees.
2. Where does step 2 use that $\lvert S \rvert$ is even?
3. Let $n = 4$ and $x_e = \frac23$ for all six pairs. Check the inequality for $z = \frac34 x$ and a set $U$ with three vertices.
4. A run returns a tour of 1300 km for 100 towns, and $\operatorname{sub} = 1250$. Which bounds for $\operatorname{opt}$ do you have? What does @eq:trsp-milestone add?
:::
