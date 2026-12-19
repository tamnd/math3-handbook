---
title: Unique ergodicity
---

The averages of the golden rotation in @fig:erg-opening tend to $\int_0^1 \cos 2\pi x \, dx$ from every start, and @eq:erg-rotation-sum bounds the error by $1.0729/n$ at every start at once. The doubling map has a fixed point and a $2$-cycle, so it has two invariant integrals that differ at $\cos 2\pi x$, and its averages depend on the start. The difference is the number of invariant integrals.

::: definition def:erg-uniquely-ergodic (Uniquely ergodic map)
A continuous map $f$ of a compact metric space is **uniquely ergodic** when it has exactly one invariant integral.
:::

By @thm:erg-krylov-bogolyubov it always has at least one. A map with two periodic orbits is never uniquely ergodic, by @prop:erg-periodic-integral. So the doubling map, $L$ and $S$ are not.

::: theorem thm:erg-unique-uniform (Uniform convergence of averages)
Let $f$ be uniquely ergodic with the invariant integral $J$. Then for every $\varphi \in C(X)$
$$ \max_{x \in X} \bigl| A_n \varphi(x) - J(\varphi) \bigr| \to 0 \qquad (n \to \infty) . $$
Conversely, if for every $\varphi \in C(X)$ the averages $A_n \varphi$ converge uniformly to a constant, then $f$ is uniquely ergodic.
:::

::: proof
Suppose the convergence fails for some $\varphi$. Then there are $\varepsilon > 0$, points $x_i$ and $n_i \to \infty$ with $|A_{n_i} \varphi(x_i) - J(\varphi)| \ge \varepsilon$ for all $i$. By @thm:erg-krylov-bogolyubov a subsequence of the functionals $\psi \mapsto A_{n_i} \psi(x_i)$ converges to an invariant integral $J'$, and $|J'(\varphi) - J(\varphi)| \ge \varepsilon$. So $J' \ne J$, against the hypothesis.

For the converse, let $A_n \varphi$ tend uniformly to the constant $c(\varphi)$, and let $J$ be any invariant integral. By linearity and invariance $J(A_n \varphi) = \frac1n \sum_{k<n} J(\varphi \circ f^k) = J(\varphi)$. Also $|J(A_n \varphi) - c(\varphi)| \le \|A_n \varphi - c(\varphi)\| \to 0$. So $J(\varphi) = c(\varphi)$ for every $\varphi$, and $J$ is determined.
:::

Uniform convergence is the strong part. The averages converge at every point, with no exceptional starts, and the rate does not depend on the start.

::: theorem thm:erg-rotation (Irrational rotations are uniquely ergodic)
Let $\alpha$ be irrational. The rotation $R_\alpha$ of $\mathbb{S}$ is uniquely ergodic, with the invariant integral $\varphi \mapsto \int_0^1 \varphi(x) \, dx$. So $A_n \varphi \to \int_0^1 \varphi \, dx$ uniformly, for every $\varphi \in C(\mathbb{S})$.
:::

::: proof
The integral is invariant, as noted after @def:erg-invariant-integral. Let $J$ be any invariant integral, extended to complex functions by $J(u + iv) = J(u) + i J(v)$. For $k \ne 0$, $e_k \circ R_\alpha = e^{2\pi i k \alpha} e_k$, so invariance gives $J(e_k) = e^{2\pi i k \alpha} J(e_k)$. Since $k\alpha$ is not an integer, $e^{2\pi i k \alpha} \ne 1$ and $J(e_k) = 0$. Also $J(e_0) = J(1) = 1$. So $J(P) = \int_0^1 P \, dx$ for every trigonometric polynomial $P = \sum_{|k| \le m} c_k e_k$.

A real $\varphi \in C(\mathbb{S})$ is a continuous function of period $1$. By @cor:sw-trigonometric, applied to $\varphi(t/2\pi)$, there is for each $\varepsilon > 0$ a real trigonometric polynomial $P$ with $\|\varphi - P\| < \varepsilon$. Then
$$ \Bigl| J(\varphi) - \int_0^1 \varphi \, dx \Bigr| \le \bigl| J(\varphi - P) \bigr| + \Bigl| \int_0^1 (P - \varphi) \, dx \Bigr| \le 2\varepsilon . $$
So $J$ is the integral. The rest is @thm:erg-unique-uniform.
:::

For a trigonometric polynomial the error has the explicit bound $\sum_{k \ne 0} |c_k| / (n |\sin \pi k \alpha|)$ from @eq:erg-rotation-sum. It is small when $k\alpha$ stays away from the integers for the $k$ that occur. For a general $\varphi$ the theorem gives no rate.

When $\alpha = p/q$ every point is periodic with period $q$, and each orbit gives its own invariant integral. The rotation $R_{1/4}$ of @chk:erg-averages has the limit $0$ from $x = 0$, but $\varphi(x) = \cos 8\pi x$ has the limit $1$ there and the integral $0$.

::: pitfall pit:erg-continuous
@thm:erg-rotation is about continuous functions. Let $\varphi$ be $1$ on the countable set $\{k\alpha \bmod 1 : k \ge 0\}$ and $0$ elsewhere. Along the orbit of $0$ every average is $1$, while the Riemann integral of $\varphi$, if it existed, would be $0$. This $\varphi$ is not Riemann integrable, and no invariant integral sees it. The indicators of intervals are better behaved, and @sec:erg-weyl treats them.
:::

Unique ergodicity does not need dense orbits. The map $x \mapsto x/2$ of $[0, 1]$ has every orbit tending to $0$, and its only invariant integral is $\varphi \mapsto \varphi(0)$ (@exr:erg-unique-not-minimal).

::: check chk:erg-unique
1. Is the identity map of a one-point space uniquely ergodic? Of a two-point space?
2. For which $\alpha$ is $\varphi \mapsto \varphi(0)$ an invariant integral of $R_\alpha$?
3. Let $f$ be uniquely ergodic with integral $J$, and let $\varphi \ge 0$ with $J(\varphi) = 0$. Show that $A_n \varphi \to 0$ uniformly.
:::
