---
title: Mahler's criterion
---

In the last two sections the group was given and we studied the quotient. Now we turn to the points of the quotient: they are lattices in $\mathbb{R}^n$, and we ask when a set of lattices is bounded.

::: definition def:mahl-space-of-lattices (Space of lattices)
The [[space-of-lattices|**space of unimodular lattices**]] is $X_n = SL(n, \mathbb{R})/SL(n, \mathbb{Z})$. The point $g\,SL(n, \mathbb{Z})$ is the lattice $g\mathbb{Z}^n$. For $\Lambda \in X_n$ let $\ell(\Lambda)$ be the length of a shortest nonzero vector of $\Lambda$.
:::

::: lean def:mahl-space-of-lattices
:::

The word *unimodular* means here that the covolume is $1$. The topology is that of the quotient: $\Lambda_k \to \Lambda$ if and only if there are bases of $\Lambda_k$ that converge to a basis of $\Lambda$. This follows from the local sections of @thm:gsub-quotient. By @thm:mahl-finite-volume the space $X_n$ has one $SL(n, \mathbb{R})$-invariant probability measure. We write $\lambda_1$ for it. A *random lattice* is a random point of $X_n$ with this law.

The function $\ell$ is continuous. In fact, for $h \in SL(n, \mathbb{R})$ each vector $v$ satisfies $|v|/\lVert h^{-1} \rVert \le |hv| \le \lVert h \rVert |v|$. Therefore
$$ \lVert h^{-1} \rVert^{-1}\ell(\Lambda) \le \ell(h\Lambda) \le \lVert h \rVert \, \ell(\Lambda) , $$ {#eq:mahl-ell}
and both factors tend to $1$ for $h \to I$.

::: theorem thm:mahl-mahler (Mahler's criterion) {lean="none: not in Mathlib"}
A subset $M$ of $X_n$ has a compact closure if and only if there is a number $r > 0$ with $\ell(\Lambda) \ge r$ for all $\Lambda \in M$.
:::

::: proof
If the closure of $M$ is compact, then the continuous positive function $\ell$ has a minimum $r > 0$ on it.

Conversely, let $\ell \ge r$ on $M$. By @thm:mahl-siegel each $\Lambda \in M$ is $g\mathbb{Z}^n$ with $g = kan \in \mathfrak{S}$. The first column $a_1k_1$ of $g$ is in $\Lambda$, so $a_1 \ge r$. By the Siegel conditions
$$ a_i \ge \Big( \frac{\sqrt3}{2} \Big)^{i - 1}a_1 \ge \Big( \frac{\sqrt3}{2} \Big)^{n}r = s \qquad (1 \le i \le n) . $$ {#eq:mahl-lower}
Since $\prod a_i = 1$, also $a_i \le s^{-(n - 1)}$. So $(k, a, n)$ is in a compact subset of $K \times A \times N$, which does not depend on $\Lambda$. Its image in $X_n$ is compact and contains $M$.
:::

This theorem is [[mahler-criterion|**Mahler's compactness criterion**]] [@mahler1946]. In words, the lattices of a sequence in $X_n$ can leave every compact set in only one way: they contain shorter and shorter vectors. So $X_n$ is a union of the compact sets $\{ \Lambda : \ell(\Lambda) \ge r \}$, and the rest $\{ \ell < r \}$ is called the *cusp*. For $n = 2$ the reduced basis has $|v_1| = y^{-1/2}$, so
$$ \ell(\Lambda) = y^{-1/2} \quad \text{for the shape } x + iy \in \mathcal{F} , $$ {#eq:mahl-ell-y}
and the cusp is the upper end of $\mathcal{F}$.

::: example ex:mahl-cusp (A path into the cusp)
Let $\Lambda_t = \operatorname{diag}(1/t, t)\mathbb{Z}^2$ for $t \ge 1$. The points $(m/t, 0)$ come closer and closer to each other, and the rows move apart, at distance $t$ (@fig:mahl-cusp). We have $\ell(\Lambda_t) = 1/t$, and the shape is $\tau = it^2$. The sequence $\Lambda_1, \Lambda_2, \dots$ has no limit point in $X_2$. If a large disk is fixed, the points of $\Lambda_t$ in it finally fill a segment. So the limit of the sets $\Lambda_t$ is a line, which is not a lattice.
:::

::: figure fig:mahl-cusp {fig=g12-mahl-cusp width=1.0}
The lattices $\operatorname{diag}(1/t, t)\mathbb{Z}^2$ for $t = 1$, $1.5$ and $2.5$. The cell has always the area $1$. The shortest vector has length $1/t$, and the shape goes up in $\mathcal{F}$.
:::

::: pitfall pit:mahl-covolume
The criterion is about lattices with a fixed covolume. The lattices $t\mathbb{Z}^n$ for $t \ge 1$ have no short vectors, but no compact set of matrices gives them all. For lattices with any covolume one needs two bounds: $\ell(\Lambda) \ge r$ and an upper bound for the covolume.
:::

::: corollary cor:mahl-systole (The best lattices exist) {lean="none: the statement uses the length of a shortest nonzero vector of a lattice, which this library has not defined yet"}
The function $\ell$ has a maximum on $X_n$, and $1 \le \max\ell \le (4/3)^{(n - 1)/4}$. For $n = 2$ the maximum is $(4/3)^{1/4} \approx 1.0746$, and only the rotated copies of the hexagonal lattice have it.
:::

::: proof
The set $\{ \ell \ge 1 \}$ is closed, and it contains $\mathbb{Z}^n$. By @thm:mahl-mahler it is compact, so $\ell$ has a maximum. The upper bound is @cor:mahl-hermite. For $n = 2$ use @eq:mahl-ell-y. The smallest $y$ on $\mathcal{F}$ is $\frac{\sqrt3}{2}$, and it occurs only at the two corners.
:::

The balls of radius $\frac12\ell(\Lambda)$ around the points of $\Lambda$ do not overlap. So the corollary says that among all lattices one gives the densest packing of equal balls in $\mathbb{R}^n$ with the centers in a lattice. Compactness proves that this lattice exists, but it does not find it. @fig:mahl-shortest shows $\ell$ on $\mathcal{F}$.

::: figure fig:mahl-shortest {fig=g12-mahl-shortest width=0.72}
Level lines of the length $\ell$ of a shortest vector on $\mathcal{F}$. The maximum $1.0746$ is at the corners. The part above each line is a neighborhood of the cusp, and the number at the right is its share of all lattices.
:::

::: check chk:mahl-criterion
1. For which $c$ is the set $\{ \Lambda \in X_2 : \ell(\Lambda) \ge c \}$ empty?
2. Let $C \subset SL(n, \mathbb{R})$ be compact and $\Lambda \in X_n$. Show that $\ell \ge r > 0$ on $\{ h\Lambda : h \in C \}$, first with @eq:mahl-ell and then with the criterion.
3. Give a path in $X_3$ into the cusp for which the second successive distance $a_2$ also tends to $0$.
:::
