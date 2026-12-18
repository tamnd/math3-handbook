---
title: Measuring thin sets
---

Let us do the three computations of @fig:haus-opening with $k$ pieces in place of the numbers in the figure. For each set we cover it by small sets $U_1, U_2, \dots$ of diameters $d_j$, and we look at the sum $\sum_j d_j^{\,s}$ for an exponent $s \ge 0$.

The quarter circle. Cut it into $k$ arcs of angle $\pi/(2k)$. Each arc lies in the disc whose diameter is its chord, of length $d = 2 \sin(\pi/(4k))$. So
$$ \sum_j d_j = 2k \sin\frac{\pi}{4k} \to \frac{\pi}{2}, \qquad \sum_j d_j^{\,2} = 4k \sin^2 \frac{\pi}{4k} \to 0 . $$
With $s = 1$ the sums tend to the length of the arc, and with $s = 2$ they tend to $0$, the area of the arc.

The square. Cut the unit square into $k^2$ squares of side $1/k$ and diameter $\sqrt2/k$. Then $\sum_j d_j^{\,2} = k^2 \cdot 2/k^2 = 2$ for every $k$, while $\sum_j d_j = \sqrt2 \, k \to \infty$. For $s > 2$ the sum $2^{s/2} k^{2 - s}$ tends to $0$.

The Cantor set. The stage $C_k$ of @def:cpt-cantor-set has $2^k$ intervals of length $3^{-k}$, and they cover the Cantor set $C$. So
$$ \sum_j d_j^{\,s} = 2^k \, 3^{-ks} = \big( 2 \cdot 3^{-s} \big)^k . $$
This tends to $\infty$ if $2 \cdot 3^{-s} > 1$, and to $0$ if $2 \cdot 3^{-s} < 1$. The two cases meet at $3^s = 2$, that is at $s = \log 2/\log 3 \approx 0.6309$, where every sum is $1$.

So each set has one exponent at which its sums neither blow up nor tend to $0$: the exponent $1$ for the arc, $2$ for the square, and $\log 2/\log 3$ for the Cantor set. The Hausdorff dimension makes this precise. There is a gap in the argument: we used one cover for each $k$, and a cleverer cover might give smaller sums. So the covers give only upper bounds. A lower bound needs an argument about every cover, and @sec:haus-self-similar gives one.

::: check chk:haus-thin
1. For the cover of $C$ by $C_k$, find $\sum_j d_j$. Which fact of Chapter 3 does its limit agree with?
2. Cover $[0, 1]$ by $k$ intervals of length $1/k$. Find $\sum_j d_j^{\,s}$ for $s = \frac12$, $1$ and $2$, and their limits.
3. Why do the covers of this section give only upper bounds?
:::
