---
title: The plane and zonoids
---

In this section we prove both conjectures of Mahler in the plane, and the symmetric conjecture for zonoids in all dimensions.

## Moving a vertex

Let $P$ be a convex polygon with $0 \in \operatorname{int} P$ and with the vertices in counterclockwise order. We write $\det(x, y) = x_1 y_2 - x_2 y_1$. Let $a$, $v$, $b$ be three consecutive vertices, and let $a'$ be the vertex before $a$ and $b'$ the vertex after $b$. For $t \in \mathbb{R}$ let $v_t = v + t(b - a)$, and let $P_t$ be the polygon with $v_t$ in the place of $v$. Let $J$ be the set of the $t$ with $\det(a - a', v_t - a) > 0$ and $\det(b - v_t, b' - b) > 0$. These conditions say that $P_t$ is convex with the vertices $a$ and $b$. They are linear in $t$, and $\det(a - a', b - a) > 0$ and $\det(b - a, b' - b) > 0$ if $P$ has at least $4$ vertices, so $J = (t_-, t_+)$ is a bounded open interval that contains $0$. At $t_-$ the point $v_t$ lies on the line through $a'$ and $a$, and at $t_+$ on the line through $b$ and $b'$. So $P_{t_\pm}$ has one vertex less than $P$. Let $P'$ be the polygon $P$ without the vertex $v$.

::: lemma lem:plbd-vertex (Moving one vertex) {lean="none: Mathlib has no polar of a polygon"}
Let $P$ have at least $4$ vertices, and suppose that $0$ does not lie in the open triangle with the vertices $a$, $v$, $b$. Then $\operatorname{vol}(P_t) = \operatorname{vol}(P)$ for $t \in [t_-, t_+]$, and $t \mapsto \operatorname{vol}(P_t^\circ)$ is concave on $[t_-, t_+]$. If $\det(a, b) > 0$, then with the area $\Delta$ of the triangle $a v b$,
$$ \operatorname{vol}(P_t^\circ) = \operatorname{vol}(P'^\circ) - \frac{2 \Delta^2}{\det(a, b) \, \det(v_t, b) \, \det(a, v_t)} , $$ {#eq:plbd-vertex}
and the two factors $\det(v_t, b)$ and $\det(a, v_t)$ are positive linear functions of $t$.
:::

::: proof
The triangle $a v_t b$ has the base $[a, b]$ and a fixed height, so its area is $\Delta$ for all $t$. The polygon $P_t$ is $P'$ together with this triangle, so its area does not change.

Let $\det(a, b) > 0$. Then $0$ lies on the inner side of the edge $[a, b]$ of $P'$, so $0 \in \operatorname{int} P'$ and $0 \in \operatorname{int} P_t$. Since $0$ lies on the left of the edges $[a, v_t]$ and $[v_t, b]$, the numbers $\det(a, v_t) = \det(a, v) + t \det(a, b)$ and $\det(v_t, b) = \det(v, b) - t \det(a, b)$ are positive. By @thm:pltp-polar, $P_t^\circ = P'^\circ \cap \{ y : \langle y, v_t \rangle \le 1 \}$, and the vertex of $P'^\circ$ that belongs to the edge $[a, b]$ is cut off. The piece that is cut off is the triangle bounded by the lines $\langle y, a \rangle = 1$, $\langle y, b \rangle = 1$ and $\langle y, v_t \rangle = 1$. Its vertices solve two of the three equations each, and Cramer's rule gives its area as $D^2/(2 |\det(a, b) \det(b, v_t) \det(v_t, a)|)$, where $D = \det(a, b) + \det(b, v_t) + \det(v_t, a)$ is $\pm 2\Delta$. This is @eq:plbd-vertex. The function $1/(l_1 l_2) = \exp(-\log l_1 - \log l_2)$ is convex for positive linear $l_1$, $l_2$, so $\operatorname{vol}(P_t^\circ)$ is concave on $J$.

Let $\det(a, b) = 0$. Then $0$ lies on the open segment $(a, b)$, since $0 \in \operatorname{int} P$. Let $z_s = -s w$, where $w$ is the unit normal of $[a, b]$ that points to $v$, and $s > 0$ is small. Then $\det(a - z_s, b - z_s) > 0$, and the first case gives that $t \mapsto \Phi_{P_t}(z_s)$ is concave on $J$. As $s \to 0$, these functions tend to $\operatorname{vol}(P_t^\circ)$ by the continuity of $\Phi_{P_t}$ (@thm:plbd-santalo-point), and a limit of concave functions is concave.

At the ends of $J$, $P_t$ tends to $P_{t_\pm}$, and $\operatorname{vol}(P_t^\circ) = \frac12 \int h_{P_t}^{-2} \, d\gamma$ is continuous on $[t_-, t_+]$ by @prop:plbd-radial and @thm:mct-dominated. So it is concave there too.
:::

::: example ex:plbd-pentagon (A pentagon with a moving vertex)
Let $P$ be the regular pentagon with the vertices $(\cos\theta_k, \sin\theta_k)$, $\theta_k = \frac\pi2 + \frac{2\pi k}{5}$, and let $v = (0, 1)$. Its Santaló point is $0$, and $J = (-0.618034, 0.618034)$. The area stays $2.377641$, and our program gives these areas of the polar:

| $t$ | $-0.618034$ | $-0.309017$ | $0$ | $0.309017$ | $0.618034$ |
| --- | --- | --- | --- | --- | --- |
| $\operatorname{vol}(P_t^\circ)$ | $3.355198$ | $3.571213$ | $3.632713$ | $3.571213$ | $3.355198$ |

At $t = 0.1$, @eq:plbd-vertex gives $3.626483$, the same value as a direct computation. At the ends $P_t$ is a quadrilateral $E$ with $\operatorname{vol}(E) \operatorname{vol}(E^\circ) = 7.977458$. The Santaló point of $E$ is not $0$, and $\mathcal{P}(E) = 7.785812$. Both numbers are less than $8.637288$ for the pentagon. @fig:plbd-shadow shows the motion.
:::

::: figure fig:plbd-shadow {fig=g26-plbd-shadow width=0.85}
Left: the regular pentagon, the vertex $v$ that moves parallel to $b - a$, and the two end positions, where $P_t$ becomes a quadrilateral. Right: the area of $P_t^\circ$ as a function of $t$, a concave curve with its largest value at $t = 0$.
:::

## The plane

::: theorem thm:plbd-plane (Mahler's conjectures in the plane) {lean="none: Mathlib has no volume product"}
Let $K \subseteq \mathbb{R}^2$ be a convex body with interior points. Then $\mathcal{P}(K) \ge 27/4$. If $K = -K$, then $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge 8$.
:::

Here is the plan of the proof.

- For a polygon with at least $4$ vertices, we fix its Santaló point $z$ and move one vertex as in @lem:plbd-vertex, to the end where the area of the polar is not larger.
- This lowers $\mathcal{P}$ and removes one vertex. We repeat until a triangle remains.
- For a symmetric polygon we move $v$ and $-v$ together, until a parallelogram remains.
- A body is the limit of polygons that contain it, and only one inequality passes to the limit.

::: proof
Let $P$ be a polygon with $m \ge 4$ vertices, and translate it so that $s(P) = 0$. Let $v$ and $w$ be two vertices that are not neighbours. The neighbours of $w$ are not $v$, so the triangle at $w$ lies in the closed half-plane on the far side of the line through the neighbours $a$, $b$ of $v$. So the open triangles at $v$ and at $w$ do not meet, and one of them, say the one at $v$, does not contain $0$. By @lem:plbd-vertex, at one end $t_\pm$ of $J$ we have $\operatorname{vol}(P_t^\circ) \le \operatorname{vol}(P^\circ)$. The polygon $Q = P_{t_\pm}$ has $m - 1$ vertices, the same area, and $0 \in \operatorname{int} Q$. So
$$ \mathcal{P}(Q) = \operatorname{vol}(Q) M(Q) \le \operatorname{vol}(Q) \operatorname{vol}(Q^\circ) \le \operatorname{vol}(P) \operatorname{vol}(P^\circ) = \mathcal{P}(P) . $$
After $m - 3$ steps a triangle remains, so $\mathcal{P}(P) \ge 27/4$ by @ex:plbd-triangle.

Let $P = -P$ have $m \ge 6$ vertices. Then $0 = s(P)$, and $a$, $v$, $b$, $-a$, $-v$, $-b$ are distinct. Let $R$ be $P$ without $v$ and $-v$. It is symmetric with interior points, so $0 \in \operatorname{int} R$, and $[a, b]$ is an edge of $R$, so $\det(a, b) > 0$. Move $v$ to $v_t$ and $-v$ to $-v_t$. The proof of @lem:plbd-vertex shows that $\operatorname{vol}(P_t^\circ)$ is $\operatorname{vol}(R^\circ)$ minus two copies of the triangle of @eq:plbd-vertex, so it is concave. At an end of $J$ we get a symmetric polygon with $m - 2$ vertices and a product that is not larger. In the end a parallelogram remains, the image of a square under a linear map, with the product $4 \cdot 2 = 8$.

Let $K$ be a body, and translate it so that $s(K) = 0$. Let $\varepsilon > 0$. By part 2 of @thm:cbod-polytopes there is a polygon $P$ with $P \subseteq K \subseteq (1 + \varepsilon) P$. If $K = -K$, we replace $P$ by $\operatorname{conv}(P \cup -P)$, which also has these properties. Let $Q = (1 + \varepsilon) P$. Then $Q^\circ \subseteq K^\circ$ by @prop:plbd-polar-rules, and
$$ \mathcal{P}(Q) \le \operatorname{vol}(Q) \operatorname{vol}(Q^\circ) \le (1 + \varepsilon)^2 \operatorname{vol}(K) \operatorname{vol}(K^\circ) = (1 + \varepsilon)^2 \mathcal{P}(K) . $$
Since $\mathcal{P}(Q) \ge 27/4$, and $\ge 8$ in the symmetric case, the claims follow as $\varepsilon \to 0$.
:::

## Zonoids

A convex body is a **zonoid** if it is the limit in $\mathcal{K}^n$ of a sequence of zonotopes (@def:pltp-zonotope). Each zonoid $Z$ is centrally symmetric: if $Z_j = 2c_j - Z_j$ tend to $Z$, then $h_{Z_j}(u) - h_{-Z_j}(u) = 2 \langle c_j, u \rangle$ tends to $h_Z(u) - h_{-Z}(u)$, so $c_j \to c$ and $Z = 2c - Z$. The proof of Gordon, Meyer and Reisner [@gordonmeyerreisner1988] needs an estimate of a moment.

::: lemma lem:plbd-moment (A moment estimate) {lean="none: Mathlib has no such inequality"}
Let $n \ge 2$ and $a > 0$. Let $f : [0, \infty) \to [0, \infty)$ be $0$ on $(a, \infty)$, with $f(0) > 0$ and with $f^{1/(n-1)}$ concave and continuous on $[0, a]$. Then
$$ \int_0^\infty t f(t) \, dt \le \frac{n}{n + 1} \cdot \frac{\big( \int_0^\infty f(t) \, dt \big)^2}{f(0)} . $$
:::

For $n = 2$ and $f = 1$ on $[0, 1]$ the left side is $\frac12$ and the right side is $\frac23$.

::: proof
Let $c = f(0)/(n \int f)$ and $g(t) = f(0) (1 - ct)^{n-1}$ for $0 \le t \le 1/c$, and $g = 0$ beyond. Then $\int g = f(0)/(cn) = \int f$. Let $\varphi = f^{1/(n-1)}$ and $\psi(t) = f(0)^{1/(n-1)} (1 - ct)$. The function $\varphi - \psi$ is concave on $[0, a]$ and $0$ at $0$. If it is negative at $t_0$, then it is negative on $(t_0, a]$, since $(\varphi - \psi)(t_0) \ge (t_0/t)(\varphi - \psi)(t)$. So there is a $t^*$ with $f \ge g$ on $[0, t^*]$ and $f \le g$ on $(t^*, \infty)$. Then $(t - t^*)(f - g) \le 0$ everywhere, and
$$ \int_0^\infty t f \le \int_0^\infty t g + t^* \Big( \int f - \int g \Big) = \frac{f(0)}{c^2} \int_0^1 s (1 - s)^{n-1} \, ds = \frac{f(0)}{c^2 \, n(n + 1)} = \frac{n}{n + 1} \cdot \frac{(\int f)^2}{f(0)} . $$
:::

::: theorem thm:plbd-zonoids (Mahler's bound for zonoids) {lean="none: Mathlib has no zonoids"}
Let $Z \subseteq \mathbb{R}^n$ be a zonoid with centre $0$ and with interior points. Then $\operatorname{vol}(Z) \operatorname{vol}(Z^\circ) \ge 4^n/n!$.
:::

Here is the plan of the proof.

- For a zonotope $Z = \sum [-a_i, a_i]$, the integral of $h_Z = \sum |\langle a_i, \cdot \rangle|$ over $Z^\circ$ is a fixed multiple of $\operatorname{vol}(Z^\circ)$.
- @lem:plbd-moment bounds each term by the volume of the section $Z^\circ \cap a_i^\perp$, which is the polar of a projection of $Z$.
- Induction on $n$ and the volume formula of a zonotope finish the proof.
- A limit gives the claim for zonoids.

::: proof
Let $Z = [-a_1, a_1] + \dots + [-a_k, a_k]$ be a zonotope with interior points and all $a_i \ne 0$. We use induction on $n$. For $n = 1$ the product is $4$. Let $n \ge 2$, $u_i = a_i/|a_i|$, and $L = Z^\circ$. By part 1 of @prop:plbd-radial, $h_Z = \| \cdot \|_L$. Polar coordinates as in the proof of @prop:plbd-hanner give $\int_L \| y \|_L \, dy = n \operatorname{vol}(L) \int_0^1 s^n \, ds$, so by @prop:pltp-zonotope
$$ \frac{n}{n + 1} \operatorname{vol}(L) = \int_L h_Z(y) \, dy = \sum_{i=1}^k |a_i| \int_L |\langle u_i, y \rangle| \, dy . $$
Fix $i$, and let $f(t)$ be the $(n - 1)$-dimensional volume of $\{ y \in L : \langle y, u_i \rangle = t \}$. Since $L = -L$, $\int_L |\langle u_i, y \rangle| \, dy = 2 \int_0^\infty t f(t) \, dt$ and $\int_0^\infty f = \frac12 \operatorname{vol}(L)$. By @thm:brmk-sections, $f$ satisfies the conditions of @lem:plbd-moment, and $f(0) = \operatorname{vol}_{n-1}(L \cap u_i^\perp)$. By part 1 of @prop:plbd-sections, $L \cap u_i^\perp$ is the polar in $u_i^\perp$ of $Z | u_i^\perp$, which is a zonotope with interior points in $u_i^\perp$. With @lem:plbd-moment and the induction hypothesis,
$$ \int_L |\langle u_i, y \rangle| \, dy \le \frac{n}{2(n + 1)} \cdot \frac{\operatorname{vol}(L)^2}{\operatorname{vol}_{n-1}(L \cap u_i^\perp)} \le \frac{n}{2(n + 1)} \operatorname{vol}(L)^2 \, \frac{(n - 1)!}{4^{n-1}} \operatorname{vol}_{n-1}(Z | u_i^\perp) . $$
Next, $Z$ is a translate of $\sum [0, 2a_i]$. For $n$ indices with $i$ among them, $|\det(2a_i, 2a_{j_2}, \dots)| = 2|a_i|$ times the $(n - 1)$-dimensional determinant of the projections of the other vectors to $u_i^\perp$. So @thm:mixv-zonotope in $\mathbb{R}^n$ and in each $u_i^\perp$ gives $\sum_i 2|a_i| \operatorname{vol}_{n-1}(Z | u_i^\perp) = n \operatorname{vol}(Z)$, since each set of $n$ indices is counted $n$ times. Summing over $i$,
$$ \frac{n}{n + 1} \operatorname{vol}(L) \le \frac{n}{2(n + 1)} \operatorname{vol}(L)^2 \frac{(n - 1)!}{4^{n-1}} \cdot \frac{n}{2} \operatorname{vol}(Z) , \qquad \text{so} \qquad \operatorname{vol}(Z) \operatorname{vol}(L) \ge \frac{4^n}{n!} . $$

Let $Z$ be a zonoid with centre $0$ and $rB \subseteq Z$, and let zonotopes $Z_j$ tend to $Z$. As above their centres tend to $0$, so we may take $Z_j = -Z_j$. Let $\delta_j = d_H(Z_j, Z)$. Then by @eq:cbod-metric $h_{Z_j} \ge h_Z - \delta_j \ge (1 - \delta_j/r) h_Z$ on unit vectors, so $Z_j \supseteq (1 - \delta_j/r) Z$ and $Z_j^\circ \subseteq (1 - \delta_j/r)^{-1} Z^\circ$. With @prop:cbod-volume,
$$ \frac{4^n}{n!} \le \operatorname{vol}(Z_j) \operatorname{vol}(Z_j^\circ) \le \operatorname{vol}(Z_j) (1 - \delta_j/r)^{-n} \operatorname{vol}(Z^\circ) \to \operatorname{vol}(Z) \operatorname{vol}(Z^\circ) . $$
:::

For the hexagon $Z = [-a_1, a_1] + [-a_2, a_2] + [-a_3, a_3]$ with $a_1 = (\frac12, 0)$, $a_2 = (0, \frac12)$ and $a_3 = (\frac12, \frac12)$, the volume formula of the proof gives $\operatorname{vol}(Z) = \frac12 \cdot 2 + \frac12 \cdot 2 + \frac{\sqrt2}{2} \cdot \sqrt2 = 3$. Its polar also has area $3$, and the product $9$ lies between $8$ and $\pi^2$. The limit keeps the inequality, but not the cases of equality.

::: check chk:plbd-cases

1. Compute both sides of @eq:plbd-vertex at $t = 0$ for the regular hexagon with the vertices $(\cos(k\pi/3), \sin(k\pi/3))$ and $v = (1, 0)$.
2. Why must the open triangle $a v b$ miss $0$ in @lem:plbd-vertex?
3. For which functions $f$ is @lem:plbd-moment an equality?
:::
