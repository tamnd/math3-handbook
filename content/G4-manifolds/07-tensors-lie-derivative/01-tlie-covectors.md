---
title: Covector fields
---

Chapter 2 attached to each point $p$ of a manifold $M$ the cotangent space $T_p^*M$, the dual of $T_pM$, and collected these spaces into the cotangent bundle $T^*M$ (@def:tgt-cotangent-bundle). By @sec:vbd-constructions, $T^*M$ is the dual bundle $(TM)^*$, a vector bundle of rank $n$. A vector field is a section of $TM$. In the same way, a covector field is a section of $T^*M$.

::: definition def:tlie-covector-field (Covector field)
Let $M$ be a smooth manifold. A **covector field** on $M$ is a section $\omega$ of the cotangent bundle $T^*M$ (@def:vbd-section): it assigns to each point $p$ a covector $\omega_p \in T_p^*M$. It is a **smooth covector field** when $\omega \colon M \to T^*M$ is smooth. The smooth covector fields on $M$ form a vector space $\mathfrak{X}^*(M)$.
:::

::: lean def:tlie-covector-field
:::

Covector fields are also called one-forms, as in N2, where a [[one-form|one-form]] on an open set of $\mathbb{R}^n$ is a field of linear functions on $\mathbb{R}^n$ (@def:differential-1-form). In a chart $(U, (x^i))$ the covectors $dx^1|_p, \dots, dx^n|_p$ are the dual basis of $\partial/\partial x^1|_p, \dots, \partial/\partial x^n|_p$ (@prop:tgt-dual-basis). So each covector field has components on $U$:
$$ \omega = \sum_{i=1}^n \omega_i \, dx^i , \qquad \omega_i(p) = \omega_p\Big( \frac{\partial}{\partial x^i}\Big|_p \Big) . $$ {#eq:tlie-covector-components}
In the natural chart of $T^*M$, the local representative of $\omega$ is $\mathbf{x} \mapsto (\mathbf{x}, \omega_1, \dots, \omega_n)$. So $\omega$ is smooth exactly when its components are smooth functions in every chart of an atlas. A covector field and a vector field give a function $\omega(X)$, with $\omega(X)(p) = \omega_p(X_p)$. In a chart, $\omega(X) = \sum_i \omega_i X^i$, so $\omega(X)$ is smooth when $\omega$ and $X$ are smooth.

::: example ex:tlie-differential (The differential of a function)
Let $f \in C^\infty(M)$. The differentials $df_p$ of @def:tgt-differential form a covector field $df$, with $df(X) = Xf$ for each vector field $X$. By @eq:tgt-df-coordinates its components in a chart are the partial derivatives $\partial f/\partial x^i$, which are smooth. So $df$ is a smooth covector field. The coordinate functions give the covector fields $dx^i$ on $U$, with the constant components $\delta^i_j$.
:::

Not every covector field is a differential. If $\omega = df$ on a chart, then $\omega_i = \partial f/\partial x^i$, and the equality of mixed partial derivatives gives
$$ \frac{\partial \omega_i}{\partial x^j} = \frac{\partial \omega_j}{\partial x^i} \qquad \text{for all } i, j . $$ {#eq:tlie-closed}
The field $x \, dy$ on $\mathbb{R}^2$ fails this test, since $\partial x/\partial x = 1$ and $\partial 0/\partial y = 0$. So $x \, dy$ is not $df$ for any function $f$, on any open set. The test @eq:tlie-closed is the test for a [[closed-field|closed field]] of N2 (@def:closed-field). The angle form below passes it, and still it is not a differential.

## Pulling back

A smooth map $F \colon M \to N$ carries tangent vectors forward, by its differential. It carries covectors backwards. For a covector field $\omega$ on $N$, the pullback $F^*\omega$ is the covector field on $M$ with
$$ (F^*\omega)_p(v) = \omega_{F(p)}\big( dF_p(v) \big) , \qquad v \in T_pM . $$ {#eq:tlie-pullback-covector}
Here $F$ can be any smooth map. A vector field can be pushed forward only by a diffeomorphism (@def:vff-pushforward), since a map can send two points to one and need not be onto. A covector field on $N$ has a value at each point $F(p)$, so it pulls back by every map.

In charts $(x^i)$ of $M$ and $(y^j)$ of $N$, put $v = \partial/\partial x^i$ in @eq:tlie-pullback-covector. Then $dF_p(\partial/\partial x^i) = \sum_j (\partial F^j/\partial x^i) \, \partial/\partial y^j$, where $F^j = y^j \circ F$, so
$$ F^*\Big( \sum_j \omega_j \, dy^j \Big) = \sum_{i, j} (\omega_j \circ F) \, \frac{\partial F^j}{\partial x^i} \, dx^i . $$ {#eq:tlie-pullback-coordinates}
We substitute $y^j = F^j(\mathbf{x})$ and $dy^j = \sum_i (\partial F^j/\partial x^i) \, dx^i$, as in calculus. The components are smooth, so $F^*\omega$ is smooth. The chain rule (@thm:tgt-chain-rule) gives the rules
$$ F^*(df) = d(f \circ F) , \qquad F^*(h \, \omega) = (h \circ F) \, F^*\omega , \qquad (G \circ F)^* = F^* \circ G^* , $$ {#eq:tlie-pullback-rules}
for $f, h \in C^\infty(N)$ and smooth maps $F \colon M \to N$ and $G \colon N \to P$. For the first, $(F^*df)_p(v) = df_{F(p)}(dF_p v) = d(f \circ F)_p(v)$. When $M$ is a submanifold of $N$ and $F = \iota$ is the inclusion, $\iota^*\omega$ is the restriction of $\omega$ to the vectors tangent to $M$.

::: example ex:tlie-polar-pullback (Polar coordinates)
Let $P(r, t) = (r\cos t, r\sin t)$ on $(0, \infty) \times \mathbb{R}$. With $dx = \cos t \, dr - r\sin t \, dt$ and $dy = \sin t \, dr + r\cos t \, dt$,
$$ P^*(-y \, dx + x \, dy) = -r\sin t(\cos t \, dr - r\sin t \, dt) + r\cos t(\sin t \, dr + r\cos t \, dt) = r^2 \, dt . $$
So the covector field $\omega = (-y \, dx + x \, dy)/(x^2 + y^2)$ pulls back to $P^*\omega = dt$.
:::

## The angle form

The covector field $\omega$ of @ex:tlie-polar-pullback is defined on all of $\mathbb{R}^2 \setminus \{0\}$, and its components are the components of the [[angle-field|angle field]] of N2 (@eq:li-angle-field). On the plane minus a ray, the angle $\theta$ is a smooth function, and $d\theta = \omega$ by @ex:tgt-polar-covectors. For this reason $\omega$ is called the angle form and written $d\theta$, although no single function $\theta$ is smooth on all of $\mathbb{R}^2 \setminus \{0\}$. @fig:tlie-angle-form shows why: the level lines of $\theta$ are rays, and going once around the origin, $\theta$ grows by $2\pi$.

::: figure fig:tlie-angle-form {fig=g4-tlie-angle-form width=1.0}
The angle form. (a) The level lines $\theta = k\pi/6$ of the angle on the plane minus the negative $x$-axis, with $\theta \in (-\pi, \pi)$. Each covector $d\theta_p$ is $0$ on the ray through $p$, and the lines crowd together near the origin, where $\lVert d\theta_p \rVert = 1/r$ is large. (b) The graph of $\theta$ along the unit circle, for $\theta \in (-\pi, \pi)$. It jumps by $2\pi$ at the cut, while $d\theta$ is smooth there.
:::

To test whether a covector field is a differential, we integrate it along curves, as in N2. A curve $\gamma \colon [a, b] \to M$ is piecewise smooth when it is continuous and smooth on each interval of a partition $a = t_0 < t_1 < \dots < t_k = b$.

::: definition def:tlie-line-integral (Line integral of a covector field)
Let $\omega$ be a smooth covector field on $M$, and let $\gamma \colon [a, b] \to M$ be piecewise smooth with the partition $t_0 < \dots < t_k$. The line integral of $\omega$ along $\gamma$ is
$$ \int_\gamma \omega = \sum_{m=1}^k \int_{t_{m-1}}^{t_m} \omega_{\gamma(t)}\big( \gamma'(t) \big) \, dt . $$ {#eq:tlie-line-integral}
:::

::: lean def:tlie-line-integral
:::

If $\gamma$ lies in one chart, @eq:tlie-covector-components gives $\omega_{\gamma(t)}(\gamma'(t)) = \sum_i \omega_i(\gamma(t)) \, (\gamma^i)'(t)$. So the line integral is the line integral of the vector field $(\omega_1, \dots, \omega_n)$ along the curve $\gamma$ in coordinates, in the sense of @def:line-integral-vector. Three rules follow from the definition.

1. A change of parameter that keeps the direction does not change $\int_\gamma \omega$, and one that reverses it changes the sign. This is the substitution rule, since the velocity of $\gamma \circ \phi$ is $\phi'(s) \, \gamma'(\phi(s))$.
2. $\int_\gamma df = f(\gamma(b)) - f(\gamma(a))$. Indeed $df(\gamma'(t)) = (f \circ \gamma)'(t)$, and the fundamental theorem of calculus applies on each interval of the partition.
3. $\int_\gamma F^*\omega = \int_{F \circ \gamma} \omega$ for a smooth map $F$, since $(F^*\omega)(\gamma'(t)) = \omega(dF(\gamma'(t))) = \omega((F \circ \gamma)'(t))$.

So the line integral of a differential along a closed curve, one with $\gamma(a) = \gamma(b)$, is $0$.

::: proposition prop:tlie-angle-form (The angle form is not a differential) {lean="none: this library has not stated it yet"}
Let $\omega = (-y \, dx + x \, dy)/(x^2 + y^2)$ on $\mathbb{R}^2 \setminus \{0\}$, and let $\iota \colon S^1 \to \mathbb{R}^2 \setminus \{0\}$ be the inclusion.

1. $\omega$ satisfies @eq:tlie-closed, and $\omega = d\theta$ on each open set where an angle function $\theta$ is smooth.
2. The line integral of $\omega$ once around the unit circle $c(t) = (\cos t, \sin t)$, $t \in [0, 2\pi]$, is $2\pi$.
3. There is no smooth function $f$ on $\mathbb{R}^2 \setminus \{0\}$ with $df = \omega$.
4. The covector field $\iota^*\omega$ on $S^1$ has no zero, and there is no smooth function $f$ on $S^1$ with $df = \iota^*\omega$.
:::

::: proof
1. $\partial_y(-y/r^2) = (y^2 - x^2)/r^4 = \partial_x(x/r^2)$, with $r^2 = x^2 + y^2$. The second claim is @ex:tgt-polar-covectors.
2. $c = P \circ \sigma$ with $\sigma(t) = (1, t)$, so by rule 3 and @ex:tlie-polar-pullback the integral is $\int_\sigma dt = \int_0^{2\pi} dt = 2\pi$.
3. If $df = \omega$, rule 2 gives $\int_c \omega = f(c(2\pi)) - f(c(0)) = 0$, against item 2.
4. The angle chart of $S^1$ is a parametrization $t \mapsto c(t)$, and $c^*\omega = dt$ by the proof of item 2. So $(\iota^*\omega)(\partial_t) = 1$ at each point, and $\iota^*\omega$ has no zero. Let $f$ be a smooth function on $S^1$. Since $S^1$ is compact, $f$ has a maximum at some point $p$. In the angle chart, $f \circ c$ has a maximum at the angle of $p$, so its derivative is $0$ there, and $df_p = 0$. So $df \ne \iota^*\omega$.
:::

The proof of item 4 shows more: on a compact manifold, the differential of each function has a zero. The covector field $\iota^*\omega$ is the field $d\theta$ of the angle on the circle. Every covector field on $S^1$ is a constant multiple of $\iota^*\omega$ plus a differential, by @exr:tlie-angle-closed. Chapter 10 turns this into the first group of de Rham cohomology, $H^1(S^1) \cong \mathbb{R}$.

::: check chk:tlie-covectors
1. Find the components of $F^*(x \, dy)$ for the map $F(s, t) = (s + t, st)$ from $\mathbb{R}^2$ to $\mathbb{R}^2$.
2. Compute $\int_c x \, dy$ for the unit circle $c(t) = (\cos t, \sin t)$, $t \in [0, 2\pi]$. Is $x \, dy$ a differential on $\mathbb{R}^2 \setminus \{0\}$?
3. Is $\omega = 2xy \, dx + x^2 \, dy$ the differential of a function on $\mathbb{R}^2$? If it is, find the function.
:::
