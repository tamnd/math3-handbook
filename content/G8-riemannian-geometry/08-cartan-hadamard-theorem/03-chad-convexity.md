---
title: Convexity
---

::: definition def:chad-hadamard-manifold (Hadamard manifold)
A **Hadamard manifold** is a complete, connected and simply connected Riemannian manifold with $K \le 0$.
:::

In this chapter $H$ is a Hadamard manifold of dimension $n \ge 1$. Examples are $\mathbb{R}^n$, $\mathbb{H}^n$, their products (@exr:chad-product), and the universal cover of each complete connected $M$ with $K \le 0$. By @thm:chad-cartan-hadamard each two points have exactly one geodesic $[0, 1] \to H$ between them, and $d(p, \exp_p v) = |v|$. We call it *the geodesic from $x$ to $y$*. For $x = y$ it is constant. The map $(x, v) \mapsto (x, \exp_x v)$ from $TH$ to $H \times H$ is bijective, and its derivative is invertible. So $\exp_x^{-1}(y)$ depends smoothly on $x$ and $y$.

::: definition def:chad-convex-function (Convex sets and functions)
A subset $C \subseteq H$ is convex if it contains the geodesic between each two of its points. A function $f \colon C \to \mathbb{R}$ on a convex set is a **geodesically convex function** if $f \circ c \colon [0, 1] \to \mathbb{R}$ is convex for each geodesic $c \colon [0, 1] \to C$.
:::

Each geodesic of $H$ is shortest, so there is no choice of geodesics here. On $H = \mathbb{R}^n$ these are the usual notions. A smooth function on $H$ is geodesically convex exactly if $\operatorname{Hess} f \ge 0$, since $(f \circ c)'' = \operatorname{Hess} f(c', c')$.

::: proposition prop:chad-convex (The distance is convex)
1. For $p \in H$ the function $f = \frac{1}{2} d(p, \cdot)^2$ is smooth, and $\operatorname{Hess} f(w, w) \ge |w|^2$ for each tangent vector $w$.
2. Let $c_0, c_1 \colon I \to H$ be geodesics on an interval, each with constant speed. Then $s \mapsto d(c_0(s), c_1(s))$ is convex.
3. The function $d(p, \cdot)$ is geodesically convex, and closed balls are convex.
:::

*Plan:* put the geodesic from $c_0(s)$ to $c_1(s)$ into one map $F(s, t)$, and take the derivative of its energy twice. The curvature enters with one sign.

::: proof
Let $F(s, t) = \exp_{c_0(s)}(t \exp_{c_0(s)}^{-1} c_1(s))$ for $t \in [0, 1]$, let $T = \partial_t F$ and $J = \partial_s F$, and write $J' = D_t J$. The curves $F(s, \cdot)$ are geodesics, so $D_t T = 0$, and $J$ is a Jacobi field along each. Let $D(s) = d(c_0(s), c_1(s)) = |T|$ and $E = \frac{1}{2} D^2$. By the first variation (@thm:rgeo-first-variation) $E' = \langle J, T \rangle |_{t=0}^{1}$. At $t = 0$ and $t = 1$ the field $J$ is the velocity of a geodesic, so $D_s J = 0$ there. With $D_s T = J'$ and the Jacobi equation we get
$$ E'' = \langle J, J' \rangle \Big|_{t=0}^{1} = \int_0^1 \big( |J'|^2 - \langle R(J, T)T, J \rangle \big) \, dt . $$ {#eq:chad-second}

For 1, let $c_0 = p$ be constant and $c_1$ a geodesic with $c_1'(0) = w$. Then $f(c_1(s)) = E(s)$, and $f$ is smooth. At $s = 0$ we have $J(0) = 0$ and $J(1) = w$, so $\operatorname{Hess} f(w, w) = E''(0) = \langle J(1), J'(1) \rangle$. If $c_1(0) = p$, then $J(t) = tw$, and the value is $|w|^2$. Otherwise $u = |J|$ is convex on $[0, 1]$ with $u(0) = 0$, by @prop:jac-nonpositive. For $w \ne 0$ this gives $u'(1) \ge u(1)$, so $\langle J, J' \rangle(1) = u(1) u'(1) \ge |w|^2$.

For 2, let $D(s) > 0$. Since $D_t T = 0$, we have $E' = \int_0^1 \langle J', T \rangle \, dt$. So $|E'| \le D \, (\int_0^1 |J'|^2 dt)^{1/2}$, and $D' = E'/D$ has $D'^2 \le \int_0^1 |J'|^2 dt$. From $E'' = D'^2 + D D''$ follows
$$ D D'' \ge - \int_0^1 \langle R(J, T)T, J \rangle \, dt \ge 0 . $$ {#eq:chad-distance}
So $D$ is convex on each interval on which it is positive. Suppose that $D > \ell$ at a point between $a$ and $b$, where $\ell$ is the linear function with the values of $D$ at $a$ and $b$. On the largest interval around this point with $D > \ell$ we have $D > \ell \ge 0$, so $D$ is convex there, and it equals $\ell$ at the ends. This gives $D \le \ell$, a contradiction.

For 3 take $c_0 = p$ constant. If $d(p, c(0)) \le r$ and $d(p, c(1)) \le r$, then $d(p, c(t)) \le r$ by convexity.
:::

::: example ex:chad-hessian (Where the bound is exact)
In $\mathbb{R}^n$ we have $\operatorname{Hess} f(w, w) = |w|^2$. In $\mathbb{H}^n$ let $\gamma$ be the unit speed geodesic from $p$ to a point at the distance $r$. For $w \perp \gamma'$ the Jacobi field has $|J|$ proportional to $\sinh(rt)$ on $[0, 1]$. So $\operatorname{Hess} f$ has the eigenvalue $1$ in the direction $\gamma'$, and $r \coth r \ge 1$ on its complement. On the unit sphere $\sin$ replaces $\sinh$, and the eigenvalue $r \cot r$ is less than $1$. For $r > \frac{\pi}{2}$ it is negative (@exr:chad-sphere-square).
:::

@fig:chad-convex shows statement 2 for two geodesics of $\mathbb{H}^2$.

::: figure fig:chad-convex {fig=g8-chad-convex width=1.0}
(a) Two geodesics $c_0$ and $c_1$ of $\mathbb{H}^2$ with unit speed and the segments between $c_0(s)$ and $c_1(s)$ for $s = -2, \dots, 2$. They start at the distance $1$. (b) The distance $d(c_0(s), c_1(s))$, solid, and the distance for the same start in the plane, dashed. Both functions are convex. At $s = 2$ the values are $1.333$ and $0.248$.
:::

## The cosine inequality

For three points $x, y, z$ the *triangle* consists of the three geodesics between them. The angle at $z$ is the angle of the initial vectors of the geodesics from $z$ to $x$ and to $y$, if $x, y \ne z$.

::: theorem thm:chad-cosine (Cosine inequality and angle sum)
Let $x, y, z \in H$ be three different points, $a = d(z, x)$, $b = d(z, y)$, $c = d(x, y)$, and let $\gamma$ be the angle at $z$.

1. $c^2 \ge a^2 + b^2 - 2ab \cos \gamma$.
2. The three angles are at most the angles of a triangle in the plane with the sides $a, b, c$. Their sum is at most $\pi$.
3. If the points do not lie on one geodesic, and there is equality in 1 or the sum is $\pi$, then the triangle bounds a flat triangle. In detail, let $\Delta$ be the triangle in the plane with the sides $a, b, c$. Then there is a map $\Phi \colon \Delta \to H$ with $d(\Phi(u), \Phi(v)) = |u - v|$ that takes the corners to $x, y, z$. It is an embedding, and its image is totally geodesic.
:::

The proof of 1 needs one inequality, which is @eq:chad-expand for points in place of vectors:
$$ |\exp_z^{-1}(x) - \exp_z^{-1}(y)| \le d(x, y) \qquad \text{for all } x, y, z \in H . $$ {#eq:chad-log}
In fact let $c$ be the geodesic from $x$ to $y$ and $u = \exp_z^{-1} \circ c$. By @eq:chad-expand $|u'| \le |c'|$, so $u$ is a curve of length at most $d(x, y)$.

::: proof
For 1, the vectors $v = \exp_z^{-1}(x)$ and $w = \exp_z^{-1}(y)$ have the lengths $a$ and $b$ and the angle $\gamma$. So @eq:chad-log is the claim, squared.

For 2, the sides satisfy the triangle inequalities, so there is a triangle in the plane with the sides $a, b, c$. Let $\bar{\gamma}$ be its angle between $a$ and $b$. Then $a^2 + b^2 - 2ab \cos \bar{\gamma} = c^2 \ge a^2 + b^2 - 2ab \cos \gamma$, so $\gamma \le \bar{\gamma}$. The same holds at $x$ and $y$, and $\bar{\alpha} + \bar{\beta} + \bar{\gamma} = \pi$.

For 3, a sum of $\pi$ gives $\gamma = \bar{\gamma}$, so there is equality in 1. The points $0, v, w$ do not lie on one line, because the points $x, y, z$ do not lie on one geodesic. Let $\Delta \subset T_zH$ be the triangle with the corners $0, v, w$. We show that $\Phi = \exp_z|_\Delta$ has the claimed properties.

*The third side.* Let $c$ be the geodesic from $x$ to $y$ and $u = \exp_z^{-1} \circ c$. The length of $u$ is at most $d(x, y) = |v - w|$. So $u$ runs along the segment from $v$ to $w$, and $|u'(s)| = |c'(s)|$ for each $s$. The speed is constant, so $u(s) = v + s(w - v)$.

*The other points.* Let $J(t) = \partial_s \exp_z(t u(s))$ for a fixed $s$. This is a Jacobi field along $t \mapsto \exp_z(tu(s))$ with $J(0) = 0$, $J'(0) = u'$ and $|J(1)| = |c'(s)| = |u'|$. The function $|J|$ is convex, so $|J(t)| \le t|J(1)| = t|u'|$, and $|J(t)| \ge t|u'|$ always holds. So $\exp_z$ keeps the length of the vector $tu'$ at the point $tu(s)$. By the lemma of Gauss (@thm:rgeo-gauss-lemma) it keeps the length of $u(s)$ there, and the inner product of $u(s)$ and $tu'$. These two vectors span the plane of $\Delta$. So $\exp_z$ keeps the lengths of all vectors tangent to $\Delta$.

*Distances.* The image of a segment of $\Delta$ has the length of the segment. So $d(\Phi(u_1), \Phi(u_2)) \le |u_1 - u_2|$, and @eq:chad-log gives the opposite inequality. Hence the image of a segment is a shortest curve with constant speed, and therefore a geodesic. So $\Phi$ is injective, and it takes the lines of $\Delta$ to geodesics of $H$. This says that the image is totally geodesic.
:::

If the points lie on one geodesic, the angles are $0$, $0$ and $\pi$, with the sum $\pi$ in each $H$. On the sphere the inequality is reversed: a triangle with three right angles has the sum $\frac{3\pi}{2}$.

::: example ex:chad-equilateral (Two triangles in the hyperbolic plane)
Section 8.9 gives $\cosh c = \cosh a \cosh b - \sinh a \sinh b \cos \gamma$ for $\mathbb{H}^2$. For $a = b = 1$ and $\gamma = 60°$ the third side is $c = 1.11633$, and in the plane it is $1$. The triangle with three sides $1$ has three angles of $52.643°$, with the sum $157.93°$.
:::

::: check chk:chad-convexity
1. Why does the proof of 2 of @prop:chad-convex need an extra argument for two geodesics that meet?
2. Give a complete manifold with $K = 0$ and a point $p$ for which $\frac{1}{2}d(p, \cdot)^2$ is not smooth.
3. In $\mathbb{H}^2$, can a triangle have the angles $90°$, $60°$ and $30°$?
:::
