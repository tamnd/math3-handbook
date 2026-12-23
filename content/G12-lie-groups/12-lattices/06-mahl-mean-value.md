---
title: Siegel's mean value theorem
---

We return to the question of the opening. The law $\lambda_1$ on $X_n$ exists by @thm:mahl-finite-volume, and we can compute with it by unfolding.

::: theorem thm:mahl-siegel-formula (Siegel's mean value theorem) {lean="none: not in Mathlib"}
Let $n \ge 2$ and let $f \ge 0$ be a Borel function on $\mathbb{R}^n$. Then
$$ \int_{X_n} \sum_{v \in \Lambda, \, v \ne 0} f(v) \, d\lambda_1(\Lambda) = \int_{\mathbb{R}^n} f(x) \, dx . $$ {#eq:mahl-siegel-formula}
If the sum is only over the primitive vectors of $\Lambda$, the right side is $\frac{1}{\zeta(n)}\int f(x) \, dx$, where $\zeta(n) = \sum_{m \ge 1} m^{-n}$.
:::

::: proof
We prove the theorem for $n = 2$. Siegel's proof for all $n$ is in [@siegel1945b]; see also [@macbeathrogers1958].

Let $G = SL(2, \mathbb{R})$, let $\Gamma = SL(2, \mathbb{Z})$, and let $U \subset \Gamma$ be the group of the matrices $u_m = \begin{pmatrix} 1 & m \\ 0 & 1 \end{pmatrix}$ with $m \in \mathbb{Z}$. Each primitive vector of $\mathbb{Z}^2$ is the first column $\gamma e_1$ of some $\gamma \in \Gamma$, and $\gamma e_1 = \gamma'e_1$ if and only if $\gamma' \in \gamma U$.

In the coordinates $g = kan$ with $x = n_{12}$ let $\varphi(g) = f(ge_1)$ if $0 \le x < 1$, and $\varphi(g) = 0$ otherwise. The matrix $gu_m$ has the same $k$ and $a$ as $g$, and $x + m$ in place of $x$. So for each $g$ exactly one of the $gu_m$ has $0 \le x + m < 1$. We put the elements of $\Gamma$ in classes $\gamma U$ and get
$$ \sum_{\gamma \in \Gamma} \varphi(g\gamma) = \sum_{\gamma U \in \Gamma/U} \sum_{m \in \mathbb{Z}} \varphi(g\gamma u_m) = \sum_{\gamma U \in \Gamma/U} f(g\gamma e_1) = \sum_{v \in g\mathbb{Z}^2 \text{ primitive}} f(v) . $$ {#eq:mahl-primitive-sum}
Now apply @eq:mahl-unfold to $\varphi$ with the measure @eq:mahl-hyperbolic. We have $ge_1 = a_1k_1$ with $a_1 = r$, $y = r^{-2}$ and $dy/y^2 = 2r \, dr$ up to the orientation. Hence
$$ \int_{G/\Gamma} \sum_{v \text{ primitive}} f(v) \, d\lambda = \int_K \int_0^\infty \int_0^1 f(rk_1) \, dx \, 2r \, dr \, dk = \frac1\pi \int_{\mathbb{R}^2} f(x) \, dx . $$ {#eq:mahl-polar}
The last step is integration in polar coordinates, where $dk = d\theta/2\pi$. The total mass of $\lambda$ is $\frac\pi6$ by @thm:mahl-modular. We divide by it and get the factor $6/\pi^2$, which is $1/\zeta(2)$ by @prop:hilb-basel.

Each nonzero $v \in \Lambda$ is $mw$ with exactly one $m \ge 1$ and one primitive $w$. We apply the result to $x \mapsto f(mx)$, whose integral is $m^{-2}\int f$. The sum over $m$ gives $\frac{1}{\zeta(2)}\sum_m m^{-2}\int f = \int f$. All terms are $\ge 0$, so by @thm:fub-tonelli the order of sums and integrals does not matter.
:::

With $f = \mathbf{1}_B$ the theorem says what the opening promised. The mean number of nonzero lattice points in a Borel set $B$ is its volume, for each shape of $B$.

::: example ex:mahl-count-five (Area five)
Let $B$ have area $5$. The mean number of nonzero points in $B$ is $5$, and the mean number of primitive points is $30/\pi^2 \approx 3.0396$. A program with the method of Section 12.9 draws $20000$ random lattices and counts in three regions of area $5$ (@fig:mahl-count). The means agree. The three histograms are different, so the law of the number depends on the shape of $B$. For a region with $B = -B$ the numbers are even.
:::

::: figure fig:mahl-count {fig=g12-mahl-count width=1.0}
The number of primitive points of a random lattice in three regions of area $5$, from $20000$ lattices each. The laws are different, but the mean is $30/\pi^2 \approx 3.04$ for all three (dashed line).
:::

The theorem also gives the measure of the cusp, and here the law is exact.

::: example ex:mahl-short-probability (How often is there a short vector?)
Let $n = 2$ and $0 < r \le 1$, and let $B$ be the open disk of radius $r$. Two linearly independent vectors $v, w$ of a lattice of covolume $1$ satisfy $|v||w| \ge |\det(v, w)| \ge 1$. So the primitive vectors of $\Lambda$ in $B$ are one pair $\pm v$ or none. Their mean number is $2\lambda_1(\ell < r)$, and
$$ \lambda_1(\ell < r) = \frac12 \cdot \frac{6}{\pi^2} \cdot \pi r^2 = \frac{3r^2}{\pi} \qquad (0 < r \le 1) . $$ {#eq:mahl-short}
For $r = \frac12$ this is $0.2387$, and for $r = 1$ it is $0.9549$. So only $4.5\%$ of all plane lattices have $\ell \ge 1$. For $r > 1$ the formula fails, because a lattice can have several pairs in $B$.
:::

::: pitfall pit:mahl-variance
A finite mean does not give a finite variance. A lattice in the plane with $\ell(\Lambda) = s$ has for small $s$ about $2/s$ nonzero points in the unit disk, all of them multiples of one vector. By @eq:mahl-short the density of $s$ is $6s/\pi$, and $\int_0 s^{-2} \cdot s \, ds$ diverges. So for $n = 2$ the mean over a sample converges slowly for the number of all nonzero points. The number of the primitive points in a disk does not have this problem.
:::

The theorem is a source of existence proofs. If $B$ has volume less than $1$, then the mean number of nonzero points in $B$ is less than $1$, so some lattice has no nonzero point in $B$. @exr:mahl-density turns this into a lower bound for the density of the best lattice packing in $\mathbb{R}^n$.

::: check chk:mahl-mean-value
1. Why does @eq:mahl-siegel-formula exclude $v = 0$?
2. Show that the theorem is false for $n = 1$. Which step of the proof has no analogue?
3. A region has area $1$ and $B = -B$. Show that some lattice of covolume $1$ has no nonzero point in $B$.
:::
