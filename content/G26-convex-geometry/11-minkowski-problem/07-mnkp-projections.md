---
title: Projection bodies and Alexandrov's theorem
---

## The projection body

Hold a convex body $K$ in the light of a far lamp in the direction $u$. Its shadow on a wall orthogonal to $u$ is a translate of $K | u^\perp$. By @eq:mnkp-shadow its area is
$$ |K | u^\perp|_{n-1} = \frac12 \int_{S^{n-1}} |\langle u, v \rangle| \, dS_K(v) = \frac12 \, C S_K(u) , $$
half the cosine transform of $S_K$. The areas of all the shadows form one body.

::: proposition prop:mnkp-projection-body (The projection body) {lean="none: Mathlib has no surface area measure and no zonoids"}
Let $n \ge 2$ and let $K$ be a convex body in $\mathbb{R}^n$.

1. There is exactly one convex body $\Pi K$ with $h_{\Pi K}(x) = \frac12 \int |\langle x, v \rangle| \, dS_K(v)$ for all $x$. So $h_{\Pi K}(u) = |K | u^\perp|_{n-1}$ for unit vectors $u$.
2. $\Pi K$ is a zonoid with the centre $0$, and its measure in @eq:mnkp-zonoid is $\frac12 (S_K)_e$.
3. $\Pi(K + x) = \Pi K$, $\Pi(\lambda K) = \lambda^{n-1} \Pi K$ for $\lambda \ge 0$, and $\Pi(gK) = g \Pi K$ for each orthogonal map $g$.
4. $\Pi K$ has interior points if and only if $K$ has interior points.
:::

We call $\Pi K$ the **projection body** of $K$.

::: proof
The function $x \mapsto \frac12 \int |\langle x, v \rangle| \, dS_K(v)$ is positively homogeneous, and it is subadditive since $|\langle x + y, v \rangle| \le |\langle x, v \rangle| + |\langle y, v \rangle|$. By @thm:cbod-support it is the support function of exactly one convex body. Since $|\langle x, v \rangle|$ is even in $v$, the function is $C\rho$ with $\rho = \frac12 (S_K)_e$, and @thm:mnkp-zonoid with $c = 0$ gives part 2. Part 3 follows from part 4 of @prop:mnkp-area-measure; for example $\int |\langle x, v \rangle| \, dS_{gK}(v) = \int |\langle x, g v \rangle| \, dS_K(v) = \int |\langle g^{-1} x, v \rangle| \, dS_K(v)$, and $h_{\Pi K}(g^{-1} x) = h_{g \Pi K}(x)$. If $K$ has interior points, then $h_{\Pi K} > 0$ on the sphere, as in the proof of part 5 of @prop:mnkp-area-measure. A continuous positive function on the sphere has a positive minimum $r$, and then $rB \subseteq \Pi K$. If $K$ has no interior points, then $S_K$ is concentrated on some $v^\perp$ by part 7 of @prop:mnkp-area-measure, so $h_{\Pi K}(v) = h_{\Pi K}(-v) = 0$ and $\Pi K \subseteq v^\perp$.
:::

::: example ex:mnkp-projection-bodies (Three projection bodies)
*The cube.* $C = [0, 1]^3$ has $S_C = \sum_i (\delta_{e_i} + \delta_{-e_i})$, so $h_{\Pi C}(x) = |x_1| + |x_2| + |x_3|$ and $\Pi C = [-1, 1]^3$. Indeed every shadow of the unit cube along a coordinate axis is a unit square, and $h_{\Pi C}(e_1) = 1$.

*The octahedron.* $O = \operatorname{conv}\{\pm e_i\}$ has the mass $\frac{\sqrt3}{2}$ at each of the eight normals $\varepsilon / \sqrt3$. So
$$ h_{\Pi O}(x) = \frac12 \sum_{\varepsilon} \frac{\sqrt3}{2} \cdot \frac{|\langle x, \varepsilon \rangle|}{\sqrt3} = \sum_{\varepsilon_1 = 1} \Big| \Big\langle x, \frac{\varepsilon}{2} \Big\rangle \Big| , $$
and $\Pi O = \sum_{\varepsilon_1 = 1} [-\varepsilon/2, \varepsilon/2]$ is a zonotope of four segments, a rhombic dodecahedron. Each three of the four vectors $\varepsilon$ have $|\det| = 4$, so $\operatorname{vol}(\Pi O) = 4 \cdot 4 = 16$ by @thm:mixv-zonotope.

*The regular tetrahedron.* Let $T$ have the vertices $w_1 = (1, 1, 1)$, $w_2 = (1, -1, -1)$, $w_3 = (-1, 1, -1)$ and $w_4 = (-1, -1, 1)$. Its edges have the length $2\sqrt2$, its facets the area $2\sqrt3$, and its volume is $\frac83$. The facet opposite $w_i$ has the outer normal $-w_i / \sqrt3$. So $h_{\Pi T}(x) = \sum_i |\langle x, w_i \rangle|$ and $\Pi T = \sum_i [-w_i, w_i] = 2 \Pi O$, with the volume $128$. @fig:mnkp-projection shows the three bodies in their projection bodies.
:::

::: figure fig:mnkp-projection {fig=g26-mnkp-projection width=0.95}
(a) The cube $C = [0, 1]^3$ and its projection body $[-1, 1]^3$. (b) The octahedron $O$ and its projection body, the rhombic dodecahedron $\sum_{\varepsilon_1 = 1} [-\varepsilon/2, \varepsilon/2]$. (c) The regular tetrahedron $T$; its projection body is $2 \Pi O$, and (c) is drawn at half the scale of (b).
:::

## Alexandrov's projection theorem

::: theorem thm:mnkp-alexandrov (Alexandrov's projection theorem) {lean="none: Mathlib has no surface area measure"}
Let $n \ge 2$, and let $K$ and $L$ be convex bodies in $\mathbb{R}^n$ with interior points and with centres of symmetry. If $|K | u^\perp|_{n-1} = |L | u^\perp|_{n-1}$ for all unit vectors $u$, then $L$ is a translate of $K$.
:::

We call this result **Alexandrov's projection theorem**.

::: proof
Move $K$ and $L$ so that their centres are at $0$; this changes neither the areas of the shadows nor the measures (@prop:mnkp-area-measure). Then $S_K$ and $S_L$ are even by @cor:mnkp-symmetry. The hypothesis says $C S_K = C S_L$ on the sphere, so @thm:mnkp-cosine gives $S_K = S_L$. By @thm:mnkp-uniqueness, $L$ is a translate of $K$.
:::

The same proof shows more: for bodies with interior points, $\Pi K = \Pi L$ if and only if $S_K$ and $S_L$ have the same even part. Without symmetry the theorem fails, and the examples are easy to find.

- In the plane the shadow of $K$ on the line $u^\perp$ has the length of the width of $K$ in the direction orthogonal to $u$. So two bodies of the same constant width, a Reuleaux triangle and a disc, have the same shadows (@fig:mnkp-shadow). A triangle $T$ and the hexagon $\frac12 (T - T)$ also have the same widths, so the same shadows.
- In space, the tetrahedron of @ex:mnkp-projection-bodies has $(S_T)_e = \sqrt3 \sum_\varepsilon \delta_{\varepsilon / \sqrt3} = 2 S_O = S_{\sqrt2 O}$. So $T$ and $\sqrt2 \, O$ have the same projection body, but $\operatorname{vol}(T) = \frac83$ and $\operatorname{vol}(\sqrt2 O) = \frac{8\sqrt2}{3}$.
- For flat bodies the theorem fails even with symmetry. Take a square of side $\sqrt\pi$ and a disc of radius $1$ in the plane $x_3 = 0$ of $\mathbb{R}^3$. They have the same measure, so shadows of the same areas.

::: figure fig:mnkp-shadow {fig=g26-mnkp-shadow width=0.85}
A Reuleaux triangle and a disc of the same width $w$. In each direction their shadows on a line have the length $w$, so the shadows cannot tell the bodies apart. Alexandrov's theorem needs a centre of symmetry, and the Reuleaux triangle has none.
:::

## The volume of the projection body

By @exr:mnkp-ellipsoids, $\operatorname{vol}(\Pi(AK)) = |\det A|^{n-1} \operatorname{vol}(\Pi K)$ for each invertible linear map $A$. So the ratio $\operatorname{vol}(\Pi K) / \operatorname{vol}(K)^{n-1}$ does not change under affine maps. In $\mathbb{R}^3$ it is $8$ for the cube, $16 / (4/3)^2 = 9$ for the octahedron and $128 / (8/3)^2 = 18$ for the tetrahedron. Each shadow of the ball is a ball of dimension $n - 1$, so $\Pi B = \kappa_{n-1} B$, and its ratio is $\kappa_{n-1}^n \kappa_n^{2-n}$, which is $3\pi^2/4 \approx 7.4022$ in $\mathbb{R}^3$. Petty conjectured that the ellipsoids give the smallest ratio among all bodies with interior points [@petty1972], as [@openai2026petty, Section 1] reports. In the plane, $\Pi K$ is $K - K$ turned by a quarter turn (@exr:mnkp-plane-projection), and the ratio is $\operatorname{area}(K - K) / \operatorname{area}(K)$, which is at least $4$ by the Brunn-Minkowski inequality, with equality exactly for symmetric bodies (@thm:brmk-compact, @thm:brmk-equality). So the conjecture is a question for $n \ge 3$. A preprint of OpenAI of 24 September 2026 claims a proof in every dimension $n \ge 4$ [@openai2026petty]. Its Section 1 reports that a preprint of Chen, Feng, Li, Xi and Xu of 7 August 2026 claims the case $n = 3$. We have checked neither proof. The repository of the preprint also lists a formal proof in Lean, which we have not run. For this book the statement stays a conjecture.

::: check chk:mnkp-projections

1. Find $\Pi K$ for the box $[0, a] \times [0, b] \times [0, c]$.
2. Let $K$ be the disc of radius $1$ in the plane $x_3 = 0$ of $\mathbb{R}^3$. Find $h_{\Pi K}$ and describe $\Pi K$.
3. Why is the projection body of every body a centrally symmetric body?
:::
