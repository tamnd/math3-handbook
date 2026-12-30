---
title: Counting regions
---

With @thm:zsl-zaslavsky, each characteristic polynomial of Chapter 12 becomes a count of regions. We start with general position, where Whitney's sum is short.

::: corollary cor:zsl-general-position (General position) {lean="none: Mathlib has `Nat.choose` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement of $m$ hyperplanes in general position in $\mathbb{R}^n$ (@def:har-general-position). Then
$$ R(\mathcal{A}) = \sum_{i=0}^{n} \binom{m}{i} , $$
and $B(\mathcal{A}) = \binom{m-1}{n}$ if $m \ge 1$. The empty arrangement has $B(\emptyset) = 1$.
:::

::: proof
Let $k = \min(m, n)$. By @def:har-general-position, a set $\mathcal{B} \subseteq \mathcal{A}$ is central exactly when $\lvert \mathcal{B} \rvert \le n$, and then $\dim \bigcap \mathcal{B} = n - \lvert \mathcal{B} \rvert$. So @eq:har-whitney gives
$$ \chi(\mathcal{A}, t) = \sum_{i=0}^{k} (-1)^i \binom{m}{i} t^{n-i} . $$
The normal vectors of $k$ hyperplanes of $\mathcal{A}$ are independent, and $k$ is the largest such number, so $\operatorname{rank} \mathcal{A} = k$. By @eq:zsl-zaslavsky, $R(\mathcal{A}) = \sum_{i \le k} \binom{m}{i}$. For $i > m$ the binomial coefficient is $0$, so the sum may run up to $n$.

For $B$, let $m \ge 1$. Pascal's rule $\binom{m}{i} = \binom{m-1}{i} + \binom{m-1}{i-1}$ makes the sum telescope:
$$ \sum_{i=0}^{k} (-1)^i \binom{m}{i} = \sum_{i=0}^{k} (-1)^i \binom{m-1}{i} - \sum_{i=1}^{k} (-1)^{i-1} \binom{m-1}{i-1} = (-1)^k \binom{m-1}{k} . $$
So $B(\mathcal{A}) = (-1)^k \chi(\mathcal{A}, 1) = \binom{m-1}{k}$. If $m > n$, then $k = n$. If $m \le n$, then $k = m$, and both $\binom{m-1}{m}$ and $\binom{m-1}{n}$ are $0$.
:::

For $1 \le m \le n$ hyperplanes, all $2^m$ sign vectors occur and no region is relatively bounded. For lines in the plane the corollary gives $1 + m + \binom{m}{2}$ regions and $\binom{m-1}{2}$ bounded ones, so $7$ and $1$ for $m = 3$, as in @fig:zsl-seven.

::: example ex:zsl-five-planes (Five planes)
Let $\mathcal{A}$ be five planes in general position in $\mathbb{R}^3$, for example the planes $k^2 x + k y + z = k^3$ for $k = 1, \dots, 5$. Three of these normal vectors $(k^2, k, 1)$ form a Vandermonde matrix with a nonzero determinant. A point on four of the planes would make the cubic $s^3 - x s^2 - y s - z$ vanish at four values of $s$, which is impossible. So the planes are in general position, and
$$ R(\mathcal{A}) = 1 + 5 + 10 + 10 = 26 , \qquad B(\mathcal{A}) = \binom{4}{3} = 4 . $$
The program `examples/D13/regions` finds the same $26$ regions and $4$ bounded ones.
:::

The arrangements of @sec:har-graphs and @sec:har-deformations give more examples. The braid arrangement $\mathcal{B}_n$ has $\chi = t(t - 1) \cdots (t - n + 1)$ and the rank $n - 1$ by @prop:har-graphical, so $R(\mathcal{B}_n) = n!$, and $B(\mathcal{B}_n) = 0$ for $n \ge 2$. The Shi arrangement has $\chi = t (t - n)^{n-1}$ by @thm:har-shi and the rank $n - 1$, so
$$ R(\mathcal{S}_n) = (n + 1)^{n-1} . $$ {#eq:zsl-shi-regions}
The *Linial arrangement* has the hyperplanes $x_i - x_j = 1$, and the *semiorder arrangement* has the hyperplanes $x_i - x_j = \pm 1$, for $1 \le i < j \le n$.

In the next table, each entry for $n = 3$ and $n = 4$ gives $R(\mathcal{A})$ and then $B(\mathcal{A})$. The program `examples/D13/regions` checks each entry by a list of the regions.

| Arrangement | $\chi(\mathcal{A}, t)$ | $n = 3$ | $n = 4$ |
| --- | --- | --- | --- |
| coordinate | $(t - 1)^n$ | $8$, $0$ | $16$, $0$ |
| braid $\mathcal{B}_n$ | $t (t - 1) \cdots (t - n + 1)$ | $6$, $0$ | $24$, $0$ |
| Shi $\mathcal{S}_n$ | $t (t - n)^{n-1}$ | $16$, $4$ | $125$, $27$ |
| Catalan $\mathcal{C}_n$ | $t (t - n - 1) \cdots (t - 2n + 1)$ | $30$, $12$ | $336$, $120$ |
| Linial | see @exr:har-linial | $7$, $1$ | $36$, $4$ |
| semiorder | see @exr:har-semiorder | $19$, $7$ | $183$, $61$ |

The entries for the Linial and semiorder arrangements come from the program, and @eq:zsl-zaslavsky then gives the values of $\chi$ at $\pm 1$. A count of regions that tests each of the $2^{\lvert \mathcal{A} \rvert}$ sign vectors is slow for large arrangements. @thm:zsl-zaslavsky replaces it by the poset $L(\mathcal{A})$, and often by a formula.

::: check chk:zsl-counting

1. How many regions do $m$ points in general position on the line $\mathbb{R}$ make, by @cor:zsl-general-position? Compare with @ex:zsl-line.
2. Use the table to find $\chi(\mathcal{S}_3, -1)$ and $\chi(\mathcal{S}_3, 1)$, and check them with @eq:har-shi.
:::
