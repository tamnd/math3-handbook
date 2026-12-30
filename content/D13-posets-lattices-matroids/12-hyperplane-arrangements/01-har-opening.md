---
title: Three cuts of a cake
---

Cut a flat cake with three straight cuts that run across the whole cake. How many pieces do you get? It depends on the cuts, and @fig:har-cuts shows the four cases. In this chapter all sets of lines, planes and hyperplanes are finite. This section only counts and computes; the rest of the chapter gives the proofs.

## Four positions of three lines

Think of the cake as the real plane $\mathbb{R}^2$ and of the cuts as three lines $a$, $b$, $c$. Up to the shape of the pieces, there are four cases.

1. No two of the lines are parallel, and no point lies on all three. The lines meet in three points $ab$, $ac$ and $bc$, and they cut the plane into $7$ pieces.
2. The three lines pass through one point $abc$. They cut the plane into $6$ pieces.
3. The lines $a$ and $b$ are parallel, and $c$ crosses them in the points $ac$ and $bc$. Again there are $6$ pieces.
4. The three lines are parallel. They meet nowhere and give $4$ pieces.

The number of pieces does not depend on the angles or on the distances between the lines. It depends only on which lines meet and how many lines pass through each point of intersection.

## The order of the intersections

In each case take the set $L$ of the plane $\mathbb{R}^2$, the three lines and the points where at least two lines meet. Order it by reverse inclusion: $x \le y$ when $y \subseteq x$. The plane is the least element, the lines come next, and the points are at the top. The bottom row of @fig:har-cuts shows these four posets.

Now compute the Möbius function $\mu(x) = \mu(\mathbb{R}^2, x)$ with the recursion @eq:mob-recursion. The plane has $\mu = 1$. Each line covers only the plane, so it has $\mu = -1$. A point $x$ on $k$ lines lies above the plane and these $k$ lines, so
$$ \mu(x) = -(1 - k) = k - 1 . $$
Weight each element $x$ of $L$ with $t^{\dim x}$, where $\dim x$ is $2$, $1$ or $0$, and add:
$$ \sum_{x \in L} \mu(x) \, t^{\dim x} = t^2 - 3t + \sum_{\text{points } x} \bigl(k(x) - 1\bigr) , $$
where $k(x)$ is the number of lines through the point $x$. The four cases give the following table.

| Case | Points | Polynomial | Value at $t = -1$ | Pieces |
| --- | --- | --- | --- | --- |
| 1 | $ab$, $ac$, $bc$ | $t^2 - 3t + 3$ | $7$ | $7$ |
| 2 | $abc$ | $t^2 - 3t + 2$ | $6$ | $6$ |
| 3 | $ac$, $bc$ | $t^2 - 3t + 2$ | $6$ | $6$ |
| 4 | none | $t^2 - 3t$ | $4$ | $4$ |

In each case the value at $t = -1$ is the number of pieces. Cases 2 and 3 have different posets and the same polynomial. @sec:har-intersections calls this polynomial the characteristic polynomial, and @sec:har-supersolvable names the theorem behind the last two columns.

## Points over a finite field

Replace $\mathbb{R}$ by the field $\mathbb{F}_p$ with $p$ elements, for a prime $p$, and keep the equations of the lines. In case 1 take the lines $x = 0$, $y = 0$ and $x + y = 1$. A point $(x, y)$ of $\mathbb{F}_p^2$ lies on none of them when $x \neq 0$, $y \neq 0$ and $y \neq 1 - x$. For $x = 1$ this leaves the $p - 1$ values $y \neq 0$. For each of the $p - 2$ values $x \notin \{0, 1\}$ it leaves $p - 2$ values of $y$. So the number of points on no line is
$$ (p - 1) + (p - 2)^2 = p^2 - 3p + 3 , $$
the polynomial of case 1 at $t = p$. @sec:har-finite-field proves that this holds for all equations with integer coefficients and all large primes.

::: check chk:har-opening

1. Two lines cross in one point. Find the poset $L$, the values of $\mu$, the polynomial and the number of pieces.
2. Take the three lines of case 1 and add a fourth line through the point $ab$ that is not parallel to $c$. Find the points, the polynomial and its value at $t = -1$.
3. In case 4 take the lines $x = 0$, $x = 1$ and $x = 2$ in $\mathbb{F}_p^2$ with $p \ge 3$. Count the points on no line, and compare with the polynomial of case 4 at $t = p$.
:::
