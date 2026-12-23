---
title: The point at infinity
---

Chapter 1 added the point $\infty$ to the plane and made the [[riemann-sphere]] (@def:hol-riemann-sphere). A neighbourhood of $\infty$ is the outside of a large disc. The map $w = 1/z$ sends it to a small punctured disc about $0$, as @fig:laur-infinity shows, and this lets us classify the behaviour of a function at $\infty$.

::: figure fig:laur-infinity {fig=n5-laur-infinity width=0.9}
(a) The outside $|z| > 2$ of the disc of radius $2$, with the points $2.5$, $3i$ and $-4 - 2i$. (b) Its image $0 < |w| < 0.5$ under $w = 1/z$, with the images $0.4$, $-i/3$ and $-0.2 + 0.1i$. Points far from $0$ go to points near $0$, and the circle $|z| = 2$ goes to the circle $|w| = 0.5$.
:::

## Singularities at infinity

::: definition def:laur-infinity (Singularity at infinity)
Let $f$ be holomorphic on $\{ |z| > R \}$ for some $R \ge 0$. Then $f$ has an isolated singularity at $\infty$. Put $g(w) = f(1/w)$ for $0 < |w| < 1/R$. The singularity of $f$ at $\infty$ is removable, a pole of order $m$ or essential when the singularity of $g$ at $0$ is.
:::

::: lean def:laur-infinity
:::

If $f(z) = \sum_{n \in \mathbb{Z}} c_n z^n$ is the Laurent series on $|z| > R$, then $g(w) = \sum_n c_n w^{-n}$, and the principal part of $g$ at $0$ comes from the terms with $n \ge 1$. So the roles of the two parts change. The principal part of $f$ at $\infty$ is $\sum_{n \ge 1} c_n z^n$, the part with positive powers. The point $\infty$ is removable when $c_n = 0$ for all $n \ge 1$, which by @thm:laur-riemann-removable happens exactly when $f$ is bounded for large $|z|$. Then $f(z) \to c_0$ as $z \to \infty$, and we put $f(\infty) = c_0$.

::: example ex:laur-at-infinity (Three functions at $\infty$)
1. The function $\frac{z}{z - 1} = \frac{1}{1 - 1/z} = 1 + z^{-1} + z^{-2} + \cdots$ on $|z| > 1$ has a removable singularity at $\infty$, with the value $1$.
2. A polynomial of degree $m \ge 1$ has a pole of order $m$ at $\infty$.
3. The function $e^z = \sum_n z^n/n!$ has an essential singularity at $\infty$, since its principal part there has infinitely many terms.
:::

## Entire functions

The Taylor series $f(z) = \sum_{n \ge 0} a_n z^n$ of an entire function converges on the whole plane (@thm:cif-analytic). It is also the Laurent series on $|z| > 0$. So the principal part of $f$ at $\infty$ is $\sum_{n \ge 1} a_n z^n$, and the three types give the following theorem at once.

::: theorem thm:laur-entire-polynomial (Entire functions at infinity) {lean="none: needs the growth of an entire function at infinity from its order at the inverse point; the proof is long"}
Let $f$ be entire.

1. The point $\infty$ is a removable singularity of $f$ exactly when $f$ is constant.
2. The point $\infty$ is a pole of order $m$ of $f$ exactly when $f$ is a polynomial of degree $m$.
3. In all other cases $\infty$ is an essential singularity of $f$.
:::

Part 1 together with @thm:laur-riemann-removable is [[liouville-theorem]] again. By @thm:laur-casorati-weierstrass, a nonconstant entire function that is not a polynomial comes near each complex number on each set $\{ |z| > R \}$. For example, $e^z$ takes the value $w \neq 0$ at the points $\operatorname{Log} w + 2\pi i k$ for all integers $k$, which tend to $\infty$.

## Meromorphic functions on the sphere

A function $f$ is meromorphic on $\hat{\mathbb{C}}$ when it is meromorphic on $\mathbb{C}$, holomorphic on some set $\{ |z| > R \}$, and has a removable singularity or a pole at $\infty$. A rational function $P/Q$ is of this kind. Its poles in $\mathbb{C}$ are among the zeros of $Q$, and at $\infty$ it has a pole of order $\deg P - \deg Q$ if this number is positive and a removable singularity otherwise. The converse is the main result of the section.

::: theorem thm:laur-rational (Meromorphic functions on the sphere are rational) {lean="none: rests on thm:laur-entire-polynomial"}
Let $f$ be meromorphic on $\hat{\mathbb{C}}$. Then $f$ is a rational function. More precisely, let $a_1, \dots, a_k$ be the poles of $f$ in $\mathbb{C}$, let $P_j$ be the principal part of $f$ at $a_j$, and let $P_\infty$ be the principal part of $f$ at $\infty$. Then there is a constant $c$ with
$$ f(z) = c + P_\infty(z) + \sum_{j = 1}^{k} P_j(z) . $$ {#eq:laur-rational}
:::

::: proof
Choose $R$ with $f$ holomorphic on $\{ |z| > R \}$. The poles of $f$ lie in the compact disc $\bar D(0, R)$ and have no limit point in $\mathbb{C}$. So there are only finitely many, by the theorem of Bolzano and Weierstrass. Each $P_j$ is a polynomial in $1/(z - a_j)$ and $P_\infty$ is a polynomial in $z$, since the singularities are poles or removable.

Let $h = f - P_\infty - \sum_j P_j$. Near $a_j$, the function $f - P_j$ has a removable singularity, and the other terms are holomorphic. So $h$ extends to an entire function. For large $|z|$, each $P_j(z)$ tends to $0$, and $f - P_\infty$ has a removable singularity at $\infty$, so it is bounded there. So $h$ is bounded on $\{ |z| > R' \}$ for some $R'$, and on the compact disc $\bar D(0, R')$ by continuity. By @thm:cif-liouville, $h$ is a constant $c$.
:::

In the language of Chapter 1, a function meromorphic on $\hat{\mathbb{C}}$ is a continuous map from the Riemann sphere to itself, with the value $\infty$ at its poles. The theorem says that rational functions are the only such maps that are holomorphic near each point, in the sense of the charts $z$ and $1/z$.

::: check chk:laur-infinity
1. Classify the singularity at $\infty$ of $\frac{z^3 + 1}{z - 2}$, of $\sin z$ and of $e^{1/z}$.
2. Let $f$ be entire with $|f(z)| \le 5 |z|^3$ for $|z| \ge 1$. Use @thm:laur-entire-polynomial to show that $f$ is a polynomial of degree at most $3$.
3. Find the principal part at $\infty$ of $\frac{z^3}{z^2 - 1}$.
:::
