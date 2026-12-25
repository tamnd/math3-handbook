---
title: Karamata and Weyl
---

The heat trace is the Laplace transform of $dN$. A Tauberian theorem goes back from the transform to $N$, using $dN \ge 0$.

::: theorem thm:trid-karamata (Karamata's Tauberian theorem)
Let $N : [0, \infty) \to [0, \infty)$ be nondecreasing with $N(0) = 0$, let $\alpha > 0$ and $C \ge 0$, and assume that $Z(t) = \int_0^\infty e^{-t\lambda} \, dN(\lambda)$ is finite for $t > 0$ with $t^\alpha Z(t) \to C$ as $t \to 0$. Then $N(\lambda) / \lambda^\alpha \to C / \Gamma(\alpha + 1)$ as $\lambda \to \infty$.
:::

::: proof
For $t > 0$ let $\nu_t$ be the positive measure on $[0, \infty)$ with $\int \varphi \, d\nu_t = t^\alpha \int \varphi(t\lambda) \, dN(\lambda)$, and let $d\nu = \frac{C}{\Gamma(\alpha)} x^{\alpha - 1} dx$. For $s > 0$, $\int e^{-sx} \, d\nu_t = s^{-\alpha} (st)^\alpha Z(st) \to C s^{-\alpha} = \int e^{-sx} \, d\nu$. By linearity, $\int P(e^{-x}) e^{-x} \, d\nu_t \to \int P(e^{-x}) e^{-x} \, d\nu$ for every polynomial $P$. Let $g(y) = 1/y$ for $e^{-1} \le y \le 1$ and $g(y) = 0$ for $0 \le y < e^{-1}$, so that $g(e^{-x}) e^{-x} = \mathbf{1}_{[0, 1]}(x)$ and $t^\alpha N(1/t)$ is $\nu_t([0, 1])$ up to the jump of $N$ at $1/t$; the proof works for $[0, 1)$ in the same way.

Let $\varepsilon > 0$. There are continuous $h_1 \le g \le h_2$ on $[0, 1]$ that differ from $g$ only near $e^{-1}$, with values in $[0, e]$, such that $\int (h_2 - h_1)(e^{-x}) e^{-x} \, d\nu = \frac{C}{\Gamma(\alpha)} \int_0^1 (h_2 - h_1)(y) (\log \tfrac1y)^{\alpha - 1} \, dy < \varepsilon$. By @thm:sw-weierstrass there are polynomials $P_1, P_2$ with $h_1 - 2\varepsilon \le P_1 \le h_1$ and $h_2 \le P_2 \le h_2 + 2\varepsilon$ on $[0, 1]$. Since $\nu_t \ge 0$, $\nu_t([0, 1])$ lies between $\int P_1(e^{-x}) e^{-x} \, d\nu_t$ and $\int P_2(e^{-x}) e^{-x} \, d\nu_t$. Let $t \to 0$. With $c = \int e^{-x} \, d\nu = C$, the limits of the two sides are within $\varepsilon + 2c\varepsilon$ of $\nu([0, 1]) = \frac{C}{\alpha \Gamma(\alpha)} = \frac{C}{\Gamma(\alpha + 1)}$. As $\varepsilon$ is arbitrary, $t^\alpha N(1/t) \to C / \Gamma(\alpha + 1)$.
:::

This is **Karamata's Tauberian theorem**, with the short proof that Karamata found in 1931 [@karamata1931]. It gives no rate, and it needs $N$ to be nondecreasing (@exr:trid-karamata-monotone).

::: theorem thm:trid-weyl-law (Weyl's law)
For every open $U \subset \mathbb{R}^n$ with $|U| < \infty$,
$$ N(\lambda, -\Delta_U) \sim \frac{\omega_n |U|}{(2\pi)^n} \, \lambda^{n/2} \qquad (\lambda \to \infty) . $$ {#eq:trid-weyl}
:::

::: proof
Let $Z_U(t) = \operatorname{tr} e^{t\Delta_U}$. By @prop:trid-heat-upper, $(4\pi t)^{n/2} Z_U(t) \le |U|$. Let $\varepsilon > 0$. $U$ is a countable union of closed grid cubes with disjoint interiors, and the interiors of finitely many of them form an open $W \subset U$ with $|W| > |U| - \varepsilon$. By part 2 of @cor:mmax-monotone, $\lambda_k(-\Delta_U) \le \lambda_k(-\Delta_W)$ for every $k$, so $Z_U(t) \ge Z_W(t)$. A cube of side $s$ has $|\{d < \rho\}| = s^n - (s - 2\rho)^n \le 2n s^{n - 1} \rho$, so $W$ satisfies the hypothesis of @thm:trid-heat-trace, and $\liminf_{t \to 0} (4\pi t)^{n/2} Z_U(t) \ge |W| > |U| - \varepsilon$. Hence $t^{n/2} Z_U(t) \to (4\pi)^{-n/2} |U|$. @thm:trid-karamata with $\alpha = n/2$ gives $N(\lambda) \sim |U| \lambda^{n/2} / ((4\pi)^{n/2} \Gamma(n/2 + 1))$, and $\omega_n = \pi^{n/2} / \Gamma(n/2 + 1)$ turns this into @eq:trid-weyl.
:::

For the unit disk, @eq:trid-weyl reads $N(\lambda) \sim \lambda/4$ (@fig:trid-karamata).

::: figure fig:trid-karamata {fig=n12-trid-karamata width=0.95}
The unit disk. (a) $N(\lambda)$ with $\lambda/4$ (dashed) and $\lambda/4 - \sqrt\lambda/2$ (dotted). (b) $4\pi t \operatorname{tr} e^{t\Delta_U}$ against $t$, with the limit $\pi$ (dotted) and the boundary correction $\pi - \pi\sqrt{\pi t}$ (dashed).
:::

::: example ex:trid-disks (Infinitely many disks)
Let $U$ be the union of the disjoint disks $D_k$ of radius $1/k$ with centres $(2k, 0)$, $k \ge 1$. It is unbounded, its boundary has infinite length, and $|U| = \sum_k \pi / k^2 = \pi^3/6$. So @eq:trid-weyl gives $N(\lambda) \sim \pi^2 \lambda / 24$. To check this directly, note that $D_k$ has the eigenvalues of $D_1$ times $k^2$, so $N_U(\lambda) = \sum_k N_{D_1}(\lambda / k^2)$. By @prop:trid-heat-upper with $t = 1/\mu$, $N_{D_1}(\mu) \le e^{t\mu} Z_{D_1}(t) \le e\mu/4$, so the terms of $\sum_k N_{D_1}(\lambda/k^2)/\lambda$ are at most $e/(4k^2)$. Since $N_{D_1}(\mu)/\mu \to 1/4$, dominated convergence gives $N_U(\lambda)/\lambda \to \sum_k 1/(4k^2) = \pi^2/24$.
:::

For a bounded domain with a smooth boundary in which the periodic billiard paths form a set of measure zero,
$$ N(\lambda) = \frac{\omega_n |U|}{(2\pi)^n} \lambda^{n/2} - \frac{\omega_{n-1} |\partial U|}{4 (2\pi)^{n-1}} \lambda^{(n-1)/2} + o(\lambda^{(n-1)/2}) , $$
a theorem of Ivrii [@ivrii1980]. For the disk the second term is $-\sqrt\lambda/2$, as in @fig:trid-karamata.

::: check chk:trid-weyl
1. What does @eq:trid-weyl say about $\lambda_k$ as $k \to \infty$?
2. In the proof of @thm:trid-karamata, where is $\nu_t \ge 0$ used?
:::
