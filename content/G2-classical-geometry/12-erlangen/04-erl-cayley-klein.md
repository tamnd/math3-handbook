---
title: Cayley-Klein geometries
---

In Chapter 10 the central projection $\kappa(x) = (x_1 / x_3, x_2 / x_3)$ mapped $\mathbf{H}^2$ onto the open unit disc and its lines onto chords (@sec:hyb-parallels). Now we read this picture inside $\mathbb{RP}^2$, with a distance made from a cross ratio. Cayley found this distance in 1859 [@cayley1859], and Klein saw in 1871 that it gives the hyperbolic plane [@klein1871].

Throughout, $\langle x, y \rangle = x_1 y_1 + x_2 y_2 - x_3 y_3$ is the Lorentz form and $J = \operatorname{diag}(1, 1, -1)$ its matrix. The conic $C = \{[x] : \langle x, x \rangle = 0\}$ of @def:pmap-projective-conic is the unit circle of the chart $z \ne 0$. It has no point on the line $z = 0$, since $x_3 = 0$ and $x_1^2 + x_2^2 = 0$ give $x = 0$.

::: definition def:erl-klein-model (Klein model)
The **Klein model** of the hyperbolic plane is the open unit disc $D = \{[x] \in \mathbb{RP}^2 : \langle x, x \rangle < 0\}$, which is $\{u \in \mathbb{R}^2 : |u| < 1\}$ in the chart. Its lines are the chords, the nonempty sets $D \cap \ell$ for lines $\ell$ of $\mathbb{RP}^2$. Its motions are the projective transformations of $\mathbb{RP}^2$ that map $C$ onto itself.
:::

::: lean def:erl-klein-model
:::

A line through a point $P$ of $D$ meets the circle $C$ in exactly two points, its ends. The distance of two points uses the two ends of their chord, as in @fig:erl-klein-model.

::: definition def:erl-cayley-klein-distance (Cayley-Klein distance) {lean="none: the definition uses the cross ratio of four points of a line in the projective plane, which this library has not defined yet"}
Let $P \ne Q$ be points of $D$, and let $A$ and $B$ be the two points where the line $PQ$ meets $C$. The **Cayley-Klein distance** of $P$ and $Q$ is
$$d_K(P, Q) = \tfrac12 \left| \log (A, B; P, Q) \right|,$$
and $d_K(P, P) = 0$.
:::

Exchanging $A$ and $B$ inverts the cross ratio (@thm:pmap-six-values), which changes only the sign of the logarithm, so $d_K$ does not depend on the names of the ends. If $A, P, Q, B$ lie in this order with the coordinates $a < p < q < b$ along the line, then by @lem:pmap-cross-ratio-coordinates
$$(A, B; P, Q) = \frac{(p - a)(b - q)}{(b - p)(q - a)},$$
a number between $0$ and $1$. As $Q$ moves toward $B$, the factor $b - q$ tends to $0$, and the distance grows without bound.

::: figure fig:erl-klein-model {fig=g2-erl-klein-model width=0.55}
The Klein model. The chord through $P = (-0.2, 0.1)$ and $Q = (0.5, 0.3)$ ends at $A$ and $B$ on the circle $C$. The cross ratio $(A, B; P, Q)$ is $0.196$, so $d_K(P, Q) = \tfrac12 \left| \log 0.196 \right| = 0.815$.
:::

::: theorem thm:erl-klein-distance (The Klein distance is the hyperbolic distance) {lean="none: the statement uses the Cayley-Klein distance, which this library has not defined yet"}
For all $x$ and $y$ in $\mathbf{H}^2$, $d(x, y) = d_K(\kappa(x), \kappa(y))$.
:::

::: proof
The point $\kappa(x)$ is the point $[x]$ of $\mathbb{RP}^2$ in the chart. So for $A$ in $\mathrm{O}^+(2,1)$, $\kappa(A x) = f_A(\kappa(x))$, where $f_A$ is the projective transformation of $A$. Since $\langle A x, A x \rangle = \langle x, x \rangle$, $f_A$ maps $C$ onto $C$. So it maps the line through $\kappa(x)$ and $\kappa(y)$ and its two ends to the line through $\kappa(A x)$ and $\kappa(A y)$ and its two ends. By @thm:pmap-cross-ratio-invariant,
$$d_K(\kappa(A x), \kappa(A y)) = d_K(\kappa(x), \kappa(y)).$$
The left side $d(x, y)$ is invariant too. By part 1 of @prop:erl-invariants-pairs we may therefore assume $x = e_3$ and $y = (\sinh t, 0, \cosh t)$ with $t = d(x, y) > 0$. Then $\kappa(x) = (0, 0)$ and $\kappa(y) = (\tanh t, 0)$. The chord is the first axis, with the ends at the coordinates $a = -1$ and $b = 1$, and
$$(A, B; P, Q) = \frac{(0 + 1)(1 - \tanh t)}{(1 - 0)(\tanh t + 1)} = \frac{\cosh t - \sinh t}{\cosh t + \sinh t} = e^{-2t}.$$
So $d_K(\kappa(x), \kappa(y)) = \tfrac12 \cdot 2t = t$.
:::

From the base point the formula reads $d_K(0, u) = \operatorname{artanh} |u|$. So the point $(\tfrac12, 0)$ lies at the distance $\operatorname{artanh} \tfrac12 = \tfrac12 \log 3 \approx 0.549$ from the centre.

::: theorem thm:erl-klein-isometric (The Klein model is the hyperbolic plane) {lean="none: the statement uses the Cayley-Klein distance, which this library has not defined yet"}
1. The map $\kappa$ is a bijection from $\mathbf{H}^2$ onto $D$. It maps each line of $\mathbf{H}^2$ onto a chord, and each chord is the image of a line.
2. A projective transformation $f$ of $\mathbb{RP}^2$ maps $C$ onto itself exactly when $f = f_A$ for some $A$ in $\mathrm{O}^+(2,1)$, and $A$ is unique.
3. So $\kappa$ is an isometry from $\mathbf{H}^2$ onto $(D, d_K)$, and it carries the isometries of $\mathbf{H}^2$ to the motions of the Klein model.
:::

::: proof
1. The inverse of $\kappa$ is $u \mapsto (u_1, u_2, 1) / \sqrt{1 - |u|^2}$. The line $L_n$ with a spacelike $n$ (@prop:hyb-line-normal) is the set of the points with $\langle x, n \rangle = 0$, and it maps to $D \cap \ell$ for the line $\ell$ of the points $[x]$ with $n_1 x_1 + n_2 x_2 - n_3 x_3 = 0$. Conversely let $\ell$ be the line $\alpha u + \beta v = \gamma$ of the chart that meets $D$. Its distance $|\gamma| / \sqrt{\alpha^2 + \beta^2}$ from $0$ is less than $1$, so $n = (\alpha, \beta, \gamma)$ is spacelike, and $D \cap \ell = \kappa(L_n)$. The line $z = 0$ does not meet $D$.
2. We saw that each $f_A$ with $A$ in $\mathrm{O}(2,1)$ keeps $C$. Conversely let $f = f_M$ keep $C$, and put $S = M^{\mathsf T} J M$. Then $x^{\mathsf T} S x = \langle M x, M x \rangle = 0$ for $x = (\cos \theta, \sin \theta, 1)$ and each $\theta$. With $\cos^2 \theta = (1 + \cos 2\theta)/2$ and $\sin^2 \theta = (1 - \cos 2\theta)/2$ this reads
$$\tfrac12 (s_{11} + s_{22}) + s_{33} + \tfrac12 (s_{11} - s_{22}) \cos 2\theta + s_{12} \sin 2\theta + 2 s_{13} \cos \theta + 2 s_{23} \sin \theta = 0.$$
The functions $1$, $\cos \theta$, $\sin \theta$, $\cos 2\theta$ and $\sin 2\theta$ are linearly independent, so $s_{12} = s_{13} = s_{23} = 0$ and $s_{11} = s_{22} = -s_{33} = \lambda$, that is $S = \lambda J$. Here $\lambda \ne 0$ since $M$ is invertible. The form $S$ is congruent to $J$, so by @thm:form-sylvester it has one negative square, while $\lambda J$ with $\lambda < 0$ has two. So $\lambda > 0$, and $A = \pm M / \sqrt{\lambda}$ satisfies $A^{\mathsf T} J A = J$ and $f_A = f_M$. Choose the sign with $a_{33} > 0$; then $A$ lies in $\mathrm{O}^+(2,1)$ by @lem:hyb-keep-sheet. If also $f_{A'} = f_A$ with $A'$ in $\mathrm{O}^+(2,1)$, then $A' = c A$, $c^2 = 1$, and the sign of $a_{33}$ gives $c = 1$.
3. This follows from @thm:erl-klein-distance, part 2 and @thm:hyb-isometries.
:::

So hyperbolic geometry is the geometry of the projective plane with a fixed conic, which Cayley called the absolute. Lines are true in the Klein model, but angles are not: two chords meet at the true angle only at the centre. Chapter 11 draws the same plane in the Poincaré disc, where angles are true but lines are arcs. The map from the Klein model to the Poincaré disc is $u \mapsto u / (1 + \sqrt{1 - |u|^2})$, as @exr:erl-klein-to-poincare shows. @fig:erl-klein-disc compares the two pictures.

::: figure fig:erl-klein-disc {fig=g2-erl-klein-disc width=0.9}
The same three lines of $\mathbf{H}^2$ through one point $P$, and a fourth line that misses them, in the Klein model (left) and in the Poincaré disc of Chapter 11 (right). In the disc the lines are arcs of circles that meet the boundary at right angles. The ends on the boundary circle are the same in both.
:::

## The elliptic plane and the Euclidean plane

Cayley's construction works with other conics. The conic $x_1^2 + x_2^2 + x_3^2 = 0$ has no real points, but each real line meets it in two complex points. The cross ratio is then a complex number, and its argument gives the distance of the elliptic plane (@def:sph-elliptic-plane).

::: proposition prop:erl-elliptic-cayley-klein (The elliptic distance as a cross ratio) {lean="none: the statement uses the cross ratio of complex points, which this library has not defined yet"}
Let $P = [x]$ and $Q = [y]$ be distinct points of $\mathbb{RP}^2$, at the elliptic distance $\theta = \arccos \left( |x \cdot y| / (|x|\,|y|) \right)$. The line $PQ$ meets the conic $x_1^2 + x_2^2 + x_3^2 = 0$ in two complex points $A$ and $B$, and $(A, B; P, Q) = e^{\pm 2 i \theta}$. So $\theta = \tfrac12 \left| \arg (A, B; P, Q) \right|$, with the argument in $(-\pi, \pi]$.
:::

::: proof
Scale $x$ and $y$ to unit vectors with $x \cdot y \ge 0$, and let $e = x$ and $f$ be an orthonormal basis of their span with $y = \cos \theta \, e + \sin \theta \, f$, where $0 < \theta \le \pi/2$. The points of the line over $\mathbb{C}$ are $[e + w f]$ for $w$ in $\mathbb{C}$, and $[f]$. Then $P$ has the coordinate $w = 0$, and $Q$ has $w = \tan \theta$, or $\infty$ if $\theta = \pi/2$. The point $[e + w f]$ lies on the conic when $(e + w f) \cdot (e + w f) = 1 + w^2 = 0$, that is $w = \pm i$, and $[f]$ does not. With $a = i$ and $b = -i$, @lem:pmap-cross-ratio-coordinates, which holds over each field, gives
$$(A, B; P, Q) = \frac{(0 - i)(\tan \theta + i)}{(0 + i)(\tan \theta - i)} = -\frac{\sin \theta + i \cos \theta}{\sin \theta - i \cos \theta} = -\frac{i e^{-i\theta}}{-i e^{i\theta}} = e^{-2 i \theta}.$$
For $\theta = \pi/2$ the factors with $\infty$ drop out and the value is $(0 - i)/(0 + i) = -1 = e^{-i\pi}$. Exchanging $A$ and $B$ gives $e^{2 i \theta}$.
:::

Cayley wrote the two cases as one formula. The distance is a constant times the logarithm of a cross ratio with the absolute, with the factor $\tfrac12$ for the hyperbolic plane and $\tfrac{1}{2i}$ for the elliptic plane. The Euclidean plane fits the scheme as a limit, where the absolute moves off to infinity.

::: proposition prop:erl-euclidean-limit (The Euclidean plane as a limit) {lean="none: this library has not stated it yet"}
For $R > 0$ let $d_R(P, Q) = \tfrac{R}{2} \left| \log (A, B; P, Q) \right|$, where $A$ and $B$ are the ends of the chord $PQ$ on the circle $|u| = R$. For fixed points $P$ and $Q$ of $\mathbb{R}^2$, $d_R(P, Q) \to |PQ|$ as $R \to \infty$.
:::

::: proof
Let $R > c = \max(|P|, |Q|)$, and use the coordinate of arc length on the line, with $a < p < q < b$ and $\delta = q - p = |PQ|$. Then
$$-\log (A, B; P, Q) = \log \frac{q - a}{p - a} + \log \frac{b - p}{b - q} = \log \Big(1 + \frac{\delta}{p - a}\Big) + \log \Big(1 + \frac{\delta}{b - q}\Big).$$
Here $p - a = |PA|$ and $b - q = |QB|$ lie between $R - c$ and $R + c$, since $A$ and $B$ lie on the circle of radius $R$. So $R / (p - a) \to 1$, and since $\log(1 + s) / s \to 1$ as $s \to 0$, the first term times $R/2$ tends to $\delta / 2$. The second term does the same, and the sum tends to $\delta$.
:::

The map $u \mapsto u / R$ keeps cross ratios, so the disc of radius $R$ with $d_R$ is the hyperbolic plane with all distances multiplied by $R$. By @thm:pdh-area-defect the area of a triangle of $\mathbf{H}^2$ is its defect, so in the scaled plane a triangle has the angle sum $\pi - \text{area} / R^2$. As $R$ grows, the defects tend to $0$ and the geometry of a fixed region tends to the Euclidean one. In the same way the sphere of radius $R$ tends to the plane.

::: check chk:erl-cayley-klein
1. Find $d_K(0, (0.6, 0))$ in the Klein model.
2. Is the map $u \mapsto -u$ of the disc a motion of the Klein model? Which matrix of $\mathrm{O}^+(2,1)$ gives it?
3. Find the elliptic distance of $[1 : 0 : 0]$ and $[1 : 1 : 0]$, and the cross ratio of @prop:erl-elliptic-cayley-klein.
:::
