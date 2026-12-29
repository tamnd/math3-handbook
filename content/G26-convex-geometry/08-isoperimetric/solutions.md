---
title: Solutions
---

::: solution exr:isym-boxes
A rectangle with the sides $a, b > 0$ and $2a + 2b = L$ has $ab \le (\frac{a + b}{2})^2 = \frac{L^2}{16}$, since $(a + b)^2 - 4ab = (a - b)^2 \ge 0$. Equality holds only for $a = b$. A box with the edges $a, b, c > 0$ has $S = 2(ab + bc + ca)$ and $V^2 = (ab)(bc)(ca)$. The inequality of the arithmetic and the geometric mean for the three numbers $ab$, $bc$, $ca$ gives $V^{2/3} \le \frac{S}{6}$, so $V \le (S/6)^{3/2}$. Equality needs $ab = bc = ca$, that is, $a = b = c$.
:::

::: solution exr:isym-cylinder
Put $h = sr$ with $s > 0$. Then $S = 2\pi r^2 (1 + s)$ and $V = \pi r^3 s$, so
$$ q(s) = \frac{S^3}{36\pi V^2} = \frac{8\pi^3 r^6 (1 + s)^3}{36\pi^3 r^6 s^2} = \frac{2(1 + s)^3}{9 s^2} . $$
The quotient does not depend on $r$, and $q(s) \to \infty$ for $s \to 0$ and for $s \to \infty$. The derivative of $\log q$ is $\frac{3}{1 + s} - \frac{2}{s}$, which is $0$ only for $s = 2$. So the minimum is $q(2) = \frac{2 \cdot 27}{36} = 1.5$, at $h = 2r$.
:::

::: solution exr:isym-corner
Since $f$ is concave and nonincreasing, $g(x) = f(|x|)$ is concave on $[-a, a]$, so $M = \{(x, y) : |x| \le a, \ |y| \le g(x)\}$ is a convex body. The boundary of $M$ consists of four mirror images of the rope, which meet in finitely many points. By part 3 of @prop:isym-surface-area with $c_1 = 1$, $S(M) = 4\ell$, and $M$ has the area $4A$. @thm:isym-isoperimetric gives $16\ell^2 \ge 16\pi A$, so $A \le \ell^2/\pi$. Equality holds only if $M$ is a disc. Its centre is $0$, since $M$ is symmetric in both axes, so $K$ is a quarter disc. A quarter disc of radius $\varrho$ has $\ell = \frac{\pi \varrho}{2}$ and $A = \frac{\pi \varrho^2}{4} = \frac{\ell^2}{\pi}$.
:::

::: solution exr:isym-parallel
The support function of $K + tB$ is $h_K + t$, so $w(K + tB) = w(K) + 2t$. By @eq:cbod-perimeter the perimeter is $\pi w(K) + 2\pi t = L + 2\pi t$. By @thm:mixv-steiner with $n = 2$ the area is $A + 2V(K, B) t + \pi t^2$, and $2V(K, B) = S(K) = L$. Then
$$ (L + 2\pi t)^2 - 4\pi (A + Lt + \pi t^2) = L^2 + 4\pi L t + 4\pi^2 t^2 - 4\pi A - 4\pi L t - 4\pi^2 t^2 = L^2 - 4\pi A . $$
:::

::: solution exr:isym-two-ropes
Let the pieces have the lengths $a > 0$ and $b > 0$ with $a + b = \ell$. By @thm:isym-isoperimetric the two convex fields have the areas at most $\frac{a^2}{4\pi}$ and $\frac{b^2}{4\pi}$. The sum is at most $\frac{a^2 + b^2}{4\pi} = \frac{\ell^2 - 2ab}{4\pi} < \frac{\ell^2}{4\pi}$.
:::

::: solution exr:isym-polygons
Let the regular $m$-gon have the circumradius $1$. It consists of $m$ isosceles triangles with the apex angle $\frac{2\pi}{m}$. So $L = 2m \sin\frac{\pi}{m}$ and $A = \frac{m}{2} \sin\frac{2\pi}{m} = m \sin\frac{\pi}{m} \cos\frac{\pi}{m}$, and
$$ \frac{L^2}{4\pi A} = \frac{4m^2 \sin^2(\pi/m)}{4\pi m \sin(\pi/m) \cos(\pi/m)} = \frac{m \tan(\pi/m)}{\pi} . $$
The function `PolygonQuotient` of the program in @sec:isym-steiner gives $1.6540$, $1.2732$, $1.1563$, $1.1027$, $1.0730$ and $1.0548$ for $m = 3, \dots, 8$. Let $g(x) = \frac{\tan x}{x}$ on $(0, \frac{\pi}{2})$. Then $x^2 g'(x) = \frac{x}{\cos^2 x} - \tan x = \frac{2x - \sin 2x}{2\cos^2 x} > 0$, so $g$ increases. The quotient is $g(\frac{\pi}{m})$, and $\frac{\pi}{m}$ decreases in $m$, so the quotient decreases. Its limit is $\lim_{x \downarrow 0} g(x) = 1$.
:::

::: solution exr:isym-ellipse
An orthogonal map $g$ maps the lines parallel to $u$ onto the lines parallel to $gu$, keeps lengths and maps $u^\perp$ onto $(gu)^\perp$. So $\operatorname{St}_{gu}(gK) = g \operatorname{St}_u K$. With part 6 of @prop:isym-steiner we may let $u = e_2$ and let the ellipse be $E = \{(x, y) : \alpha x^2 + 2\beta xy + \gamma y^2 \le 1\}$ with $\alpha, \gamma > 0$ and $D = \alpha\gamma - \beta^2 > 0$. For a fixed $x$ the chord is the set of $y$ with $\gamma y^2 + 2\beta x y + \alpha x^2 - 1 \le 0$. Its ends are $y = (-\beta x \pm \sqrt{\gamma - D x^2})/\gamma$, so its length is $\frac{2}{\gamma} \sqrt{\gamma - D x^2}$ for $D x^2 \le \gamma$. Thus $(x, y) \in \operatorname{St}_{e_2} E$ if and only if $\gamma^2 y^2 \le \gamma - D x^2$, that is,
$$ \frac{D}{\gamma} x^2 + \gamma y^2 \le 1 . $$
This is an ellipse. Its matrix has the determinant $D$, as the matrix of $E$ has. By @thm:cvar-linear the set $\{v : v^{\mathsf T} M v \le 1\}$ has the area $\pi/\sqrt{\det M}$, so the areas agree.
:::

::: solution exr:isym-cauchy
By @eq:mixv-mean-shadow, $S(K) = \frac{1}{\kappa_{n-1}} \int_{S^{n-1}} |K | u^\perp|_{n-1} \, d\sigma(u)$. If $K \subseteq L$, then $K | u^\perp \subseteq L | u^\perp$ for each $u$, so the integrand for $K$ is at most the integrand for $L$. Hence $S(K) \le S(L)$.
:::

::: solution exr:isym-lean-rectangle
Mathlib has `four_mul_le_sq_add : 4 * a * b ≤ (a + b) ^ 2` for ordered commutative rings. Multiply by $4$ and use $(2a + 2b)^2 = 4(a + b)^2$:

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

theorem rect_isoperimetric (a b : ℝ) : 16 * (a * b) ≤ (2 * a + 2 * b) ^ 2 := by
  have h := four_mul_le_sq_add a b
  calc 16 * (a * b) = 4 * (4 * a * b) := by ring
    _ ≤ 4 * (a + b) ^ 2 := by linarith
    _ = (2 * a + 2 * b) ^ 2 := by ring
```

We checked this proof with Lean and the pinned Mathlib on our test machine. Lean accepted it with no errors and no warnings.
:::

::: solution exr:isym-triangle
Let the sides be $a, b, c$ and $s = \frac{L}{2}$. Heron's formula is $A^2 = s(s - a)(s - b)(s - c)$. The three numbers $s - a$, $s - b$, $s - c$ are positive and have the sum $s$. By the inequality of the arithmetic and the geometric mean their product is at most $(s/3)^3$, with equality only if $a = b = c$. So $A^2 \le \frac{s^4}{27}$ and $A \le \frac{s^2}{3\sqrt3} = \frac{L^2}{12\sqrt3}$.
:::

::: solution exr:isym-nonconvex
For $\theta \in [0, \pi)$ let $p_\theta(x) = \langle x, (\cos\theta, \sin\theta) \rangle$. A segment of length $a$ in the direction $\varphi$ has a projection of length $a |\cos(\theta - \varphi)|$, and $\int_0^\pi |\cos(\theta - \varphi)| \, d\theta = 2$. So
$$ 2 \sum_j |e_j| = \int_0^\pi \sum_j |p_\theta(e_j)| \, d\theta . $$
Fix $\theta$. The linear function $p_\theta$ takes its largest value on the compact set $A$ at a point of $\partial A$, since at an interior point it could still grow. The same holds for the smallest value. These two values are $h(\theta)$ and $-h(\theta + \pi)$ for the support function $h$ of $\operatorname{conv} A$. The closed path runs from a point with the smallest value to a point with the largest value and back. Each of the two parts has a projection of total length at least $h(\theta) + h(\theta + \pi)$. So $\sum_j |p_\theta(e_j)| \ge 2(h(\theta) + h(\theta + \pi))$, and
$$ \sum_j |e_j| \ge \int_0^\pi \big( h(\theta) + h(\theta + \pi) \big) \, d\theta = \int_0^{2\pi} h(\theta) \, d\theta = \operatorname{per}(\operatorname{conv} A) $$
by @eq:cbod-perimeter.
:::

::: solution exr:isym-urysohn-flat
If $K$ has no interior points, then $\operatorname{vol}(K) = 0$, and equality means $w(K) = 0$. The width $w_K(u)$ is continuous and at least $0$, so its mean is $0$ only if $w_K = 0$ on the sphere. For two points $x \ne y$ of $K$ and $u = (x - y)/|x - y|$ we have $w_K(u) \ge \langle x - y, u \rangle = |x - y| > 0$. So $w(K) = 0$ if and only if $K$ is a point.
:::

::: solution exr:isym-shadow
Let $K' = K | u^\perp$. The line over $x' \in K'$ meets $K$ in the interval from $a(x')$ to $b(x')$, and it meets $K + s[-u, u]$ in the interval from $a(x') - s$ to $b(x') + s$. By @prop:cvar-rotation and @thm:fub-tonelli, $\operatorname{vol}(K + s[-u, u]) = \operatorname{vol}(K) + 2s |K'|_{n-1}$. Since $K + s[-u, u] \subseteq K + sB$, part 2 of @prop:isym-surface-area gives
$$ S(K) = \lim_{s \downarrow 0} \frac{\operatorname{vol}(K + sB) - \operatorname{vol}(K)}{s} \ge 2 |K'|_{n-1} . $$
:::

::: solution exr:isym-quadrilateral
Let $\alpha$ be the angle between the sides $a$ and $b$, and $\gamma$ the angle between $c$ and $d$. The diagonal $p$ that cuts the quadrilateral into two triangles satisfies $p^2 = a^2 + b^2 - 2ab \cos\alpha = c^2 + d^2 - 2cd \cos\gamma$. So
$$ ab \cos\alpha - cd \cos\gamma = k , \qquad k = \tfrac12 (a^2 + b^2 - c^2 - d^2) , $$
and $2A = ab \sin\alpha + cd \sin\gamma$. Square both and add:
$$ 4A^2 + k^2 = a^2 b^2 + c^2 d^2 - 2abcd \cos(\alpha + \gamma) \le (ab + cd)^2 , $$
with equality if and only if $\alpha + \gamma = \pi$. Then
$$ 16A^2 \le 4(ab + cd)^2 - 4k^2 = \big( (c + d)^2 - (a - b)^2 \big) \big( (a + b)^2 - (c - d)^2 \big) , $$
and the right side is the product of the four factors. Two opposite angles have the sum $\pi$ exactly when the corners lie on a circle.
:::

::: solution exr:isym-hurwitz
(a) For continuous $f$ and $g$ with the period $2\pi$ let $\langle f, g \rangle = \frac{1}{2\pi} \int_0^{2\pi} f \bar g \, ds$ and $\lVert f \rVert^2 = \langle f, f \rangle$. The functions $e^{ins}$ are orthonormal, and $\hat f_n = \langle f, e^{ins} \rangle$. Let $f_N(s) = \sum_{|n| \le N} \hat f_n e^{ins}$. Then $f - f_N$ is orthogonal to $e^{ins}$ for $|n| \le N$. So each trigonometric polynomial $P$ of degree at most $N$ has
$$ \lVert f - P \rVert^2 = \lVert f - f_N \rVert^2 + \lVert f_N - P \rVert^2 \ge \lVert f - f_N \rVert^2 = \lVert f \rVert^2 - \sum_{|n| \le N} |\hat f_n|^2 . $$
Let $\varepsilon > 0$. By @cor:sw-trigonometric some trigonometric polynomial $P$ has $|f - P| < \varepsilon$ everywhere. If $N$ is at least its degree, the right side is less than $\varepsilon^2$, and it is at least $0$. This proves the identity.

Two consequences follow. If all $\hat f_n$ are $0$, then $\lVert f \rVert = 0$, and $f = 0$ since $f$ is continuous. Also $\langle f, g \rangle = \frac14 \sum_{k=0}^{3} i^k \lVert f + i^k g \rVert^2$, and in the same way $a \bar b = \frac14 \sum_{k=0}^{3} i^k |a + i^k b|^2$ for complex numbers. So the identity for the four functions $f + i^k g$ gives $\langle f, g \rangle = \sum_n \hat f_n \overline{\hat g_n}$.

(b) Integration by parts over a period shows that $z'$ has the coefficients $in \hat z_n$. By (a),
$$ 1 = \frac{1}{2\pi} \int_0^{2\pi} |z'|^2 \, ds = \sum_n n^2 |\hat z_n|^2 . $$
Next $z' \bar z = (x x' + y y') + i(x y' - y x')$, and integration by parts gives $\int_0^{2\pi} y x' \, ds = -\int_0^{2\pi} x y' \, ds$. So the imaginary part of $\langle z', z \rangle$ is $\frac{F}{\pi}$. By (a), $\langle z', z \rangle = i \sum_n n |\hat z_n|^2$. So $F = \pi \sum_n n |\hat z_n|^2$, and
$$ \pi - F = \pi \sum_n (n^2 - n) |\hat z_n|^2 \ge 0 , $$
since $n^2 - n \ge 0$ for each integer $n$, with equality only for $n = 0$ and $n = 1$. If $F = \pi$, then $\hat z_n = 0$ for $n \ne 0, 1$. The function $z(s) - \hat z_0 - \hat z_1 e^{is}$ has only the coefficients $0$, so it is $0$ by (a). Also $|\hat z_1|^2 = 1$, so $\hat z_1 = e^{i s_0}$. Conversely, $z(s) = c + e^{i(s + s_0)}$ has $\hat z_1 = e^{i s_0}$ and $\hat z_n = 0$ for $n \ne 0, 1$, so $F = \pi$.

(c) The body $K$ lies between the graphs of a convex function $g_1$ and a concave function $g_2$ on an interval $[a, b]$ of the $x$-axis. These functions are continuous on $(a, b)$, as each convex or concave function is. At the end point $a$, convexity gives $g_1(x) \le g_1(a) + \frac{x - a}{b - a} (g_1(b) - g_1(a))$, so $\limsup_{x \downarrow a} g_1(x) \le g_1(a)$. If $x_k \downarrow a$ and $g_1(x_k) \to c$, then $(a, c) \in K$ since $K$ is closed, so $g_1(a) \le c$. So $g_1$ is continuous at $a$. The other end point and $g_2$ are the same. The same holds for the $y$-axis, and $\partial K$ is the closed $C^1$ curve $\gamma$, so $K$ is an elementary region (@def:elementary-region). Replace $\gamma(t)$ by $\gamma(-t)$ if necessary, so that $\gamma$ runs counterclockwise.

First, $\ell \le L$. Let $0 = t_0 < t_1 < \dots < t_m = \ell$ and $C_i = \gamma([t_{i-1}, t_i])$. We claim that $\mathcal{H}^1(C_i) \ge |\gamma(t_i) - \gamma(t_{i-1})|$. If the two points are equal, this is clear. If not, the orthogonal projection onto the line through them has the Lipschitz constant $1$. It maps the connected set $C_i$ onto a connected subset of the line that contains the two points, so this subset contains the segment between them. Now @prop:haus-lipschitz and @lem:isym-hyperplane with $c_1 = 1$ give the claim. The sets $C_i$ are compact, their union is $\partial K$, and two of them meet in finitely many points, since $\gamma$ is one to one on $[0, \ell)$. Points have the measure $0$, and $\mathcal{H}^1$ is a measure on the Borel sets (@thm:haus-properties). So part 3 of @prop:isym-surface-area gives
$$ \sum_{i=1}^m |\gamma(t_i) - \gamma(t_{i-1})| \le \sum_{i=1}^m \mathcal{H}^1(C_i) = \mathcal{H}^1(\partial K) = S(K) = L . $$
By @def:arc-length and @thm:arc-length-integral, the supremum of the left side over all partitions is $\int_0^\ell |\gamma'| \, dt = \ell$. So $\ell \le L$.

Write $\gamma = (x, y)$. Since $\gamma$ runs once around $\partial K$, @thm:green-elementary for the field $(0, x)$ gives $A = \int_0^\ell x y' \, dt$. The function $z(s) = \frac{2\pi}{\ell} \gamma(\frac{\ell s}{2\pi})$, with values in $\mathbb{C} = \mathbb{R}^2$, has the period $2\pi$ and $|z'| = 1$, and its number $F$ is $(\frac{2\pi}{\ell})^2 A$. By (b), $(\frac{2\pi}{\ell})^2 A \le \pi$, that is, $4\pi A \le \ell^2 \le L^2$. The proof with Fourier series is due to Hurwitz [@hurwitz1902, pp. 392-394].
:::

::: solution exr:isym-bonnesen-r
By @eq:isym-bonnesen-quadratic, $\pi r^2 - L r + A \le 0$. Multiply by $4\pi$: $4\pi A \le 4\pi L r - 4\pi^2 r^2$, so $L^2 - 4\pi A \ge L^2 - 4\pi L r + 4\pi^2 r^2 = (L - 2\pi r)^2$. The same step with $R$ gives the second bound. The proof of @thm:isym-bonnesen gives the quadratic for polygons, and the limit of its step 5 gives it for all convex bodies with interior points. A segment of length $a$ has $r = 0$, $R = \frac{a}{2}$, $L = 2a$ and $A = 0$, so the quadratic is $t(\pi t - 2a)$, which is at most $0$ for $t = r$ and $t = R$. For a point all terms are $0$. Now $(L - 2\pi r) + (2\pi R - L) = 2\pi (R - r)$, so one of the two numbers has an absolute value of at least $\pi(R - r)$. Its square is at most $L^2 - 4\pi A$, and this is @eq:isym-bonnesen. For the unit square, $(4 - \pi)^2 = 0.7369$, $(\pi\sqrt2 - 4)^2 = 0.1961$ and $\pi^2 (R - r)^2 = 0.4233$. The first bound is the best.
:::

::: solution exr:isym-tetrahedra
(a) Let $P = \{x : \langle x, u_i \rangle \le h_i, \ i = 1, \dots, 4\}$ by part 1 of @thm:pltp-facets. The cone $\{z : \langle z, u_i \rangle \le 0 \text{ for all } i\}$ is $\{0\}$: a vector $z \ne 0$ in it would give $P + sz \subseteq P$ for all $s \ge 0$. By @prop:mixv-closed, $\sum_i \lambda_i u_i = 0$ with $\lambda_i = |F(P, u_i)|_2 > 0$. If three of the $u_i$, say $u_1, u_2, u_3$, were dependent, a vector $d \ne 0$ would be orthogonal to them, and then to $u_4$ by the balance. Then $d$ lies in the cone, which is false. So the dependences of $u_1, \dots, u_4$ are the multiples of $\lambda$. We look for $c$ and $\varrho$ with $\langle c, u_i \rangle + \varrho = h_i$ for all $i$. This is a linear system of four equations with the rows $(u_i, 1)$. A dependence $\sum_i \mu_i (u_i, 1) = 0$ has $\mu = t\lambda$ and $t \sum_i \lambda_i = 0$, so $t = 0$. So the system has a solution. Then $P = \{x : \langle x - c, u_i \rangle \le \varrho\}$. If $\varrho \le 0$, each $x \in P$ has $x - c$ in the cone, so $P = \{c\}$, which is false. So $P = c + \varrho Q$ with the set $Q$ of @thm:isym-lindelof, which depends only on the normals. All such tetrahedra are homothetic, and by part 5 of @prop:isym-surface-area they have the same $S^3/V^2$. The regular tetrahedron with edge $a$ has $S = \sqrt3 a^2$ and $V = a^3/(6\sqrt2)$, so $S^3/V^2 = 3\sqrt3 \cdot 72 = 216\sqrt3$.

(b) A parallelepiped is $P = \{x : \alpha_i \le \langle x, u_i \rangle \le \beta_i, \ i = 1, 2, 3\}$ with linearly independent unit vectors $u_i$, and its facet normals are $\pm u_1, \pm u_2, \pm u_3$. Let $U$ be the matrix with the rows $u_i$. Then $Q = U^{-1}[-1, 1]^3$ has the volume $8/|\det U|$ by @thm:cvar-linear. Also $|\det U| = |\langle u_1, u_2 \times u_3 \rangle| \le |u_2 \times u_3| \le 1$. @eq:isym-lindelof gives $S^3 \ge 27 \operatorname{vol}(Q) V^2 \ge 216 V^2$. Equality needs $|\det U| = 1$, so $u_2 \perp u_3$ and $u_1$ is parallel to $u_2 \times u_3$, and $Q$ is a cube. It also needs $P = \lambda Q + x$, so $P$ is a cube.
:::

::: solution exr:isym-honeycomb
(a) By @exr:isym-polygons, $L^2 = 4\pi A \cdot \frac{m \tan(\pi/m)}{\pi} = 4m \tan(\pi/m)$ for $A = 1$. So $L = 2\sqrt{m \tan(\pi/m)}$, and it decreases in $m$ by that exercise.

(b) Each edge belongs to two cells, so the length per cell is $\frac{L}{2} = \sqrt{m \tan(\pi/m)}$. This gives $\sqrt{3\sqrt3} = 2.2795$ for triangles, $2$ for squares and $\sqrt{2\sqrt3} = 12^{1/4} = 1.8612$ for hexagons.

(c) Let $P$ be a convex $m$-gon of area $1$ with the outer normals $u_1, \dots, u_m$ in the order around the circle. Put $u_{m+1} = u_1$, and let $\theta_i$ be the angle from $u_i$ to $u_{i+1}$. Then $\sum_i \theta_i = 2\pi$, and $0 < \theta_i < \pi$: otherwise all normals lie in a closed half-plane, and a vector $d \ne 0$ has $\langle d, u_i \rangle \le 0$ for all $i$, so that $P$ is unbounded. The polygon $Q$ of @thm:isym-lindelof touches the unit circle at the points $u_i$. The corner of $Q$ between the edges $i$ and $i + 1$, the point $0$ and the points $u_i$ and $u_{i+1}$ form a kite of area $\tan(\theta_i/2)$. So $\operatorname{area}(Q) = \sum_i \tan(\theta_i/2)$. The function $\tan$ is strictly convex on $[0, \frac{\pi}{2})$, since $\tan'' = 2\tan \cdot (1 + \tan^2) > 0$ there. By Jensen's inequality, $\operatorname{area}(Q) \ge m \tan(\pi/m)$, with equality only if all $\theta_i = \frac{2\pi}{m}$. With $n = 2$, @eq:isym-lindelof gives $L^2 \ge 4 \operatorname{area}(Q) \ge 4m \tan(\pi/m)$, the square of the perimeter in (a). Equality needs equal angles and $P = \lambda Q + x$, so $P$ is regular.

(d) Theorem 1-A of [@hales2001] is about the bounded components of the complement of a locally finite graph of smooth curves, all of unit area. These cells need not be convex, their edges may be curved, and their numbers of edges vary. It compares the perimeter with the area inside large discs through a limit superior. Parts (a) to (c) treat one convex polygon at a time and say nothing about curved or nonconvex cells. Hales writes that L. Fejes Tóth proved the honeycomb conjecture in 1943 for convex cells. Hales proves the general case through a hexagonal isoperimetric inequality for closed curves, his Theorem 4.
:::

::: answer chk:isym-opening

1. The area $a(\frac12 - a)$ is largest at $a = \frac14$, where it is $\frac{1}{16} = 0.0625$.
2. The cube with edge $1$ has the inscribed ball of radius $\frac12$, so the quotient is $1 / (\frac{4\pi}{3} \cdot \frac18) = \frac{6}{\pi} = 1.9099$.
3. The side $1$ and the height $\frac{\sqrt3}{2}$ give $A = \frac{\sqrt3}{4}$ and $L = 3$, so $\frac{L^2}{4\pi A} = \frac{9}{\pi\sqrt3} = \frac{3\sqrt3}{\pi} = 1.6540$.
:::

::: answer chk:isym-surface

1. In $\mathbb{R}^2$ the segment has the dimension $n - 1 = 1$, so $S = 2 \cdot 1 = 2$. In $\mathbb{R}^3$ its dimension is at most $n - 2$, so $S = 0$.
2. Sort the points of $K + sB$ by their nearest point in $K$. The inside of the square gives the slab $1 \times 2s$, the four edges give four half cylinders of radius $s$ and length $1$, and the four corners give four quarters of $sB$. So $\operatorname{vol}(K + sB) = 2s + 2\pi s^2 + \frac{4\pi}{3} s^3$, and $S(K) = 2$.
3. A polytope without interior points lies in a hyperplane, and each of its points is a boundary point. Then $\mathcal{H}^{n-1}(\partial P) = c_{n-1} |P|_{n-1}$, while $S(P) = 2|P|_{n-1}$ counts both sides.
:::

::: answer chk:isym-theorem

1. For $n = 2$, $S(K) = L$ and $\kappa_2 = \pi$, so @eq:isym-isoperimetric reads $L^2 \ge 4\pi A$. The rectangle has $36 \ge 8\pi = 25.13$.
2. $\delta = 3.3080^{1/3} - 1 = 0.4900$.
3. A segment of length $a > 0$ has $S = 2a > 0$ and $\operatorname{vol} = 0$, so it gives no equality. Only the points give equality.
:::

::: answer chk:isym-steiner

1. All vertical chords of $Q$ have the length $1$, so $\operatorname{St}_{e_2} Q = [0, 1] \times [-\frac12, \frac12]$.
2. It is needed for the claim that the chord over $x'$ lies in the interval from $-\tau$ to $\tau$. Without it a long chord could lie away from the middle, and $x$ need not be in $A$.
3. The square $[-1, 1]^2$ with $u = e_2$. Each body that is symmetric in $u^\perp$ has $\operatorname{St}_u K = K$.
:::

::: answer chk:isym-width

1. The hexagon consists of six equilateral triangles with side $\frac12$, so its area is $6 \cdot \frac{\sqrt3}{4} \cdot \frac14 = \frac{3\sqrt3}{8}$.
2. The Reuleaux triangle has the width $1$ in each direction, so $w = 1 = \operatorname{diam}$, and both bounds are $\frac{\pi}{4} = 0.7854 \ge 0.7048$.
3. Only in the case of equality, through $\frac12 K + \frac12 K = K$ and @thm:brmk-equality. The bound $\operatorname{vol}(K) \le \operatorname{vol}(M)$ holds for each compact set.
:::

::: answer chk:isym-bonnesen

1. $L^2 - 4\pi A = 9 - \pi\sqrt3 = 3.5586$ and $R - r = \frac{1}{2\sqrt3}$, so $\pi^2 (R - r)^2 = \frac{\pi^2}{12} = 0.8225$.
2. It makes $N_{\partial P}(x)$ finite, puts each meeting point in the relative interior of an edge, and makes the circle cross the line of the edge there. Without this, a circle could touch $\partial P$ in one point and stay inside $P$.
3. For $R = r$. The proof of the case of equality above shows that then $K$ is a disc or a point.
:::

::: answer chk:isym-lindelof

1. $Q$ is the regular tetrahedron with inradius $1$. Its edge is $2\sqrt6$ and its volume is $8\sqrt3$. For the edge $1$, $S^3 = 3\sqrt3$ and $27 \cdot 8\sqrt3 \cdot (\frac{\sqrt2}{12})^2 = 3\sqrt3$.
2. The proof uses part 1 of @thm:pltp-facets and @lem:mixv-first-variation, which need $\dim P = n$. For a flat polytope the right side of @eq:isym-lindelof is $0$, so the bound says nothing about it.
3. Each triangle has an inscribed circle that touches its three sides, with its centre at the meeting point of the bisectors of the angles. So each triangle is $c + \varrho Q$.
:::

::: answer chk:isym-stability

1. $L = 6$ and $A = 2$, so $S(B_K) = 2\sqrt{2\pi} = 5.0133$ and $\delta = 0.1968$.
2. $|E \,\Delta\, (x + B_E)| \le |E| + |B_E| = 2|B_E|$.
3. $S(B_K) = 2\pi$, so $L = 2\pi(1 + \delta)$ and $L^2 - 4\pi A = 4\pi^2 (2\delta + \delta^2)$. Now use $R - r \le \frac1\pi \sqrt{L^2 - 4\pi A}$.
:::
