---
title: Exercises
---

::: exercise exr:hmx-two-blocks {level=1}
Let $f$ be the indicator function of $[0, 1] \cup [2, 3]$ on the line. Show that $Mf(\frac74) = \frac35$ and $\widetilde{M}f(\frac74) = \frac45$.
:::

::: exercise exr:hmx-root {level=1}
Let $f(x) = |x|^{-1/2}$ on $\mathbb{R}$. Find $d_f$ and $\lVert f \rVert_{2,\infty}$. For which $p$ is $f \in L^p(\mathbb{R})$?
:::

::: exercise exr:hmx-dyadic-block {level=1}
Let $f = 1_{[0, 1/8)}$ on the line. Find $M_d f$, the set $\{M_d f > \frac14\}$ and the stopping cubes at the height $\frac14$. Compare the length of the set with the weak bound.
:::

::: exercise exr:hmx-half-line {level=1}
Let $f \in L^1(\mathbb{R})$ be $0$ on $(-\infty, 0)$. Show that $M_d f = 0$ on $(-\infty, 0)$. Which dyadic cubes of $\mathbb{R}^n$ hold a given point $x$ and meet the set where all coordinates are $\ge 0$?
:::

::: exercise exr:hmx-holder {level=2}
Let $0 < \gamma \le 1$, and let $f$ be a bounded function on $\mathbb{R}^n$ with $|f(x) - f(y)| \le L |x - y|^\gamma$ for all $x, y$. Show that $Mf$ satisfies the same inequality with the same $L$.
:::

::: exercise exr:hmx-kolmogorov {level=2}
Prove Kolmogorov's inequality, @prop:hmx-kolmogorov.
:::

::: exercise exr:hmx-weak-complete {level=2}
Let $1 < p < \infty$ and let $\mu$ be σ-finite. For $f \in L^{p,\infty}(\mu)$ let $N(f)$ be the supremum of $\mu(E)^{-1/p'} \int_E |f| \, d\mu$ over all measurable $E$ with $0 < \mu(E) < \infty$. Show that $\lVert f \rVert_{p,\infty} \le N(f) \le p' \lVert f \rVert_{p,\infty}$, that $N$ is a norm, and that $L^{p,\infty}(\mu)$ is complete under $N$.
:::

::: exercise exr:hmx-log {level=2}
Let $f(x) = \log |x|$ on $\mathbb{R}$, and let $g = f \, 1_{[-1, 1]}$. Show that $Mf(x) = \infty$ for each $x$. Show that $Mg(x) < \infty$ for each $x \ne 0$, and $Mg(0) = \infty$.
:::

::: exercise exr:hmx-two-shifts {level=2}
Let $n = 1$, and let $\mathcal{D}^{1/3}$ be the shifted grid of Section 1.4, with the maximal function $M^{1/3}$.

1. Show that $\widetilde{M}f \le 6 \max(M_d f, M^{1/3} f)$ at each point, for $f \in L^1_{\mathrm{loc}}(\mathbb{R})$.
2. Show that one grid is not enough: for $\mathcal{D}$, and also for $\mathcal{D}^{1/3}$, there is no constant $C$ such that each bounded interval $I$ lies in an interval of the grid of length at most $C|I|$.
:::

::: exercise exr:hmx-dyadic-constant {level=3}
Let $f = 1_{[0, 1)}$ on the line and $1 < p \le 2$. Compute $\lVert M_d f \rVert_p^p$. Deduce that the best constant $C$ in $\lVert M_d f \rVert_p \le C \lVert f \rVert_p$ satisfies $C \ge \frac{1}{3(p - 1)}$.
:::

::: exercise exr:hmx-rising-sun {level=3}
Prove the rising sun lemma, @lem:hmx-rising-sun.
:::

::: hint exr:hmx-rising-sun
Let $(a, b)$ be a component of $E$. Show first that $F(x) \le F(b)$ for $a < x < b$: look at the last point of $[x, b]$ at which $F$ is largest on $[x, b]$.
:::

::: exercise exr:hmx-line-constant {level=3}
1. Let $I_1, \dots, I_m$ be bounded open intervals. Show that some of them have the same union, and no point lies in three of these.
2. Deduce that $\mu\{\widetilde{M}_\mu f > \alpha\} \le \frac2\alpha \lVert f \rVert_{L^1(\mu)}$ for each Radon measure $\mu$ on the line, where $\widetilde{M}_\mu f(x)$ is the supremum of the means of $|f|$ for $\mu$ over the bounded open intervals $I \ni x$ with $\mu(I) > 0$.
:::

::: exercise exr:hmx-plane-measure {level=3}
Find a finite measure $\mu$ on the plane for which the uncentred maximal function on discs has no weak bound: there is no constant $C$ with $\mu\{\widetilde{M}_\mu f > \alpha\} \le \frac{C}{\alpha} \lVert f \rVert_{L^1(\mu)}$ for all $f$ and $\alpha$. Then find one function $f \in L^1(\mu)$ with $\sup_\alpha \alpha \, \mu\{\widetilde{M}_\mu f > \alpha\} = \infty$.
:::

::: exercise exr:hmx-llogl-converse {level=3}
1. Prove the reverse inequality @eq:hmx-reverse with the stopping cubes of $f$ at the height $\alpha$.
2. Let $Q$ be a dyadic cube with $|Q| = 1$, and let $f$ be $0$ outside $Q$ with $\lVert f \rVert_1 \le 1$. Show that $\int_Q |f| \log^+ |f| \, dx \le 2^n \int_Q M_d f \, dx$.
:::

::: exercise exr:hmx-melas {level=4 source=melas2003}
Let $C$ be the best constant in $|\{Mf > \alpha\}| \le \frac{C}{\alpha} \lVert f \rVert_1$ for the centred maximal function on the line. Show that $\frac32 \le C \le 2$. Melas proved that $C = \frac{11 + \sqrt{61}}{12} = 1.5675$ to four decimals.
:::

::: hint exr:hmx-melas
Put narrow blocks of equal mass at the integers $0, 1, \dots, N - 1$, and look at a height slightly below $\frac32$.
:::

::: exercise exr:hmx-dimension {level=4 source=stein1982}
Let $1 < p \le \infty$. Show that there is a constant $C$ that depends on $p$ and not on $n$, with $\lVert Mf \rVert_p \le C \lVert f \rVert_p$ for each $n$ and each $f \in L^p(\mathbb{R}^n)$. Use Stein's theorem on the spherical maximal function without proof: for $m \ge 3$ and $p > \frac{m}{m-1}$ the supremum over $s > 0$ of the means of $|f|$ over the spheres $\{y : |y - x| = s\}$ defines a bounded operator on $L^p(\mathbb{R}^m)$.
:::

::: hint exr:hmx-dimension
Write the mean over a ball in $\mathbb{R}^n$ as a mean over all rotated copies of a subspace of dimension $m \le n$.
:::

::: exercise exr:hmx-compute {level=2 compute=true}
For a step function $f$ on the line let $c(f) = \sup_\alpha \alpha \, |\{Mf > \alpha\}| / \lVert f \rVert_1$, and let $\tilde{c}(f)$ be the same number for $\widetilde{M}f$. Show that $c(f) \ge 1$ and $\tilde{c}(f) = 2$ for each $f \ne 0$ with bounded support. Compute $c(f)$ for random tables, and for the tables with the value $1$ in $m$ cells at the distance $100$ from each other, $m = 2, 5, 10, 20, 40$. How close do you get to the constant of @exr:hmx-melas?
:::

::: exercise exr:hmx-lean {level=2 lean=true}
State and prove in Lean that two dyadic intervals $[k 2^{-i}, (k+1) 2^{-i})$ and $[l 2^{-j}, (l+1) 2^{-j})$ with integers $i, j, k, l$ are nested or disjoint.
:::

## Talk about it

- Explain to a friend why the largest mean of a block falls only like $\frac1x$, and why this makes the integral of $Mf$ infinite.
- Discuss in a group: which of the proofs of this chapter use that a cube has $2^n$ children of equal measure, and which work for every measure?
- Teach the rising sun lemma with a drawing. Let the others find the shadows, and then measure them.
- Project: write a program for the strong maximal function of a table with $64$ times $64$ cells, by @eq:hmx-iterate and by the definition. How large is the quotient of the two results?
