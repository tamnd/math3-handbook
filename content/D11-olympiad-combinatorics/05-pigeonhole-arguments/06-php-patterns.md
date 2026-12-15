---
title: Monotone patterns
---

The Erdős-Szekeres theorem of D1 Chapter 4 says that every sequence of $rs + 1$ distinct real numbers has an increasing subsequence of length $r + 1$ or a decreasing subsequence of length $s + 1$ (@thm:erdos-szekeres). Its proof was a pigeonhole step. Give each term the length of the longest increasing subsequence that ends at it. If no label exceeds $r$, then $rs + 1$ terms share $r$ labels, and some label is shared by $s + 1$ terms. Two terms with the same label cannot increase from left to right, since then the later one would get a larger label. So those $s + 1$ terms decrease.

The theorem finds order in any long enough sequence. This section uses it, and then proves a version for points in the plane, where the order is in the slopes.

## Sequences in use

::: example ex:php-points-chain (A chain of points)
Let $n^2 + 1$ points in the plane have different $x$-coordinates and different $y$-coordinates. Then $n + 1$ of them form a chain that rises from left to right, or a chain that falls. Sort the points by $x$, and read their $y$-coordinates in that order. This is a sequence of $n^2 + 1$ distinct numbers, and @thm:erdos-szekeres with $r = s = n$ gives an increasing or a decreasing subsequence of length $n + 1$.
:::

The step from sequences to points was to sort by one coordinate and read the other. With more coordinates, apply the theorem again to the chain that it gives. @exr:php-chain-space does this for points in space.

## Cups and caps

A set of points is in general position when no three of its points lie on one line and no two have the same $x$-coordinate. For such points, sorted by $x$, a rising chain is one in which every slope between neighbours is positive. Here is a finer pattern. A $k$-cup is a list of $k$ points $p_1, \dots, p_k$, sorted by $x$, in which the slopes of the segments $p_1 p_2, p_2 p_3, \dots, p_{k-1} p_k$ increase. The list bends upward, like the graph of $x^2$. A $k$-cap is a list in which the slopes decrease, so that it bends downward. Two points form both a 2-cup and a 2-cap.

::: theorem thm:php-cups-caps (Cups and caps)
Let $k, l \ge 2$, and let $f(k, l) = \binom{k + l - 4}{k - 2} + 1$. Then every set of $f(k, l)$ points in general position holds a $k$-cup or an $l$-cap [@erdos1935].
:::

For $k = 2$ or $l = 2$, the number $f(k, l)$ is 2, and two points form a 2-cup and a 2-cap. For larger $k$ and $l$, Pascal's rule gives $f(k - 1, l) + f(k, l - 1) - 1 = f(k, l)$, since
$$ \binom{k + l - 5}{k - 3} + \binom{k + l - 5}{k - 2} = \binom{k + l - 4}{k - 2} . $$

::: proof
We use induction on $k + l$, and the cases with $k = 2$ or $l = 2$ hold. Let $k, l \ge 3$, and let $S$ be a set of $f(k, l)$ points in general position with no $k$-cup and no $l$-cap. Let $T$ be the set of the points of $S$ that are the last point of some $(k - 1)$-cup.

The set $S \setminus T$ has no $(k - 1)$-cup, since the last point of such a cup would be in $T$. It has no $l$-cap either. So $\lvert S \setminus T \rvert < f(k - 1, l)$ by the induction hypothesis, that is, $\lvert S \setminus T \rvert \le f(k - 1, l) - 1$. Then
$$ \lvert T \rvert \ge f(k, l) - f(k - 1, l) + 1 = f(k, l - 1) . $$
By the induction hypothesis, $T$ holds a $k$-cup or an $(l - 1)$-cap. A $k$-cup is excluded, so $T$ holds an $(l - 1)$-cap $q_1, q_2, \dots, q_{l-1}$, sorted by $x$.

The point $q_1$ is in $T$, so it is the last point of a $(k - 1)$-cup $p_1, \dots, p_{k-2}, q_1$. Compare the slope $a$ of $p_{k-2} q_1$ with the slope $b$ of $q_1 q_2$. They differ, since no three points lie on a line. If $a < b$, then $p_1, \dots, p_{k-2}, q_1, q_2$ is a $k$-cup. If $a > b$, then $p_{k-2}, q_1, q_2, \dots, q_{l-1}$ is an $l$-cap. Both are excluded, and this contradiction proves the theorem.
:::

The pigeonhole principle is the step that splits $S$ into $T$ and $S \setminus T$: one part must be large. The proof joins a cup that ends at $q_1$ with a cap that starts at $q_1$, and one of the two must grow by a point.

The count is exact: for all $k$ and $l$ there are sets of $f(k, l) - 1$ points in general position with no $k$-cup and no $l$-cap. For $k = l = 4$ the count is $\binom42 + 1 = 7$, and @fig:php-patterns shows six points with no 4-cup and no 4-cap.

## Convex polygons

A cup, joined in order and closed by the segment from its last point to its first, is a convex polygon, since all its turns go the same way. So is a cap. With $k = l = n$, @thm:php-cups-caps gives the next corollary. For points with no three on a line, turn the plane a little so that no two points have the same $x$-coordinate.

::: corollary cor:php-convex-polygon (Convex polygons)
Among any $\binom{2n - 4}{n - 2} + 1$ points of the plane with no three on a line, there are $n$ points that are the corners of a convex polygon.
:::

For $n = 4$ the corollary asks for 7 points, but 5 are enough. This was the question of Esther Klein that started the subject.

::: proposition prop:php-klein (Five points)
Among any five points of the plane with no three on a line, four are the corners of a convex quadrilateral.
:::

::: proof
The smallest convex polygon that holds the five points has some of them as corners. If it has four or five corners, four of those corners form a convex quadrilateral. Otherwise it is a triangle $ABC$, and the other two points $P$ and $Q$ lie inside it. The line $PQ$ passes through no corner, so it leaves two corners on one side, say $A$ and $B$, and the third on the other side. We show that no point of $A$, $B$, $P$, $Q$ lies in the triangle of the other three. The triangle $ABQ$ meets the line $PQ$ only at $Q$, so it misses $P$, and in the same way $ABP$ misses $Q$. The triangle $BPQ$ lies in $ABC$, and a corner of $ABC$ is not between two other points of $ABC$. So $BPQ$ holds $A$ only if $A$ is one of $B$, $P$, $Q$, which it is not. In the same way $APQ$ misses $B$. So the four points are the corners of a convex quadrilateral.
:::

::: figure fig:php-patterns {fig=d11-php-patterns}
Left: five points, three on the triangle around them and two inside. The line through the two inner points leaves two corners on one side, and these four points form the shaded convex quadrilateral. Right: six points with no 4-cup and no 4-cap. The solid path is a 3-cup and the dashed path is a 3-cap.
:::

Klein's question asked for the least number of points that force a convex $n$-gon. The answer is 5 for $n = 4$, by @prop:php-klein, and 9 for $n = 5$. The corollary gives the upper bound $\binom{2n-4}{n-2} + 1$, far above the true value, and the exact answer is unknown for large $n$.

::: check chk:php-patterns
1. Find the longest increasing and the longest decreasing subsequence of $3, 1, 4, 5, 9, 2, 6, 8, 7$, and compare their lengths with @thm:erdos-szekeres.
2. Show that the points $(0, 0)$, $(1, 1)$, $(2, 4)$, $(3, 9)$ form a 4-cup. Which lists of points form an $n$-cap for every $n$?
3. In the proof of @thm:php-cups-caps, why is $T$ not empty?
:::
