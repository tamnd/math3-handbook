---
title: Exercises
---

::: exercise exr:plbd-polygon-polars {level=1}
Find the polar and the product $\operatorname{vol}(K) \operatorname{vol}(K^\circ)$ for these four polygons: the rhombus $\operatorname{conv}\{ (\pm 2, 0), (0, \pm 1) \}$, the triangle with the vertices $(1, 0)$, $(0, 1)$, $(-1, -1)$, the rectangle $[-1, 3] \times [-1, 1]$, and the hexagon with the vertices $\pm(1, 0)$, $\pm(0, 1)$, $\pm(1, 1)$. In which cases is the product equal to $\mathcal{P}(K)$?
:::

::: exercise exr:plbd-intersection {level=1}
Let $K$ and $L$ be convex bodies with $0$ in their interiors. Show that $(\operatorname{conv}(K \cup L))^\circ = K^\circ \cap L^\circ$ and $(K \cap L)^\circ = \operatorname{conv}(K^\circ \cup L^\circ)$.
:::

::: exercise exr:plbd-ellipse-point {level=1}
Let $E$ be the ellipse $x_1^2/a^2 + x_2^2/b^2 \le 1$. Use @ex:plbd-polar-disc to show that $\operatorname{vol}(E) \, \Phi_E(z) = \pi^2 (1 - z_1^2/a^2 - z_2^2/b^2)^{-3/2}$ for $z \in \operatorname{int} E$. For which $z$ is this product $2\pi^2$?
:::

::: exercise exr:plbd-rectangle {level=1}
Let $R = [0, a] \times [0, b]$ and $z = (s, t) \in \operatorname{int} R$. Show that $\Phi_R(z) = ab/(2 s (a - s) t (b - t))$. Deduce that $s(R)$ is the centre and that $\mathcal{P}(R) = 8$, and compare with @eq:plbd-square.
:::

::: exercise exr:plbd-translate {level=2}
Let $K$ be a convex body with $0 \in \operatorname{int} K$, and let $z \in \operatorname{int} K$.

1. Show that $\langle z, y \rangle < 1$ for $y \in K^\circ$, and that $F(y) = y/(1 - \langle z, y \rangle)$ maps $K^\circ$ one to one onto $(K - z)^\circ$.
2. Show that $\Phi_K(z) = \int_{K^\circ} (1 - \langle z, y \rangle)^{-n-1} \, dy$. Check this for $K = [-1, 1]$.
3. Deduce part 4 of @thm:plbd-santalo-point at $z = 0$.
:::

::: exercise exr:plbd-quadrilateral {level=2 compute=true}
Let $Q$ be the quadrilateral with the vertices $(0, 0)$, $(2, 0)$, $(2, 1)$, $(0, 2)$. Find the vertices of $(Q - z)^\circ$ for $z \in \operatorname{int} Q$. Then use `Santalo`, `PolarMoment` and `Product` of the Go package to find $s(Q)$ and $\mathcal{P}(Q)$, compare $s(Q)$ with the centroid of $Q$, and check one value by hand.
:::

::: exercise exr:plbd-gauge-integral {level=2}
Let $K \subseteq \mathbb{R}^k$ and $L \subseteq \mathbb{R}^l$ be convex bodies with $0$ in their interiors.

1. Show that $\int_{\mathbb{R}^k} \varphi(\|x\|_K) \, dx = k \operatorname{vol}(K) \int_0^\infty \varphi(r) r^{k-1} \, dr$ for each measurable $\varphi \ge 0$, and that $\int e^{-\|x\|_K} \, dx = k! \operatorname{vol}(K)$.
2. Show that $\|(x, y)\|_{K \oplus L} = \|x\|_K + \|y\|_L$.
3. Deduce $\operatorname{vol}(K \oplus L) = \frac{k! \, l!}{(k + l)!} \operatorname{vol}(K) \operatorname{vol}(L)$.
:::

::: exercise exr:plbd-firey {level=2}
Let $K$ and $L$ be convex bodies in $\mathbb{R}^n$ with $0$ in their interiors. Show that
$$ \operatorname{vol}((K + L)^\circ)^{-1/n} \ge \operatorname{vol}(K^\circ)^{-1/n} + \operatorname{vol}(L^\circ)^{-1/n} . $$
Use part 4 of @prop:plbd-radial and the inequality of Hölder with the exponents $(n + 1)/n$ and $n + 1$. Check the case $K = [-1, 2]$, $L = [-2, 1]$.
:::

::: exercise exr:plbd-interval {level=2 lean=true}
Let $a < 0 < b$. Show that the polar of $[a, b]$ in $\mathbb{R}$ is $[1/a, 1/b]$. Then prove it in Lean, with the polar written as the set of the $y$ with $x y \le 1$ for all $x \in [a, b]$.
:::

::: exercise exr:plbd-cube-sections {level=2}
Let $C = [-1, 1]^3$ and $E = \{ x : x_1 + x_2 + x_3 = 0 \}$. Use @prop:plbd-sections to find the polar of $C \cap E$ in $E$. Show that $C \cap E$ and its polar are regular hexagons with the areas $3\sqrt3$ and $\sqrt3$, and compare their product with @eq:plbd-polygons.
:::

::: exercise exr:plbd-boundary-bound {level=2}
Let $n \ge 2$, let $K$ be a convex body with interior points and the diameter $D$, and let $z \in \operatorname{int} K$ have the distance $\delta$ from $\partial K$. Show that $\Phi_K(z) \ge \kappa_{n-1}/(n D^{n-1} \delta)$. This gives a second proof of part 2 of @thm:plbd-santalo-point.
:::

::: exercise exr:plbd-lp-gamma {level=2}
For $1 < p < \infty$ let $B_p^n$ be the set of the $x \in \mathbb{R}^n$ with $\sum_i |x_i|^p \le 1$, and let $1/p + 1/q = 1$. Show that $(B_p^n)^\circ = B_q^n$ and
$$ \operatorname{vol}(B_p^n) = \Big( \frac{2 \Gamma(1/p)}{p} \Big)^n \frac{p}{n \, \Gamma(n/p)} . $$
Check the value of $\mathcal{P}(B_4)$ in @ex:plbd-lp-balls.
:::

::: exercise exr:plbd-john {level=2}
Let $K = -K$ be a convex body in $\mathbb{R}^n$ with interior points. Use the John ellipsoid of Chapter 9 (@thm:jhne-ellipsoid, @eq:jhne-affine, @thm:jhne-bounds) to show that $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge n^{-n/2} \kappa_n^2$. Compare with @thm:plbd-bourgain-milman for $n = 2$.
:::

::: exercise exr:plbd-hanner-counts {level=3}
Show that up to invertible linear maps there are exactly $1$, $1$, $2$ and $4$ Hanner polytopes in the dimensions $1$, $2$, $3$ and $4$. Show that the four in $\mathbb{R}^4$ have $16$, $12$, $10$ and $8$ extreme points. An extreme point of $H$ is a point of $H$ that is not the midpoint of two different points of $H$.
:::

::: exercise exr:plbd-meyer-plane {level=3}
Let $K \subseteq \mathbb{R}^2$ be an unconditional body with interior points. Show that $\operatorname{vol}(K) \operatorname{vol}(K^\circ) = 8$ if and only if $K$ is a rectangle $[-\alpha, \alpha] \times [-\beta, \beta]$ or a rhombus $\operatorname{conv}\{ (\pm \alpha, 0), (0, \pm \beta) \}$. Use the cases of equality in the proof of @thm:plbd-unconditional.
:::

::: exercise exr:plbd-functional-line {level=3}
Let $\varphi, \psi : \mathbb{R} \to [0, \infty)$ be even and continuous, with $\varphi(x) \psi(y) \le e^{-xy}$ for all $x, y$ with $xy > 0$. Show that $\int \varphi \int \psi \le 2\pi$, and that $\varphi = \psi = e^{-x^2/2}$ gives equality. Put $x = e^s$, and prove the case of the inequality of Prékopa and Leindler from @sec:brmk-stability that you need.
:::

::: exercise exr:plbd-hexagon-path {level=3}
Let $v_k = (\cos(k\pi/3), \sin(k\pi/3))$, and let $P_t$ be the hexagon with the vertices $w_t, v_1, v_2, -w_t, v_4, v_5$, where $w_t = v_0 + t(v_1 - v_5)$.

1. Show that $P_t$ is convex for $|t| \le \frac12$, that its area is $\frac32 \sqrt3$, and that $P_{\pm 1/2}$ is a parallelogram.
2. Show that $\operatorname{vol}(P_t^\circ) = \frac{8}{\sqrt3} - \frac{2}{\sqrt3 \, (1 - t^2)}$.
3. Deduce that $\mathcal{P}(P_t) = 12 - 3/(1 - t^2)$, and compare with @thm:plbd-plane.
:::

::: exercise exr:plbd-rotation {level=4}
Let $m \ge 3$, and let $K \subseteq \mathbb{R}^2$ be a convex body with interior points and $RK = K$, where $R$ is the rotation by $2\pi/m$. Show that $\mathcal{P}(K) \ge m^2 \sin^2(\pi/m)$, the value of the regular $m$-gon in @eq:plbd-polygons. Use cones $C$ with the angle $2\pi/m$ and a lower bound for $\operatorname{vol}(K \cap C) \operatorname{vol}(K^\circ \cap C)$.
:::

## Talk about it

1. The Steiner symmetrization raises the volume product. Why does this make the lower bounds of Mahler much harder than the upper bound?
2. The polar turns sections into projections and products into convex hulls. Which statements of this chapter change into other statements of this chapter under the polar?
3. In the plane we removed vertices one by one and the product went down. What stops the same method in space?
