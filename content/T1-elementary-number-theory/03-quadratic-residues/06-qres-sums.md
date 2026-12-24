---
title: Sums of Legendre symbols and the least nonresidue
---

Half of the units modulo $p$ are residues, but which half? @fig:qres-runs shows the residues modulo 101 as a bar code. They look random, and much of number theory tries to make this precise. This section proves two exact counts and one bound with elementary tools.

::: figure fig:qres-runs {fig=t1-qres-runs width=0.95}
The residues modulo 101: a bar stands at each $a$ from 1 to 100 that is a quadratic residue. The pattern is symmetric, since $-1$ is a residue modulo 101. The longest run of residues is $19, \dots, 25$.
:::

## A sum over a parabola

::: proposition prop:qres-quadratic-sum (Sum over a parabola)
Let $p$ be an odd prime and $p \nmid a$. Then
$$
\sum_{x=0}^{p-1} \left(\frac{x^2 + a}{p}\right) = -1.
$$
:::

::: proof
For each $x$, the number of $y$ modulo $p$ with $y^2 \equiv x^2 + a$ is $1 + \left(\frac{x^2 + a}{p}\right)$. So the number $N$ of pairs $(x, y)$ with $y^2 - x^2 \equiv a$ is $p + S$, where $S$ is the sum. Count the pairs in another way. Put $u = y - x$ and $v = y + x$. Since 2 is a unit, the pairs $(x, y)$ and $(u, v)$ correspond one to one, and the condition becomes $uv \equiv a$. Each of the $p - 1$ units $u$ gives one $v$, and $u = 0$ gives none. So $N = p - 1$ and $S = -1$.
:::

The sum of $p$ terms $\pm 1$ (with at most two zeros) is as small as it can be. So the values of $x^2 + a$ are almost exactly half residues and half nonresidues. @exr:qres-consecutive uses the sum to count the pairs $a, a + 1$ of consecutive residues. There are $(p - 4 - \left(\frac{-1}{p}\right))/4$ of them, which gives 24 for $p = 101$, as in @fig:qres-runs.

## Points on a circle

::: proposition prop:qres-circle-count (Points on a circle)
Let $p$ be an odd prime and $p \nmid a$. The congruence $x^2 + y^2 \equiv a \pmod p$ has exactly $p - \left(\frac{-1}{p}\right)$ solutions $(x, y)$.
:::

::: proof
For each $x$ there are $1 + \left(\frac{a - x^2}{p}\right)$ values of $y$. By @prop:qres-multiplicative, $\left(\frac{a - x^2}{p}\right) = \left(\frac{-1}{p}\right) \left(\frac{x^2 - a}{p}\right)$. So the number of solutions is
$$
p + \left(\frac{-1}{p}\right) \sum_{x=0}^{p-1} \left(\frac{x^2 - a}{p}\right) = p - \left(\frac{-1}{p}\right),
$$
by @prop:qres-quadratic-sum with $-a$ in place of $a$.
:::

For $p = 13$ and $a = 1$ there are $13 - 1 = 12$ points, shown in @fig:qres-circle-points. For $p = 7$ there are $7 + 1 = 8$. The real circle $x^2 + y^2 = 1$ has infinitely many points, but its count modulo $p$ is close to $p$, the number of points of a line.

::: figure fig:qres-circle-points {fig=t1-qres-circle-points width=0.6}
The twelve solutions of $x^2 + y^2 \equiv 1 \pmod{13}$ among the 169 pairs $(x, y)$. The pattern is symmetric under $x \mapsto -x$, $y \mapsto -y$ and the exchange of $x$ and $y$.
:::

Every residue class $a$ is a sum of two squares modulo $p$, since $p - \left(\frac{-1}{p}\right) > 0$. Chapter 6 asks the harder question for integers: which $n$ are sums of two squares $x^2 + y^2$ with $x, y \in \mathbb{Z}$?

## The least nonresidue

Let $n_p$ be the least quadratic nonresidue modulo the odd prime $p$. @sec:qres-roots needs one nonresidue to start the Tonelli-Shanks algorithm, and the search $2, 3, 4, \dots$ stops at $n_p$. How large can $n_p$ be?

::: proposition prop:qres-least-nonresidue (The least nonresidue is small)
Let $p$ be an odd prime. The least nonresidue $n_p$ is a prime, and $n_p < \sqrt{p} + 1$.
:::

::: proof
Write $n = n_p$. Then $n > 1$. If $n = bc$ with $1 < b, c < n$, then $b$ and $c$ are residues, and so is $n$ by @prop:qres-multiplicative. So $n$ is a prime.

Let $m$ be the least integer with $mn > p$. Then $(m - 1) n < p < mn$, so $0 < mn - p < n$. All positive numbers below $n$ are residues, so $mn - p$ is a residue, and so is $mn \equiv mn - p$. Since $n$ is a nonresidue, $m$ is a nonresidue, and $m \geq n$. Hence $p > (m - 1) n \geq (n - 1) n > (n - 1)^2$, and $n - 1 < \sqrt{p}$.
:::

The bound is weak. For $p < 200$ the largest least nonresidue is 7, first at $p = 71$, and below 1000 the largest is 13, at $p = 479$. @exr:qres-least-nonresidue-compute goes to $10^6$. Vinogradov showed in 1919 that $n_p$ is less than $p^{c}$ for each $c > 1/(2\sqrt{e}) \approx 0.303$ and all large $p$. Burgess improved the exponent to $1/(4\sqrt{e}) \approx 0.152$ in 1957 [@burgess1957], and no better exponent has a refereed proof as of December 2026. Under the generalized Riemann hypothesis, Bach proved $n_p < 2 (\ln p)^2$ [@bach1990].

In the other direction, $n_p$ is not bounded. Let $q_1, \dots, q_r$ be the first $r$ primes. Chapter 4 shows that each $q_i$ is a residue modulo every prime $p \equiv 1 \pmod{8 q_1 \cdots q_r}$, and Chapter 10 shows that such primes exist. For them, $n_p > q_r$.

::: check chk:qres-sums
1. Compute $\sum_{x=0}^{6} \left(\frac{x^2 + 1}{7}\right)$ term by term and compare with @prop:qres-quadratic-sum.
2. How many solutions has $x^2 + y^2 \equiv 3 \pmod{11}$?
3. Find $n_{23}$ and $n_{41}$, and check the bound of @prop:qres-least-nonresidue.
:::
