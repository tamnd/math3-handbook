---
title: Hurwitz's theorem
---

By @thm:cif-weierstrass, a locally uniform limit of holomorphic functions is holomorphic. Hurwitz's theorem adds that the zeros of the limit are the limits of the zeros. A limit of functions without zeros has no zeros, unless it is $0$, and a limit of injective functions is injective, unless it is constant.

## The theorem

::: theorem thm:argp-hurwitz (Hurwitz's theorem) {lean="none: this library has only the case without zeros, not the count of the zeros"}
Let $U$ be a region, and let $f_n$ be holomorphic on $U$ with $f_n \to f$ locally uniformly on $U$ (@def:cif-locally-uniform). Suppose that $f$ is not identically $0$.

1. If $\bar D(a, r) \subseteq U$ and $f$ has no zero on $C(a, r)$, then there is $N$ such that for $n \ge N$ the functions $f_n$ and $f$ have the same number of zeros in $D(a, r)$, counted with their orders.
2. If no $f_n$ has a zero in $U$, then $f$ has no zero in $U$.
:::

::: proof
Part 1. The limit $f$ is holomorphic by @thm:cif-weierstrass. The circle is compact and $|f|$ is continuous and positive on it, so $\delta = \min_{C(a, r)} |f| > 0$. The convergence is uniform on the circle, so there is $N$ with $|f_n(z) - f(z)| < \delta \le |f(z)|$ for $z \in C(a, r)$ and $n \ge N$. By @thm:argp-rouche, $f_n$ and $f$ have the same number of zeros in $D(a, r)$.

Part 2. Suppose that $f(a) = 0$. Since $f$ is not identically $0$ on the region $U$, its zeros are isolated (@prop:cif-zeros-isolated), so there is $r > 0$ with $\bar D(a, r) \subseteq U$ and no zero of $f$ on $\bar D(a, r)$ except $a$. By part 1, $f_n$ has a zero in $D(a, r)$ for large $n$, a contradiction.
:::

We call @thm:argp-hurwitz **Hurwitz's theorem**. Part 1 with small $r$ says that the zeros of $f_n$ converge to the zeros of $f$, and that each zero of $f$ attracts as many zeros of $f_n$ as its order.

::: example ex:argp-hurwitz-examples (The hypotheses are needed)
The functions $f_n(z) = z^2 + 1/n$ have the two simple zeros $\pm i/\sqrt n$, and they converge to $z^2$, which has a zero of order $2$ at $0$. Both zeros of $f_n$ tend to $0$, as part 1 says. The functions $f_n(z) = e^{z}/n$ have no zeros and converge to $0$, so the exception $f = 0$ in part 2 is needed. On the real line the theorem fails: $x^2 + 1/n$ has no real zeros, and its limit $x^2$ has one.
:::

## Limits of univalent functions

::: corollary cor:argp-univalent-limits (Limits of univalent functions) {lean="none: needs the theorem of Hurwitz on a region without one point and the connectedness of that region, which Mathlib does not have"}
Let $U$ be a region, and let $f_n$ be univalent on $U$ with $f_n \to f$ locally uniformly on $U$. Then $f$ is univalent or constant.
:::

::: proof
Suppose that $f$ is not constant and that $f(z_1) = f(z_2)$ with $z_1 \ne z_2$. The functions $g_n = f_n - f_n(z_1)$ converge locally uniformly to $g = f - f(z_1)$, which is not identically $0$ and vanishes at $z_2$. Choose $r < |z_2 - z_1|$ with $\bar D(z_2, r) \subseteq U$ and no zero of $g$ on $C(z_2, r)$. By @thm:argp-hurwitz, $g_n$ has a zero $w_n$ in $D(z_2, r)$ for large $n$. Then $f_n(w_n) = f_n(z_1)$ and $w_n \ne z_1$, which contradicts the injectivity of $f_n$.
:::

The constant case occurs: $f_n(z) = z/n$ is univalent on $\mathbb{C}$ and converges to $0$. Chapter 10 uses @cor:argp-univalent-limits to show that a limit of univalent maps of a region into the unit disc is again univalent, the step that makes the Riemann mapping theorem work.

## The partial sums of the exponential series

Let $s_n(z) = \sum_{k = 0}^{n} z^k/k!$. By the fundamental theorem of algebra, $s_n$ has $n$ zeros. The partial sums converge to $e^{z}$ uniformly on each disc, and $e^{z}$ has no zero. Fix $R > 0$ and apply part 1 of @thm:argp-hurwitz to $D(0, R)$: for $n$ large, $s_n$ has no zero in $D(0, R)$. So the zeros of $s_n$ go to infinity.

They go to infinity at the rate $n$. Write the zeros of $s_n$ as $n z$. In 1924 Szegő proved that the points $z$ gather on the curve
$$ |z e^{1 - z}| = 1 , \qquad |z| \le 1 , $$ {#eq:argp-szego}
and that each point of this curve is such a limit. @fig:argp-szego shows the scaled zeros for three values of $n$.

::: figure fig:argp-szego {fig=n5-argp-szego width=0.55}
The zeros of $s_n(nz)$ for $n = 10$, $20$ and $40$, and the curve $|z e^{1 - z}| = 1$, $|z| \le 1$. The scaled zeros lie outside the curve and come closer to it as $n$ grows: within $0.18$ for $n = 10$ and within $0.1$ for $n = 40$.
:::

A heuristic explains the curve. For $|z| < 1$, $s_n(nz)$ is $e^{nz}$ minus a tail of the size of the term $(nz)^n/n!$. By Stirling's formula the ratio of the tail to $|e^{nz}|$ is about $|z e^{1 - z}|^n$, so the two can cancel only where $|z e^{1 - z}|$ is close to $1$. @exr:argp-szego makes this precise.

::: check chk:argp-hurwitz
1. Show that $f_n(z) = \cos(z/n)$ has no zero in $D(0, R)$ for $n > 2R/\pi$, and explain this with @thm:argp-hurwitz.
2. Let $f_n(z) = z^3 - 3z/n$ on $\mathbb{D}$. Find the zeros of $f_n$ and of the limit, and check part 1 of @thm:argp-hurwitz on $D(0, 1/2)$.
3. Is the limit of the univalent functions $f_n(z) = z + z^2/n$, $n \ge 2$, on $\mathbb{D}$ univalent?
:::
