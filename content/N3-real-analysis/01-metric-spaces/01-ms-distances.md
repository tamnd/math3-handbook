---
title: Distances on the line and in the plane
---

On the real line the distance between two numbers $x$ and $y$ is $|x - y|$, the length of the interval between them. N1 used this distance in each definition of a limit: $a_n \to L$ means that $|a_n - L|$ becomes and stays small (@def:sequence-limit). Three facts about it did most of the work. For all real $x$, $y$ and $z$:

1. $|x - y| \ge 0$, and $|x - y| = 0$ only for $x = y$;
2. $|x - y| = |y - x|$;
3. $|x - z| \le |x - y| + |y - z|$.

The first two follow from the rules of the absolute value (@prop:reals-abs-rules). The third is the triangle inequality of N1 (@thm:reals-triangle) applied to the two numbers $x - y$ and $y - z$, whose sum is $x - z$. In words, the third rule says that a detour through a third point $y$ is never shorter than the direct way from $x$ to $z$ (@fig:ms-triangle).

::: figure fig:ms-triangle {fig=n3-ms-triangle width=0.9}
The triangle inequality $d(x, z) \le d(x, y) + d(y, z)$ as a detour. (a) The way from $x$ to $z$ through $y$ is longer than the straight way. (b) When $y$ lies on the segment from $x$ to $z$, the detour costs nothing and the two sides are equal.
:::

## Three distances in the plane

A point of the plane is a pair $x = (x_1, x_2)$ of real numbers. There are several natural ways to measure the distance between two points $x$ and $y$ of the plane. Each way combines the two differences $|x_1 - y_1|$ and $|x_2 - y_2|$ of the coordinates.

The [Euclidean distance]{.idx} is the length of the segment from $x$ to $y$, by the theorem of Pythagoras:
$$ d_2(x, y) = \sqrt{(x_1 - y_1)^2 + (x_2 - y_2)^2} . $$
The [taxicab distance]{.idx} is the length of a shortest path from $x$ to $y$ that moves only parallel to the axes, as a car in a city of square blocks:
$$ d_1(x, y) = |x_1 - y_1| + |x_2 - y_2| . $$
The [maximum distance]{.idx} is the larger of the two differences:
$$ d_\infty(x, y) = \max \big( |x_1 - y_1|, |x_2 - y_2| \big) . $$
A king on a chessboard needs $d_\infty(x, y)$ moves to go from the square $x$ to the square $y$, since one move changes each coordinate by at most 1.

::: example ex:ms-three-distances (Three distances between two points)
Let $x = (1, 2)$ and $y = (4, 6)$. The differences of the coordinates are $3$ and $4$. So $d_2(x, y) = \sqrt{9 + 16} = 5$, $d_1(x, y) = 3 + 4 = 7$ and $d_\infty(x, y) = \max(3, 4) = 4$.
:::

In the example $d_\infty \le d_2 \le d_1$, and this holds for all pairs of points. Write $a = |x_1 - y_1|$ and $b = |x_2 - y_2|$. Then $\max(a, b)^2 \le a^2 + b^2 \le (a + b)^2$, and square roots keep the order of nonnegative numbers. Also $a + b \le 2 \max(a, b)$. So
$$ d_\infty(x, y) \le d_2(x, y) \le d_1(x, y) \le 2\, d_\infty(x, y) . $$ {#eq:ms-plane-comparison}
These inequalities explain @fig:ms-opening. The set of the points at $d_1$-distance at most 1 from the origin lies inside the disc, and the disc lies inside the square of the points at $d_\infty$-distance at most 1.

The taxicab distance has many shortest paths between two points, as @fig:ms-taxicab-paths shows, while the Euclidean distance has one, the segment.

::: figure fig:ms-taxicab-paths {fig=n3-ms-taxicab-paths width=0.6}
Four of the shortest paths along the streets from $p = (0, 0)$ to $q = (4, 3)$. Each one goes 4 blocks to the right and 3 blocks up, in some order, so it has length $7 = d_1(p, q)$. There are $\binom{7}{3} = 35$ such paths. The dashed segment has length $5 = d_2(p, q)$, but it crosses the blocks.
:::

## The triangle inequality in the plane

Each of the three distances satisfies the three rules of the distance on the line. The first two rules are clear from the formulas for all three. For the triangle inequality, $d_1$ and $d_\infty$ follow from the line. Take three points $x$, $y$ and $z$ of the plane, and apply the triangle inequality of the line to each coordinate:
$$ |x_i - z_i| \le |x_i - y_i| + |y_i - z_i| \qquad (i = 1, 2) . $$
Adding the two inequalities gives $d_1(x, z) \le d_1(x, y) + d_1(y, z)$. For $d_\infty$, each right side is at most $d_\infty(x, y) + d_\infty(y, z)$, so the larger of the two left sides is at most this sum too.

For $d_2$ the coordinates mix under the square root, and we need one more inequality. We state it for lists of any length $n$, since @sec:ms-function-spaces needs it in that form.

::: lemma lem:ms-cauchy-schwarz-sums (Cauchy-Schwarz inequality for sums)
For real numbers $a_1, \dots, a_n$ and $b_1, \dots, b_n$,
$$ \Big| \sum_{k=1}^n a_k b_k \Big| \le \Big( \sum_{k=1}^n a_k^2 \Big)^{1/2} \Big( \sum_{k=1}^n b_k^2 \Big)^{1/2} . $$
:::

::: proof
Put $A = \sum a_k^2$, $B = \sum b_k^2$ and $C = \sum a_k b_k$. If $A = 0$, then each $a_k$ is 0 and both sides are 0. Let $A > 0$. For each real $t$ the sum of squares
$$ q(t) = \sum_{k=1}^n (t a_k + b_k)^2 = A t^2 + 2 C t + B $$
is at least 0. Take $t = -C/A$, where the quadratic $q$ has its least value. Then $q(-C/A) = B - C^2/A \ge 0$, so $C^2 \le AB$. Taking square roots gives $|C| \le \sqrt{A}\sqrt{B}$.
:::

::: lean lem:ms-cauchy-schwarz-sums
:::

::: proposition prop:ms-euclidean-triangle (Triangle inequality for the Euclidean distance)
For all points $x$, $y$ and $z$ of $\mathbb{R}^n$, with $d_2(x, y) = \big( \sum_{k=1}^n (x_k - y_k)^2 \big)^{1/2}$,
$$ d_2(x, z) \le d_2(x, y) + d_2(y, z) . $$
:::

::: proof
Put $a_k = x_k - y_k$ and $b_k = y_k - z_k$, so that $a_k + b_k = x_k - z_k$. By @lem:ms-cauchy-schwarz-sums,
$$ \sum (a_k + b_k)^2 = \sum a_k^2 + 2 \sum a_k b_k + \sum b_k^2 \le \sum a_k^2 + 2 \Big(\sum a_k^2\Big)^{1/2} \Big(\sum b_k^2\Big)^{1/2} + \sum b_k^2 . $$
The right side is the square of $(\sum a_k^2)^{1/2} + (\sum b_k^2)^{1/2}$. So $d_2(x, z)^2 \le \big(d_2(x, y) + d_2(y, z)\big)^2$, and the square root of both sides gives the claim.
:::

::: lean prop:ms-euclidean-triangle
:::

The same formulas define $d_1$, $d_2$ and $d_\infty$ on $\mathbb{R}^n$ for each $n$, with sums and maxima over $n$ coordinates. The proofs above work for each $n$ without change. In place of @eq:ms-plane-comparison we get $d_\infty \le d_2 \le d_1 \le n\, d_\infty$, since a sum of $n$ terms is at most $n$ times the largest one.

## The three rules

All the distances so far obey the same three rules. Nothing else about the line or the plane entered the proofs in N1 that limits are unique or that a convergent sequence is bounded. So the next section takes the three rules as the definition of a distance on any set, and then finds examples far from the plane.

::: check chk:ms-distances
1. Compute $d_1$, $d_2$ and $d_\infty$ for the points $(-1, 3)$ and $(2, -1)$ of the plane.
2. Find all points $x$ of the plane with $d_1(x, 0) = d_\infty(x, 0)$.
3. Check @eq:ms-plane-comparison for the points $(0, 0)$ and $(1, 1)$, and find when $d_1(x, y) = 2\, d_\infty(x, y)$.
:::

## Norms on R^n {#sec:ms-norms-link link=N2}

N2 meets the three distances in the form of norms. The [[norm]] of a vector measures its length, and the distance between two points is the norm of their difference. The [[euclidean-norm]] gives $d_2$, the [[one-norm]] gives $d_1$, and the [[max-norm]] gives $d_\infty$. In N2 these norms are [[equivalent-norms]]: each is at most a constant times each other, as in @eq:ms-plane-comparison. Chapter 7 studies norms on spaces of any dimension, and shows that on spaces of functions two norms need not be equivalent.
