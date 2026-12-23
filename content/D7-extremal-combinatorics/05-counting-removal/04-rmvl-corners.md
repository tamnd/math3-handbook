---
title: Corners and progressions
---

Mark some points of the square grid $[n]^2 = \{1, \dots, n\}^2$. A *corner* is a set of three points $(x, y)$, $(x + d, y)$, $(x, y + d)$ with a whole number $d > 0$. How many points can we mark without a corner?

::: example ex:rmvl-grid-four (The grid with 16 points)
In $[4]^2$ the answer is 11. @fig:rmvl-corners (b) shows 11 marked points without a corner. For the upper bound we cover 15 of the 16 points by five disjoint corners:
$$ \begin{aligned} &(1,1), (2,1), (1,2); \qquad (3,1), (4,1), (3,2); \qquad (1,3), (2,3), (1,4); \\ &(3,3), (4,3), (3,4); \qquad (2,2), (4,2), (2,4) . \end{aligned} $$
The first four have $d = 1$, and the last one has $d = 2$. A marked set without a corner misses at least one point in each of them, so it has at most $16 - 5 = 11$ points.
:::

The part of the marked points is $\frac{11}{16}$ for $n = 4$. For large $n$ the part tends to 0.

::: theorem thm:rmvl-corners (Corners theorem, Ajtai and Szemerédi)
For each $\varepsilon > 0$ there is an $n_0$ with the following property. For all $n \ge n_0$, every set $A \subseteq [n]^2$ with at least $\varepsilon n^2$ points contains three points $(x, y)$, $(x + d, y)$, $(x, y + d)$ with a whole number $d > 0$.
:::

This is the **corners theorem**. The proof below is by J. Solymosi [@solymosi2003]. Its plan: we use lines as vertices of a graph. Take the vertical lines, the horizontal lines and the diagonals $x + y = s$. Two lines are adjacent if they meet in a point of $A$. Each point of $A$ lies on one line of each kind, so it gives a triangle. If there are no other triangles, the graph has too few triangles for the number of its disjoint ones. Another triangle is a corner, perhaps with a negative $d$. @fig:rmvl-corners (a) shows such a triangle. A symmetric subset of $A$ repairs the sign.

::: figure fig:rmvl-corners {fig=d7-rmvl-corners width=1}
(a) A grid with 36 points. One vertical line, one horizontal line and one diagonal meet in the three points $(2, 2)$, $(5, 2)$ and $(2, 5)$. These points form a corner with $d = 3$. (b) The grid $[4]^2$ with 11 marked points and no corner. The five triangles are the disjoint corners of @ex:rmvl-grid-four. Each of them has an unmarked point, drawn as a small ring.
:::

::: proof
We may assume that $\varepsilon \le 1$.

*A symmetric subset.* For a pair of whole numbers $z$ let $A_z = A \cap (z - A)$, the set of all $p \in A$ with $z - p \in A$. The sum of $\lvert A_z \rvert$ over all $z$ counts the ordered pairs of points of $A$, so it is $\lvert A \rvert^2 \ge \varepsilon^2 n^4$. Only the $(2n - 1)^2 < 4n^2$ vectors $z$ with coordinates between 2 and $2n$ count. So some $B = A_z$ has at least $\eta n^2$ points with $\eta = \frac{\varepsilon^2}{4}$. If $p \in B$, then $z - p \in B$.

*The graph.* Let $G$ be the graph whose vertices are the $n$ lines $x = a$, the $n$ lines $y = b$ with $1 \le a, b \le n$, and the $2n - 1$ lines $x + y = s$ with $2 \le s \le 2n$. Let $N = 4n - 1$ be the number of its vertices. Two lines of different kinds meet in one point, and they are adjacent if this point is in $B$. Each point of $B$ is on three of the lines, and these form a triangle. Triangles of different points have no common edge, because an edge determines the point where its lines meet.

*Another triangle.* So at least $\lvert B \rvert \ge \eta n^2$ deletions are needed to destroy all triangles of $G$. Since $N^2 < 16 n^2$, this is more than $\frac{\eta}{16} N^2$. By @thm:rmvl-triangle-removal for $\frac{\eta}{16}$ there is a $\delta > 0$, which depends only on $\varepsilon$, such that $G$ has more than $\delta N^3 \ge 27 \delta n^3$ triangles. The points of $B$ give at most $n^2$ of them. So for $n \ge n_0 = \lceil \frac{1}{27 \delta} \rceil$ there is a triangle of $G$ whose lines have no common point. Let the lines be $x = a$, $y = b$ and $x + y = s$, and let $d = s - a - b$. Then $d \ne 0$, and the three points of intersection
$$ (a, b), \qquad (a, s - a) = (a, b + d), \qquad (s - b, b) = (a + d, b) $$
are in $B$.

*The sign.* If $d > 0$, these points are a corner in $A$. If $d < 0$, we apply the map $p \mapsto z - p$, which maps $B$ to itself. With $(a', b') = z - (a, b)$ the images are $(a', b')$, $(a', b' - d)$ and $(a' - d, b')$. This is a corner in $A$ with $-d > 0$.
:::

::: pitfall pit:rmvl-corner-sign (The sign of $d$)
A set can contain the three points with a negative $d$ and none with a positive $d$. In $[3]^2$ take the points $(1,3), (2,3), (3,3), (1,2), (3,2), (2,1), (3,1)$. There is no corner, but $(3,3)$, $(2,3)$, $(3,2)$ have the form with $d = -1$. So the last step of the proof is necessary.
:::

## Roth's theorem

A corner becomes a progression when we project along a diagonal.

::: corollary cor:rmvl-roth (Roth)
For each $\varepsilon > 0$ there is an $n_0$ such that for all $n \ge n_0$ every set $S \subseteq \{1, \dots, n\}$ with at least $\varepsilon n$ members contains three terms $a$, $a + d$, $a + 2d$ of an arithmetic progression with $d > 0$. In other words, $r_3(n) = o(n)$.
:::

::: proof
Let $A$ be the set of all $(x, y) \in [2n]^2$ with $x - y \in S$. For each $s \in S$ and each $y \in \{1, \dots, n\}$ the point $(s + y, y)$ is in $A$. So $\lvert A \rvert \ge n \lvert S \rvert \ge \varepsilon n^2 = \frac{\varepsilon}{4} (2n)^2$. For large $n$ the set $A$ contains a corner $(x, y)$, $(x + d, y)$, $(x, y + d)$ with $d > 0$, by @thm:rmvl-corners for $\frac{\varepsilon}{4}$. The differences of the coordinates are $x - y$, $x - y + d$ and $x - y - d$. So $S$ contains the progression $x - y - d$, $x - y$, $x - y + d$.
:::

The corollary holds for every dense set, whatever its structure is. The even numbers contain progressions for a simple reason, and a random set contains many of them. The proof does not ask which case we have.

::: example ex:rmvl-density-needed (How large must $n$ be?)
For $\varepsilon = \frac{1}{2}$ the best $n_0$ comes from the values of $r_3(n)$. The table in @sec:rmvl-computing gives $r_3(14) = 8 \ge \frac{14}{2}$, $r_3(16) = 8 = \frac{16}{2}$ and $r_3(n) < \frac{n}{2}$ for $17 \le n \le 24$. Larger $n$ are no exception, since $r_3(n + 8) \le r_3(n) + r_3(8) = r_3(n) + 4$ by @eq:rmvl-subadditive. So $n_0 = 17$. The proof with the regularity lemma gives a number that nobody can write down.
:::

## Longer progressions and Fourier analysis {#sec:rmvl-d8-link link=D8}

Roth's proof of 1953 uses no graphs. It compares the number of progressions in a set $S$ with the number in a random set of the same density. The difference is a sum over the Fourier coefficients of $S$. If a coefficient is large, then $S$ is denser on a long progression, and one starts again there. This gives a far better bound than the removal lemma. The best upper bound for $r_3(n)$ comes from Z. Kelley and R. Meka [@kelleymeka2023], and it has a form similar to Behrend's lower bound @eq:rmvl-behrend.

E. Szemerédi proved in 1975 that a dense set of whole numbers contains progressions of each length [@szemeredi1975]. The regularity lemma began as a tool in this proof. The way of this chapter also leads there. For four terms one replaces the lines by planes and the graph by a hypergraph with three vertices in each edge. A removal lemma for hypergraphs, which we state in @sec:rmvl-testing, then does the work. D8 Additive Combinatorics proves Roth's theorem with Fourier analysis, constructs Behrend's sets, and treats the longer progressions.

::: check chk:rmvl-corners
1. Which three lines of the graph in the proof belong to the point $(2, 3)$? Which edges do they have?
2. The set $S = \{1, 2, 4\}$ has no three terms in progression. How many points has the set $A$ in the proof of @cor:rmvl-roth for $n = 4$?
3. Why is $d$ not 0 for a triangle whose lines have no common point?
:::
