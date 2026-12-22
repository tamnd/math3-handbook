---
title: Exercises
---

::: exercise exr:rmt-locally-bounded {level=1}
Which of these families are locally bounded on $\mathbb{D}$? (a) $\{ z^n : n \ge 1 \}$; (b) $\{ n z^n : n \ge 1 \}$; (c) $\{ n z : n \ge 1 \}$; (d) the maps $\frac{c}{1 - z}$ with $|c| \le 1$.
:::

::: exercise exr:rmt-normal-which {level=1}
Show that the family $\{ z^n : n \ge 1 \}$ is normal on $\mathbb{D}$ and not normal on $\{ |z| > 1 \}$. Is it normal on the disc $D(1, \frac12)$?
:::

::: exercise exr:rmt-half-planes {level=1}
Find the Riemann map of the right half plane $\{ \operatorname{Re} z > 0 \}$ with base point $1$. Compare its conformal radius at $1$ with the bounds of @eq:rmt-conformal-radius.
:::

::: exercise exr:rmt-bounded-compact {level=2}
Let $U$ be a region. Show that $\{ f \in H(U) : |f(z)| \le 1 \text{ for all } z \in U \}$ is a compact subset of $H(U)$ with the metric @eq:rmt-metric.
:::

::: exercise exr:rmt-slit-plane {level=2}
Show that $f(z) = \frac{\sqrt{z} - 1}{\sqrt{z} + 1}$, with the principal square root, is the Riemann map of $\mathbb{C} \setminus (-\infty, 0]$ with base point $1$, and that $f'(1) = \frac14$.
:::

::: exercise exr:rmt-plane-not-disc {level=2}
1. Show with Liouville's theorem that $\mathbb{C}$ is not conformally equivalent to $\mathbb{D}$.
2. Show that $\mathbb{D} \setminus \{ 0 \}$ is not conformally equivalent to $\mathbb{D}$. Hint: extend a conformal map $g \colon \mathbb{D} \setminus \{ 0 \} \to \mathbb{D}$ to $0$.
:::

::: exercise exr:rmt-positive-real {level=2}
Let $\mathcal{P}$ be the family of holomorphic $f$ on $\mathbb{D}$ with $\operatorname{Re} f > 0$ and $f(0) = 1$. Show that $|f(z)| \le \frac{1 + |z|}{1 - |z|}$ for $f \in \mathcal{P}$, and that $\mathcal{P}$ is a normal family.
:::

::: exercise exr:rmt-annulus {level=2}
Let $A = \{ 1 < |z| < 2 \}$. Show without @thm:rmt-simply-connected that there is no holomorphic $g$ on $A$ with $g(z)^2 = z$. Hint: integrate $g'/g$ along the circle $|z| = \frac32$.
:::

::: exercise exr:rmt-conformal-radius {level=2}
Find the Riemann map and the conformal radius of (a) the strip $\{ 0 < \operatorname{Im} z < \pi \}$ at $\frac{i\pi}{2}$, and (b) the quadrant $\{ \operatorname{Re} z > 0, \operatorname{Im} z > 0 \}$ at $1 + i$. Check the bounds of @eq:rmt-conformal-radius.
:::

::: exercise exr:rmt-real-symmetric {level=2}
Let $U \ne \mathbb{C}$ be simply connected with $\bar z \in U$ for all $z \in U$, and let $a \in U$ be real. Show that the Riemann map with base point $a$ satisfies $f(\bar z) = \overline{f(z)}$, and that $f$ is real on $U \cap \mathbb{R}$.
:::

::: exercise exr:rmt-montel-converse {level=2}
Show that a normal family in $H(U)$ is locally bounded.
:::

::: exercise exr:rmt-vitali {level=3}
Let $(f_n)$ be a locally bounded sequence in $H(U)$, $U$ a region, and suppose that $\lim f_n(z)$ exists for each $z$ in a set $E \subseteq U$ with a limit point in $U$. Show that $(f_n)$ converges locally uniformly on $U$. This is Vitali's theorem.
:::

::: exercise exr:rmt-automorphisms {level=3}
Let $U \ne \mathbb{C}$ be simply connected, $a \in U$, and $f$ the Riemann map with base point $a$.

1. Show that the automorphisms of $U$ are the maps $f^{-1} \circ T \circ f$ with $T$ an automorphism of $\mathbb{D}$.
2. Show that an automorphism $S$ of $U$ with $S(a) = a$ is $f^{-1}(e^{i\theta} f)$ for some real $\theta$, and that $S$ is the identity if also $S'(a) > 0$.
3. Show that the automorphisms of $U$ act transitively on $U$.
:::

::: exercise exr:rmt-quarter {level=4 source=bieberbach1916}
This exercise proves the Koebe quarter theorem.

1. Let $g(z) = z + b_0 + \sum_{n \ge 1} b_n z^{-n}$ be injective and holomorphic on $\{ |z| > 1 \}$. The image of the circle $|z| = r > 1$ bounds a region of area $\frac{1}{2i} \oint \bar g \, dg$. Show that this area is $\pi \big( r^2 - \sum_n n |b_n|^2 r^{-2n} \big)$, and deduce $\sum_n n |b_n|^2 \le 1$.
2. Let $f(z) = z + a_2 z^2 + \dots$ be univalent on $\mathbb{D}$. Show that $h(z) = z \sqrt{f(z^2)/z^2}$ is an odd univalent function, and apply part 1 to $g(z) = 1/h(1/z)$ to get $|a_2| \le 2$.
3. Let $w \notin f(\mathbb{D})$. Apply part 2 to $\frac{w f}{w - f}$ and deduce $|w| \ge \frac14$.
:::

::: exercise exr:rmt-caratheodory {level=4 source=caratheodory1913}
Let $U$ be the inside of a Jordan curve $J$, and $g \colon \mathbb{D} \to U$ conformal. Let $|z_0| = 1$, $0 < \delta < 1$, and let $L(\rho)$ be the length of the image under $g$ of the arc $C_\rho = \{ |z - z_0| = \rho \} \cap \mathbb{D}$.

1. Show that $\int_\delta^{\sqrt\delta} L(\rho)^2 \frac{d\rho}{\rho} \le \pi \operatorname{area}(U)$, and deduce that some $\rho \in (\delta, \sqrt\delta)$ has $L(\rho)^2 \le \frac{2\pi \operatorname{area}(U)}{\log(1/\delta)}$.
2. Use part 1 to show that $g$ is uniformly continuous on $\mathbb{D}$, so that it extends continuously to $\bar{\mathbb{D}}$. You may use that for each $\varepsilon > 0$ there is $\eta > 0$ such that two points of $J$ at distance less than $\eta$ cut $J$ into two arcs, one of diameter less than $\varepsilon$.
:::

::: exercise exr:rmt-square-compute {level=2 compute=true}
1. Compute $K = \int_0^1 (1 - t^4)^{-1/2} \, dt$ and $\int_0^1 (1 + t^4)^{-1/2} \, dt$ to six digits, and check that the second is $K/\sqrt{2}$. Explain this with @eq:rmt-square.
2. Run the Go package `riemannmap` on the square $Q$ for $200$ and $400$ steps, and check that the bracket contains $\sqrt{2} K$.
3. Suppose that $1 - r_n \approx C/n$. Estimate $C$ from the table in @sec:rmt-computing, and the number of steps for a bracket of width $10^{-3}$.
:::

::: exercise exr:rmt-lean {level=2 lean=true}
Prove in Lean with Mathlib the form of the Arzelà-Ascoli theorem used in Montel's theorem. On a compact space, let a set of bounded continuous functions with values in $\mathbb{C}$ be bounded by $R$ at each point and equicontinuous. Show that its closure is compact. Use `BoundedContinuousFunction.arzela_ascoli`. Then show that a locally uniform limit of holomorphic functions on an open set is holomorphic, with `TendstoLocallyUniformlyOn.differentiableOn`.
:::

::: lean exr:rmt-lean
:::
