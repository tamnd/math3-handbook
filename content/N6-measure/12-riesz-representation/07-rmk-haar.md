---
title: Haar measure
---

Lebesgue measure is the translation invariant measure on $\mathbb{R}^n$ (@thm:omeas-translation-unique). Many groups carry such a measure. A [[topological-group|topological group]] is a group $G$ with a topology in which the maps $(x, y) \mapsto xy$ and $x \mapsto x^{-1}$ are continuous. For $g \in G$ and $E \subseteq G$ let $gE = \{gx : x \in E\}$. The map $x \mapsto gx$ is a homeomorphism with inverse $x \mapsto g^{-1} x$, so $gE$ is a Borel set when $E$ is.

::: definition def:rmk-haar (Haar measure)
Let $G$ be a topological group that is a locally compact Hausdorff space. A left **Haar measure** on $G$ is a Radon measure $\mu \ne 0$ on $G$ with $\mu(gE) = \mu(E)$ for every $g \in G$ and every Borel set $E$. A right Haar measure has $\mu(Eg) = \mu(E)$ instead.
:::

::: theorem thm:rmk-haar (Existence and uniqueness of Haar measure)
Every topological group that is a locally compact Hausdorff space has a left Haar measure. Two left Haar measures differ by a constant factor $c > 0$.
:::

We do not prove this theorem. Alfred Haar built the measure in 1933 for groups with a countable base [@haar1933], and André Weil proved the theorem for all such groups [@weil1940]. The idea is to count. For a compact $K$ and an open $V \ne \varnothing$, let $(K : V)$ be the least number of sets $gV$ that cover $K$. Fix a compact $K_0$ with nonempty interior. As $V$ shrinks, along a suitable choice of the sets $V$, the ratios $(K : V)/(K_0 : V)$ tend to a left invariant content. This is a function of the compact sets $K$, additive on disjoint sets, with value $1$ at $K_0$. The Haar measure is built from this content, and @exr:rmk-haar1933 computes it on $\mathbb{R}$.

::: proposition prop:rmk-haar-examples (Haar measures)
1. Lebesgue measure $m_n$ is a Haar measure on the group $\mathbb{R}^n$ under addition.
2. On the circle group $\mathbb{T} = \{z \in \mathbb{C} : |z| = 1\}$ under multiplication, arc length $\mu(E) = m(\{t \in [0, 2\pi) : e^{it} \in E\})$ is a Haar measure.
3. On the group $(0, \infty)$ under multiplication, $\mu(E) = \int_E dx/x$ is a Haar measure.
4. On the group $\mathrm{GL}_n(\mathbb{R})$ of the invertible real $n \times n$ matrices, $\mu(E) = \int_E |\det X|^{-n} \, dX$ is a left and a right Haar measure. Here $dX$ is Lebesgue measure on the space $\mathbb{R}^{n^2}$ of all $n \times n$ matrices.
:::

::: proof
In each case the group is an open or a closed subset of some $\mathbb{R}^k$, and the measure is finite on compact sets. So it is a Radon measure by @thm:rmk-regular and the remark after it. We check the invariance.

1. This is the translation invariance of $m_n$, proved in Chapter 3.
2. Multiplication by $g = e^{is}$ moves the set of the angles $t$ by $s$, modulo $2 \pi$. Cut $[0, 2\pi)$ at $2\pi - s$ into two intervals, and translate each piece. Lebesgue measure does not change. @fig:rmk-haar-circle shows an arc $A$ and its image $gA$.
3. For $c > 0$, the measures $E \mapsto \mu(cE)$ and $\mu$ agree on the intervals $[a, b)$ with $0 < a < b$, since $\int_{ca}^{cb} dx/x = \log(b/a) = \int_a^b dx/x$. These intervals, together with the empty set, form a $\pi$-system that generates the Borel sets of $(0, \infty)$, and $(0, \infty)$ is the union of the intervals $[1/k, k)$ of finite measure. By @prop:salg-sigma-finite-uniqueness the two measures agree. @fig:rmk-haar-multiplicative shows equal areas.
4. Matrix multiplication and the inverse given by Cramer's rule are continuous, and $\mathrm{GL}_n(\mathbb{R})$ is the open set $\{\det X \ne 0\}$. Let $A \in \mathrm{GL}_n(\mathbb{R})$. The linear map $T(X) = AX$ of $\mathbb{R}^{n^2}$ sends each column $x_j$ of $X$ to $A x_j$. With the entries of $X$ ordered column by column, its matrix has $n$ blocks $A$ on the diagonal, so $\det T = (\det A)^n$. Chapter 11 proves $m(T(E)) = |\det T| \, m(E)$ for linear maps $T$. With simple functions and monotone convergence this gives $\int_{T(E)} h(X) \, dX = |\det T| \int_E h(AY) \, dY$ for Borel $h \ge 0$. With $h(X) = |\det X|^{-n}$,
$$ \mu(AE) = |\det A|^n \int_E |\det A|^{-n} |\det Y|^{-n} \, dY = \mu(E) . $$
The map $X \mapsto XA$ sends each row $r$ of $X$ to $rA$, which is the action of the matrix $A^{\mathsf T}$ on $r$ as a column. Its determinant is $(\det A^{\mathsf T})^n = (\det A)^n$, and the same computation gives $\mu(EA) = \mu(E)$.
:::

::: figure fig:rmk-haar-circle {fig=n6-rmk-haar-circle width=0.45}
The circle group $\mathbb{T}$ with the arc $A$ from angle $20^\circ$ to $70^\circ$ and its image $gA$ under $g = e^{i \cdot 110^\circ}$. Both arcs have length $5\pi/18 \approx 0.873$.
:::

::: figure fig:rmk-haar-multiplicative {fig=n6-rmk-haar-multiplicative width=0.95}
The graph of $1/x$ and the regions under it over $[a, 2a]$ for $a = \frac14, \frac12, 1, 2$. Each region has area $\int_a^{2a} dx/x = \log 2 \approx 0.693$, so the intervals $[a, 2a]$ have the same Haar measure.
:::

Left and right Haar measures need not agree. On the group of the maps $x \mapsto ax + b$ with $a > 0$, the same Jacobian computation gives the left Haar measure $da \, db/a^2$ and the right Haar measure $da \, db/a$. Harmonic analysis on groups starts from Haar measure.

::: check chk:rmk-haar
1. Find the Haar measure $\int_E dx/x$ of $E = [1, e]$ and of $3E$.
2. Is counting measure a Haar measure on the group $\mathbb{Z}$ under addition?
3. Write the Haar measure of part 4 of @prop:rmk-haar-examples for $n = 1$.
:::
