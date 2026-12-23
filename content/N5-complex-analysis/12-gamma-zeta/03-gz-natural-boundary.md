---
title: Natural boundaries
---

The series $\sum z^n$ stops at $|z| = 1$ because its sum has a pole at $1$, and its continuation reaches every other point. Some series stop at every point of the circle. This section gives such series and shows a case where continuation across a boundary is possible.

## Regular and singular points

Let $f(z) = \sum a_n (z - c)^n$ have the radius $R$ with $0 < R < \infty$, and let $D = D(c, R)$. A point $\zeta$ with $|\zeta - c| = R$ is a *regular point* of $f$ if there are a disc $E$ about $\zeta$ and a holomorphic $g$ on $E$ with $g = f$ on $E \cap D$. Otherwise $\zeta$ is a *singular point* of $f$. The regular points form an open subset of the circle, since the disc $E$ also serves the nearby points of the circle.

At least one point of the circle is singular. If all points were regular, the circle would be covered by finitely many discs $E_k$ with functions $g_k$. Two of them agree on $E_k \cap E_l \cap D$, so they agree on $E_k \cap E_l$ by the identity theorem. Together with $f$ they define a holomorphic function on a disc $D(c, R + \delta)$. By @thm:cif-analytic its series at $c$, which is the series of $f$, would converge on this larger disc, which contradicts @thm:cps-cauchy-hadamard.

::: definition def:gz-natural-boundary (Natural boundary)
The circle $|z - c| = R$ is the **natural boundary** of the series $f$ if every point of the circle is a singular point of $f$. More generally, let $f$ be holomorphic on a region $U$. The boundary of $U$ is the natural boundary of $f$ if no boundary point has a disc $E$ about it and a holomorphic $g$ on $E$ that agrees with $f$ on a component of $E \cap U$.
:::

::: lean def:gz-natural-boundary
:::

If the circle is the natural boundary, no continuation of $(f, D)$ along a path can leave the closed disc. So the series already gives the whole of the function.

## A series with gaps

::: proposition prop:gz-lacunary (A series that cannot be continued) {lean="none: needs the growth of the series on the radii to all roots of unity of order a power of 2; the proof is long"}
The series $f(z) = \sum_{n \ge 0} z^{2^n}$ has the radius $1$, and the unit circle is its natural boundary.
:::

::: proof
The coefficients are $0$ and $1$, and infinitely many are $1$, so the radius is $1$. Let $w$ be a root of unity of order $2^m$. For $n \ge m$, $w^{2^n} = 1$, so for $0 < r < 1$,
$$ f(rw) = \sum_{n < m} (rw)^{2^n} + \sum_{n \ge m} r^{2^n} . $$
The first sum has modulus at most $m$. The second sum is at least $\sum_{n = m}^{N} r^{2^n}$ for each $N$, which tends to $N - m + 1$ as $r \to 1$. So $|f(rw)| \to \infty$, and $w$ is not a regular point: a regular point has a disc $E$ on which $g$ is bounded near $w$. The roots of unity of order $2^m$, for all $m$, are dense in the circle. The singular points form a closed set, so every point is singular.
:::

@fig:gz-natural-boundary shows the growth of $|f|$ along three radii. The growth is slow: about one unit for each doubling of $\frac{1}{1 - r}$.

::: figure fig:gz-natural-boundary {fig=n5-gz-natural-boundary width=0.52}
The modulus of $f(z) = \sum z^{2^n}$ along the radii $rw$, $0 \le r < 1$, to the roots of unity $w = 1$, $w = i$ (dashed) and $w = e^{i\pi/4}$, drawn against $\log_{10} \frac{1}{1 - r}$. At $r = 1 - 10^{-6}$ the modulus is $19.60$ for $w = 1$, near $\log_2 10^6 = 19.93$. On each radius the modulus grows without bound.
:::

The proof uses only the large gaps between the exponents. Hadamard proved that large gaps are always enough [@hadamard1892].

::: theorem thm:gz-gap (Hadamard's gap theorem) {lean="none: the gap theorem of Hadamard is not in Mathlib; the proof is long"}
Let $f(z) = \sum_{k \ge 0} a_k z^{n_k}$ have the radius $1$, where the exponents satisfy $n_{k+1} \ge \lambda n_k$ for all $k$, with a fixed $\lambda > 1$. Then the unit circle is the natural boundary of $f$.
:::

We do not prove the theorem. The series $\sum z^{n!}$ and $\sum 2^{-k} z^{3^k}$ satisfy its hypothesis. The second converges uniformly on the closed disc, so its sum is continuous up to the circle and still has no continuation across any point. So the natural boundary is not caused by growth of $f$ near the circle.

## Reflection as a continuation

The Schwarz reflection principle (@thm:harm-schwarz-reflection) is a tool to continue across a boundary. Let $U$ be a region that is symmetric about $\mathbb{R}$, let $U^+$ be its part in the upper half plane, and let $I = U \cap \mathbb{R}$. If $f$ is holomorphic on $U^+$, continuous on $U^+ \cup I$ and real on $I$, then
$$ F(z) = \begin{cases} f(z) , & z \in U^+ \cup I , \\ \overline{f(\bar z)} , & z \in U^- , \end{cases} $$
is holomorphic on $U$. So each point of $I$ is a regular point of $f$, and $F$ is the continuation of $f$ across $I$.

::: check chk:gz-natural-boundary
1. Show that the point $1$ is a singular point of $\sum \frac{z^n}{n^2}$, although the series converges absolutely on the closed disc.
2. Which points of the unit circle are singular for $\frac{1}{1 + z^2}$?
3. Does $\sum z^{n^2}$ satisfy the hypothesis of @thm:gz-gap?
:::
