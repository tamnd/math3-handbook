---
title: Exercises
---

::: exercise exr:bop-mult-square {level=1}
Let $g(x) = x^2$. Find $\lVert M_g \rVert$ on $L^2[0, 1]$, and show that no $f \ne 0$ attains it. Find $\lVert M_g f \rVert / \lVert f \rVert$ for $f = 1$ and for $f = \sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$.
:::

::: exercise exr:bop-volterra-small {level=1}
Compute $V^2 1$, $V^3 1$ and $V^2 x$. Find $\lVert V^3 1 \rVert$ in $L^2[0, 1]$, and compare it with the bound $\lVert V^3 \rVert \le 1/3!$ of @prop:bop-volterra-powers.
:::

::: exercise exr:bop-functional-norm {level=1}
Find the measure and the norm of the functional $u \mapsto u(0) + u(1) - 2 \int_0^1 u(x) \, dx$ on $C[0, 1]$. Is the norm attained? Find a $u$ with $\lVert u \rVert_\infty = 1$ that gives a value above $3.9$.
:::

::: exercise exr:bop-matrix-norm {level=1}
Let $A$ have the rows $(1, 2)$ and $(0, 1)$. Find $\lVert A \rVert$ on $\mathbb{R}^2$ with the Euclidean norm. Then find the norm of $A$ with the max norm and with the norm $\lVert \cdot \rVert_1$ on $\mathbb{R}^2$, by the row sums and the column sums.
:::

::: exercise exr:bop-dual-c {level=2}
Let $c$ be the space of convergent sequences with the sup norm, and let $\lim x$ be the limit of $x \in c$.

1. For $a = (a_0, a_1, a_2, \ldots) \in \ell^1$ let $f_a(x) = a_0 \lim x + \sum_{k \ge 1} a_k x_k$. Show that $\lVert f_a \rVert = \sum_{k \ge 0} |a_k|$.
2. Show that each $f \in c^*$ is $f_a$ for exactly one $a$. Write $x = (\lim x) \mathbf{1} + y$ with $y \in c_0$, where $\mathbf{1} = (1, 1, \ldots)$.
3. So $c^* \cong \ell^1 \cong c_0^*$, while $c$ and $c_0$ are not isometric (@prop:bsp-c-c0). What does this say about recovering a space from its dual?
:::

::: exercise exr:bop-resolvent-lambda {level=2}
Show by induction that $\sum_{n = 1}^N \lambda^n V^n$ has the kernel $\sum_{n = 1}^N \lambda^n (x - y)^{n-1}/(n - 1)!$ on $y < x$. Then solve $f - 2 V f = x$ with @thm:bop-volterra-inverse, and check the answer by the differential equation for $F = V f$.
:::

::: exercise exr:bop-schur-hilbert-kernel {level=2}
On $L^2(0, \infty)$ let $(T f)(x) = \int_0^\infty f(y)/(x + y) \, dy$. Use the Schur test with $p(x) = q(x) = x^{-1/2}$ to show that $\lVert T \rVert \le \pi$. Use the integral $\int_0^\infty y^{-1/2}/(y + c) \, dy = \pi/\sqrt{c}$ from the proof of @thm:bop-hilbert-inequality.
:::

::: exercise exr:bop-mult-range {level=2}
Let $g \in L^\infty[0, 1]$.

1. Show that $M_g$ is invertible exactly when there is a $c > 0$ with $|g| \ge c$ almost everywhere, and that then $M_g^{-1} = M_{1/g}$.
2. Show that $M_g$ is one to one exactly when $g \ne 0$ almost everywhere, and that its range is then dense.
3. For $g(x) = x - \frac12$, describe the range of $M_g$, and show that it is not closed.
:::

::: exercise exr:bop-weighted-shift {level=2}
Let $w = (w_1, w_2, \ldots)$ be a bounded sequence, and let $T x = (0, w_1 x_1, w_2 x_2, \ldots)$ on $\ell^2$.

1. Show that $\lVert T \rVert = \sup_k |w_k|$, and that $\lVert T^n \rVert = \sup_k |w_k w_{k+1} \cdots w_{k+n-1}|$.
2. For $w_k = 1/k$, show that $\lVert T^n \rVert = 1/n!$, and that $I - \lambda T$ is invertible for every real $\lambda$.
3. Find $(I - \lambda T)^{-1} e_1$ for $w_k = 1/k$.
:::

::: exercise exr:bop-unbounded-functional {level=2}
Let $X$ be a normed space of infinite dimension.

1. Choose linearly independent vectors $x_1, x_2, \ldots$ with $\lVert x_n \rVert = 1$. Extend them to a Hamel basis of $X$ (@thm:fld-basis-exists). Define a linear functional $f$ with $f(x_n) = n$ and $f = 0$ on the other vectors of the basis. Show that $f$ is not bounded.
2. Show that the kernel of $f$ is not closed. Show that it is dense in $X$.
:::

::: exercise exr:bop-k-norm {level=2}
Show that $K \sin(\pi x) = \sin(\pi x)/\pi^2$. Use the Schur test with $p = q = \sin(\pi x)$ to show that $\lVert K \rVert = 1/\pi^2$. Compare with the bound $1/\sqrt{90}$ of @prop:bop-kernel-bound.
:::

::: exercise exr:bop-hardy {level=3}
On $L^2(0, \infty)$ let $(P f)(x) = \frac1x \int_0^x f(y) \, dy$, the mean of $f$ over $[0, x]$.

1. Use the Schur test with $p(x) = q(x) = x^{-1/2}$ to show that $\lVert P \rVert \le 2$.
2. For $0 < \varepsilon < \frac12$ let $f_\varepsilon(x) = x^{-1/2 - \varepsilon}$ for $x \ge 1$ and $f_\varepsilon(x) = 0$ for $x < 1$. Find $\lVert f_\varepsilon \rVert$ and a lower bound for $\lVert P f_\varepsilon \rVert$, and show that $\lVert P \rVert = 2$.
:::

::: exercise exr:bop-bounded-below-open {level=3}
Let $X$ and $Y$ be Banach spaces.

1. Let $T \in B(X, Y)$ satisfy $\lVert T x \rVert \ge c \lVert x \rVert$, and let $\lVert A - T \rVert < c$. Show that $A$ is bounded below. So the operators that are bounded below form an open set in $B(X, Y)$.
2. On $\ell^2$, let $|\lambda| < 1$. Show that $S - \lambda I$ is bounded below, and that its range is orthogonal to $v = (1, \overline{\lambda}, \overline{\lambda}^2, \ldots)$. So $S - \lambda I$ has a closed range and is not onto.
3. Show that $S - \lambda I$ is invertible for $|\lambda| > 1$.
:::

::: exercise exr:bop-dual-c0-attain {level=3}
1. For $a \in \ell^1$, show that $\varphi_a$ attains its norm on the unit ball of $c_0$ exactly when only finitely many $a_k$ are not $0$.
2. For $b \in \ell^\infty$, show that $\varphi_b$ attains its norm on the unit ball of $\ell^1$ exactly when $|b_k| = \lVert b \rVert_\infty$ for some $k$.
3. Show that each $\varphi_b$ with $b \in \ell^q$ attains its norm on the unit ball of $\ell^p$ for $1 < p < \infty$.
:::

::: exercise exr:bop-riesz-1909 {level=4 source=riesz1909}
Riesz's note of 1909 [@riesz1909] wrote each bounded linear functional on $C[a, b]$ as a Stieltjes integral $\int_a^b u \, d\alpha$ with $\alpha$ of bounded variation. This exercise studies how far $\alpha$ is determined.

1. Let $\alpha(\frac12) = 1$ and $\alpha(x) = 0$ for $x \ne \frac12$ on $[0, 1]$. Show that $\int_0^1 u \, d\alpha = 0$ for each $u \in C[0, 1]$, but $V_0^1(\alpha) = 2$.
2. Let $w$ be continuous on $[0, 1]$, and let $\alpha(x) = \int_0^x w$. Show that $\int_0^1 u \, d\alpha = \int_0^1 u w$, and that the norm of this functional is $V_0^1(\alpha) = \int_0^1 |w|$.
3. Show that a bounded functional $\Lambda$ on $C[0, 1]$ is determined by its moments $\Lambda(x^k)$, $k \ge 0$. Find the moments of the functional of @ex:bop-variation.
:::

::: exercise exr:bop-schur-1911 {level=4 source=schur1911}
Schur showed in 1911 that the constant $\pi$ in Hilbert's inequality is the best one [@schur1911]. Let $\frac12 < s < 1$, let $\varepsilon = 2s - 1$, and let $a_k = k^{-s}$.

1. Show that $\lVert a \rVert_2^2 \le 1 + 1/\varepsilon$.
2. Show that $\langle H a, a \rangle \ge \int_1^\infty \! \int_1^\infty x^{-s} y^{-s} (x + y)^{-1} \, dy \, dx$. Compare each term with an integral over a unit square.
3. Put $y = x t$, and show that the double integral is at least $I(s)/\varepsilon - 1/(s (1 - s))$, with $I(s) = \int_0^\infty t^{-s}/(1 + t) \, dt$.
4. Use $I(\frac12) = \pi$ and the continuity of $I$ to show that $\lVert H \rVert = \pi$.
:::

::: exercise exr:bop-compute {level=2 compute=true}
With the package of @alg:bop-power, compute the norm of the $n$ by $n$ section $H_n$ of the Hilbert matrix for $n = 10, 100, 1000$ and $2000$. Compare with $\pi$, and estimate how fast the gap $\pi - \lVert H_n \rVert$ falls. Then compute the norms of the matrices of $V$ and of $K$ from @alg:bop-discretize for $n = 10, 100, 1000$, and compare them with $2/\pi$ and $1/\pi^2$.
:::

::: exercise exr:bop-lean {level=2 lean=true}
In Lean with Mathlib, let `E` and `F` be real normed spaces and `T : E →L[ℝ] F`. Prove `‖T x‖ ≤ ‖T‖ * ‖x‖`, the defining bound of the operator norm. Then prove the same bound `‖f x‖ ≤ ‖f‖ * ‖x‖` for a functional `f : StrongDual ℝ E` of @def:bop-dual.
:::

::: lean exr:bop-lean
:::
