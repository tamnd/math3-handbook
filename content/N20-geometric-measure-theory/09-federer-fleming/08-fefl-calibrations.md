---
title: Calibrations
---

@thm:fefl-plateau gives a minimizer but does not show it. Here we start from a given surface and prove that no other surface with the same boundary has less area. The proof needs one differential form, and it compares the surface with all competitors at once.

::: definition def:fefl-calibration (Calibration)
Let $1 \le m \le n$. A **calibration** is a closed smooth $m$-form $\phi$ on $\mathbb{R}^n$ whose comass is at most $1$ at each point. A current $T$ of dimension $m$ with compact support and finite mass is a **calibrated current** for $\phi$ if $T(\phi) = \mathbf{M}(T)$.
:::

Always $T(\phi) = \int \langle \phi, \vec{T} \rangle \, d\lVert T \rVert \le \mathbf{M}(T)$. So $T$ is calibrated if and only if $\langle \phi, \vec{T} \rangle = 1$ almost everywhere for $\lVert T \rVert$.

::: proposition prop:fefl-calibration (Calibrated currents have least mass) {lean="none: Mathlib has no currents and no comass"}
Let $T$ be a calibrated current for $\phi$, of dimension $m \ge 1$. Let $T'$ be a current with finite mass, compact support and $\partial T' = \partial T$. Then $\mathbf{M}(T) \le \mathbf{M}(T')$, with equality if and only if $T'$ is calibrated for $\phi$ too. In particular a calibrated integral current is mass-minimizing.
:::

::: proof
By @cor:curr-cone the cycle $T' - T$ is the boundary of a current $R$ with compact support. Since $d\phi = 0$, we have $(T' - T)(\phi) = R(d\phi) = 0$. So
$$ \mathbf{M}(T) = T(\phi) = T'(\phi) \le \mathbf{M}(T') , $$ {#eq:fefl-calibration}
and the last two numbers are equal if and only if $T'$ is calibrated.
:::

In @fig:fefl-calibration a flat disc is compared with a dome over it.

::: figure fig:fefl-calibration {fig=n20-fefl-calibration width=0.95}
A flat disc and a dome with the same boundary, seen from the side, and the constant field of a calibration. (a) The field is the unit normal of the disc, so the flux through it is the area. (b) The same flux goes through the dome, but the field is not normal to it everywhere. So the area of the dome is larger.
:::

::: example ex:fefl-disc (Flat pieces and minimal graphs)
Let $T = [\![D]\!]$ for the unit disc $D$ in the plane $x_3 = 0$ of $\mathbb{R}^3$. The constant form $\phi = dx^1 \wedge dx^2$ is a calibration, and $T(\phi) = \pi$. So the disc is mass-minimizing. If $T'$ is another current of least mass, then $\vec{T'} = e_1 \wedge e_2$ almost everywhere, and a dome does not have this property.

For $m = n - 1$ a form is a vector field: $\phi = \sum_i (-1)^{i-1} X_i \, dx^1 \wedge \dots \widehat{dx^i} \dots \wedge dx^n$, with $d\phi = \operatorname{div} X \, dx^1 \wedge \dots \wedge dx^n$. By part 3 of @prop:curr-comass-rules its comass is $|X|$. So a calibration of a hypersurface is a field without divergence, of length at most $1$, that is the unit normal on the surface. For the graph of a smooth function $v$ the vertical translates of the unit normal give the field
$$ X(x, t) = \frac{(-\nabla v(x), 1)}{\sqrt{1 + |\nabla v(x)|^2}} , \qquad \operatorname{div} X = - \operatorname{div} \frac{\nabla v}{\sqrt{1 + |\nabla v|^2}} . $$
It has no divergence if and only if $v$ solves the minimal surface equation. If $v$ is a solution on $\mathbb{R}^{n-1}$, each bounded piece of its graph with finite boundary mass is mass-minimizing.
:::

By @eq:fefl-calibration a calibrated current has least mass even among currents with real multiplicities. So an integral current that is best among integral currents only has no calibration.

## Complex surfaces

Let $\mathbb{C}^k = \mathbb{R}^{2k}$ with the coordinates $z_j = x_j + i y_j$, in the order $(x_1, y_1, \dots, x_k, y_k)$. Let $Jv = iv$, and let
$$ \Omega = \sum_{j=1}^k dx^j \wedge dy^j , \qquad \Omega(v, w) = \langle Jv, w \rangle . $$ {#eq:fefl-kaehler}
A complex subspace $V$ of complex dimension $p$ has the *natural orientation* given by $u_1, Ju_1, \dots, u_p, Ju_p$ for a unitary basis $u_1, \dots, u_p$.

::: theorem thm:fefl-wirtinger (Wirtinger's inequality for forms) {lean="none: Mathlib has the exterior powers of a module but no comass"}
Let $1 \le p \le k$. For orthonormal vectors $v_1, \dots, v_{2p} \in \mathbb{C}^k$
$$ \Big| \Big\langle \frac{\Omega^p}{p!} , \, v_1 \wedge \dots \wedge v_{2p} \Big\rangle \Big| \le 1 . $$ {#eq:fefl-wirtinger}
The value is $1$ if and only if the vectors span a complex subspace and have its natural orientation. So $\frac{1}{p!} \Omega^p$ is a calibration.
:::

This is **Wirtinger's inequality for forms**.

::: proof
Let $V$ be the span of the vectors, and let $P$ be the orthogonal projection to $V$. The map $A = PJ$ on $V$ satisfies $\langle Av, w \rangle = \Omega(v, w) = -\langle v, Aw \rangle$. So $A$ is skew and in particular normal. We use the normal form of @cor:spec-real-normal-form. The real eigenvalues of $A$ are $0$, and each block of order $2$ has the eigenvalues $\pm ib$. Since $\dim V$ is even, the number of zeros is even, and we take them in pairs. So $V$ has an orthonormal basis $e_1, f_1, \dots, e_p, f_p$ with $Ae_j = \lambda_j f_j$, $Af_j = -\lambda_j e_j$ and $\lambda_j \ge 0$. In the dual basis
$$ \Omega|_V = \sum_{j=1}^p \lambda_j \, e_j^* \wedge f_j^* , \qquad \frac{1}{p!} \Omega^p \big|_V = \lambda_1 \cdots \lambda_p \; e_1^* \wedge f_1^* \wedge \dots \wedge e_p^* \wedge f_p^* , $$
because $2$-forms commute and the square of $e_j^* \wedge f_j^*$ is $0$. The value in @eq:fefl-wirtinger is $\pm \lambda_1 \cdots \lambda_p$, with the sign $+$ if $v_1, \dots, v_{2p}$ has the orientation of the new basis. By the inequality of Cauchy and Schwarz $\lambda_j = \langle Je_j, f_j \rangle \le |Je_j| \, |f_j| = 1$. This proves @eq:fefl-wirtinger.

If the value is $1$, then the sign is $+$ and each $\lambda_j = 1$. Equality in the inequality of Cauchy and Schwarz gives $f_j = Je_j$. So $V$ is a complex subspace, and the $e_j$ form a unitary basis of it. Conversely, for a complex subspace $V$ we have $A = J$ on $V$, and a basis $u_1, Ju_1, \dots$ gives $\lambda_j = 1$. The form $\Omega$ has constant coefficients, so it is closed.
:::

::: corollary cor:fefl-complex (Complex surfaces have least mass) {lean="none: Mathlib has no currents"}
Let $T$ be an integral current of dimension $2p$ in $\mathbb{C}^k$ with compact support. Suppose that at $\lVert T \rVert$-almost every point $\vec{T}$ is the natural orientation of a complex subspace. Then $T$ is mass-minimizing.
:::

This applies to every bounded piece of a complex submanifold with finite boundary mass. Singular points do no harm if they form a null set and $T$ is still an integral current with the same boundary.

::: example ex:fefl-cusp (A singular surface of least area)
Let $f(t) = (t^2, t^3)$ for $t \in \mathbb{C}$, and let $T = f_\# [\![ \{|t| \le \sigma\} ]\!]$ in $\mathbb{C}^2$. The image lies on the curve $w^2 = z^3$, see @fig:fefl-cusp. The map is injective, because $t = \frac wz$ for $z \ne 0$. For $t \ne 0$ its differential is complex linear with the image $\mathbb{C} \cdot (2t, 3t^2)$. So $T$ is integral with multiplicity $1$, and by @cor:fefl-complex it is mass-minimizing.

The Jacobian of $f$ is $|f'(t)|^2 = 4|t|^2 + 9|t|^4$. With $s = \sigma^2$ the area is
$$ \mathbf{M}(T) = 2\pi \int_0^\sigma (4 \rho^2 + 9 \rho^4) \, \rho \, d\rho = \pi \, (2 s^2 + 3 s^3) . $$ {#eq:fefl-cusp-area}
Since $|f(t)|^2 = |t|^4 + |t|^6$, the part in the ball of radius $r$ belongs to $s^2 + s^3 = r^2$. For $r = 1$ this gives $s = 0.7549$ and the area $\pi (2 + s^3) = 7.635$. For $r \to 0$ we have $s \approx r$, and the area divided by $\pi r^2$ tends to $2$. For a $C^1$ surface through $0$ this limit is $1$. So the support of $T$ is not a $C^1$ surface near $0$, and yet no surface with the same boundary has less area.
:::

::: figure fig:fefl-cusp {fig=n20-fefl-cusp width=0.95}
The surface $w^2 = z^3$ near $0$. (a) The two real parts of $w$ over the circle $|z| = r$, against the angle of $z$. One curve closes only after two turns. (b) The area in the ball of radius $r$, divided by $\pi r^2$. For $r \to 0$ it tends to $2$.
:::

How bad can the singular points be? Let $T$ be mass-minimizing of dimension $m \ge 2$ in $\mathbb{R}^n$ with $n - m \ge 2$. Almgren proved that the points of $\operatorname{supp} T \setminus \operatorname{supp} \partial T$ near which the support is no smooth surface form a set of dimension at most $m - 2$ [@almgren2000]. De Lellis and Spadaro gave a shorter proof [@delellisspadaro2014; @delellisspadaro2016; @delellisspadaro2016a]. We only state this theorem. @ex:fefl-cusp shows that the number $m - 2$ cannot be improved for $m = 2$.

::: check chk:fefl-calibrations
1. Is $\phi = 2 \, dx^1 \wedge dx^2$ a calibration on $\mathbb{R}^3$? Is $\phi = \cos(x_1) \, dx^1 \wedge dx^2$ one?
2. Let $T = [\![D]\!] - [\![D']\!]$ with two disjoint discs in the plane $x_3 = 0$. Is $T$ calibrated for $dx^1 \wedge dx^2$? Is it mass-minimizing?
3. Compute $\langle \Omega, v \wedge w \rangle$ in $\mathbb{C}^2$ for $v = \partial_{x_1}$ and $w = \cos \alpha \, \partial_{y_1} + \sin \alpha \, \partial_{x_2}$.
:::
