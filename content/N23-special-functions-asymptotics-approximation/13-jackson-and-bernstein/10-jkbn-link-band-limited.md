---
title: "Link: functions with a bounded spectrum"
---

## The derivative as a sum of values {#sec:jkbn-link-line link=N13}

This section needs N13. A trigonometric polynomial of degree $n$ is a sum of waves $e^{ikt}$ with $|k| \le n$. On $\mathbb{R}$ the waves $e^{2\pi i x \xi}$ with all real $\xi$ in $[-R, R]$ take their place. The degree has the meaning of a largest frequency, and $n$ corresponds to $2\pi R$. N13 proves a [[bernstein-inequality-band|Bernstein inequality]] for such functions with some constant (@prop:hlp-bernstein). The formula of M. Riesz also has a form on the line, and it gives the best constant for the maximum norm.

::: proposition prop:jkbn-line (Bernstein's inequality on the line) {lean="none: Mathlib has no such inequality; the proof comes with the Lean file of the volume"}
Let $R > 0$ and $\sigma = 2\pi R$, let $g \in L^1([-R, R])$, and let $f(x) = \int_{-R}^R g(\xi) \, e^{2\pi i x \xi} \, d\xi$. Then for all real $x$
$$ f'(x) = \frac{4\sigma}{\pi^2} \sum_{k \in \mathbb{Z}} \frac{(-1)^k}{(2k+1)^2} \, f \Big( x + \frac{(2k+1)\pi}{2\sigma} \Big) , $$ {#eq:jkbn-line}
and $\lVert f' \rVert_\infty \le 2\pi R \, \lVert f \rVert_\infty$.
:::

::: proof
The triangle wave of period $4\sigma$ that is equal to $u$ for $|u| \le \sigma$ has the Fourier series
$$ u = \frac{8\sigma}{\pi^2} \sum_{k=0}^\infty \frac{(-1)^k}{(2k+1)^2} \sin \frac{(2k+1) \pi u}{2\sigma} \qquad (|u| \le \sigma) . $$
We write the sine with two exponentials and join the terms with $k$ and $-k-1$:
$$ iu = \frac{4\sigma}{\pi^2} \sum_{k \in \mathbb{Z}} \frac{(-1)^k}{(2k+1)^2} \, e^{iu (2k+1) \pi / (2\sigma)} \qquad (|u| \le \sigma) . $$
We put $u = 2\pi\xi$, multiply by $g(\xi) e^{2\pi i x \xi}$ and integrate over $[-R, R]$. The series converges uniformly in $\xi$, so we may integrate each term. The left side is $f'(x)$. The absolute values of the factors have the sum $\frac{4\sigma}{\pi^2} \cdot 2 \cdot \frac{\pi^2}{8} = \sigma$, and this gives the bound.
:::

The same proof works if $f$ is a finite sum of waves $c_\xi e^{2\pi i x \xi}$ with $|\xi| \le R$. For $f(x) = \sin 2\pi R x$ there is equality. For a trigonometric polynomial of degree $n$ we have $R = \frac{n}{2\pi}$, and the bound is $n \lVert T \rVert$ as in @thm:jkbn-bernstein. Then the points $\frac{(2k+1)\pi}{2n}$ in @eq:jkbn-line are the points $t_k$ of @eq:jkbn-riesz, repeated with the period $2\pi$.

::: example ex:jkbn-sound (A sound signal)
Suppose that a signal has no frequency above $R = 4000$ Hz and that its values stay in $[-1, 1]$. Then it changes by at most $2\pi R = 25133$ per second. In $\frac{1}{100000}$ of a second it changes by at most $0.252$.
:::

Approximation theory has a version on the line too. There the functions with a spectrum in $[-R, R]$ replace $\mathcal{T}_n$, and the blocks of @lem:jkbn-blocks become the pieces of Littlewood and Paley in N13. Nothing later depends on this section.

::: check chk:jkbn-link
1. In @eq:jkbn-line, which two values of $f$ have the largest factors, and how large are these?
2. What replaces the sum $\sum w_k = n$ of @thm:jkbn-riesz?
:::
