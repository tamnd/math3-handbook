---
title: The second variation
---

## The formula

Let $\gamma \colon [a, b] \to M$ be a geodesic of speed $\ell > 0$, and let $f$ be a variation of $\gamma$ as in @thm:rgeo-first-variation: $f(0, t) = \gamma(t)$, and $f$ is continuous and is smooth on the strips between finitely many times. We write $c_s = f(s, \cdot)$ and
$$ V(t) = \partial_s f(0, t) , \qquad Z(t) = D_s \partial_s f(0, t) . $$ {#eq:svar-fields}
Here $V$ is the variation field, and $Z$ is the acceleration of the curves $s \mapsto f(s, t)$ at $s = 0$. Both are continuous in $t$, also at the times between two strips, because there the curve $s \mapsto f(s, t)$ is the same for both strips. A prime on a field along $\gamma$ is $D_t$, and $R_\gamma X = R(X, \gamma')\gamma'$. A *piecewise smooth field* along $\gamma$ is continuous, and smooth on the parts of a division of $[a, b]$.

::: definition def:svar-index-form (Index form)
For piecewise smooth fields $V, W$ along $\gamma$ let
$$ I(V, W) = \int_a^b \big( \langle V', W' \rangle - \langle R_\gamma V, W \rangle \big) \, dt . $$ {#eq:svar-index-form}
This is the **index form of a geodesic**. By @eq:jac-symmetric it is symmetric and bilinear. Let $\mathcal{V}$ be the space of the piecewise smooth fields $V$ along $\gamma$ with $V \perp \gamma'$ and $V(a) = 0$, $V(b) = 0$.
:::

For a unit field $E$ along $\gamma$ orthogonal to $\gamma'$, $\langle R_\gamma E, E \rangle = \ell^2 K(E, \gamma')$. So positive curvature makes $I$ smaller.

::: theorem thm:svar-second-variation (Second variation of energy and length)
Let $V^\perp$ be the part of $V$ orthogonal to $\gamma'$. The **second variation of energy** is
$$ \frac{d^2}{ds^2} E(c_s) \Big|_{s=0} = I(V, V) + \langle Z, \gamma' \rangle \Big|_a^b , $$ {#eq:svar-energy}
and for the length
$$ \frac{d^2}{ds^2} L(c_s) \Big|_{s=0} = \frac{1}{\ell} \Big( I(V^\perp, V^\perp) + \langle Z, \gamma' \rangle \Big|_a^b \Big) . $$ {#eq:svar-length}
Moreover
$$ I(V, V) = I(V^\perp, V^\perp) + \frac{1}{\ell^2} \int_a^b \langle V', \gamma' \rangle^2 \, dt . $$ {#eq:svar-tangential}
If $f$ keeps the ends fixed, the terms with $Z$ are $0$.
:::

::: proof
*Plan: differentiate $|\partial_t f|^2$ twice, and exchange $D_s$ and $D_t$ with the curvature.*

*Energy.* On a strip let $S = \partial_s f$ and $T = \partial_t f$. By @eq:lcc-symmetry $D_s T = D_t S$, and by @eq:jac-commute $D_s D_t S = D_t D_s S + R(S, T) S$. So
$$ \tfrac12 \partial_s^2 |T|^2 = |D_s T|^2 + \langle D_s D_s T, T \rangle = |D_t S|^2 + \langle D_t D_s S, T \rangle + \langle R(S, T) S, T \rangle . $$ {#eq:svar-energy-density}
At $s = 0$ we have $\langle R(V, \gamma') V, \gamma' \rangle = -\langle R_\gamma V, V \rangle$ by the symmetries of $R$. Since $D_t \gamma' = 0$, the middle term is $\langle Z, \gamma' \rangle'$. We integrate over the strips. The velocity $\gamma'$ and $Z$ are continuous, so the terms at the inner times cancel, and @eq:svar-energy follows.

*Length.* Near $s = 0$ the speed $\lambda = |T|$ is positive, so it is smooth on each closed strip. From $\lambda^2 = |T|^2$ we get
$$ \lambda \, \partial_s \lambda = \langle D_t S, T \rangle , \qquad (\partial_s \lambda)^2 + \lambda \, \partial_s^2 \lambda = \tfrac12 \partial_s^2 |T|^2 . $$ {#eq:svar-speed}
At $s = 0$ we have $\lambda = \ell$, so the first equation gives $\partial_s \lambda = \frac{1}{\ell} \langle V', \gamma' \rangle$, and with @eq:svar-energy-density the second gives
$$ \ell \, \partial_s^2 \lambda = |V'|^2 - \frac{1}{\ell^2} \langle V', \gamma' \rangle^2 - \langle R_\gamma V, V \rangle + \langle Z, \gamma' \rangle' . $$ {#eq:svar-speed-two}
Write $V = V^\perp + \varphi \gamma'$. Then $V' = (V^\perp)' + \varphi' \gamma'$, and $(V^\perp)' \perp \gamma'$. So $\langle V', \gamma' \rangle = \ell^2 \varphi'$, and
$$ |V'|^2 = |(V^\perp)'|^2 + \frac{1}{\ell^2} \langle V', \gamma' \rangle^2 . $$ {#eq:svar-split}
Also $R_\gamma \gamma' = 0$, and $R_\gamma V^\perp$ is orthogonal to $\gamma'$, so $\langle R_\gamma V, V \rangle = \langle R_\gamma V^\perp, V^\perp \rangle$. The integral of @eq:svar-speed-two is @eq:svar-length, and the integral of @eq:svar-split gives @eq:svar-tangential.

*Fixed ends.* Then $s \mapsto f(s, a)$ and $s \mapsto f(s, b)$ are constant, so $Z(a) = 0$ and $Z(b) = 0$.
:::

The length does not feel the tangential part of $V$, which only changes the parameter. The energy does, and the additional term in @eq:svar-tangential is never negative. For the push of the last section $\gamma$ is an arc of $S^2$ and $V = \sin\frac{\pi t}{L} E$, so @eq:svar-length gives the second derivative $\frac{L}{2}(\frac{\pi^2}{L^2} - 1)$. Half of it is the coefficient in @eq:svar-sphere-length.

::: corollary cor:svar-minimum (Shorter curves near a geodesic)
Let $V$ be a piecewise smooth field along the geodesic $\gamma$ with $V(a) = 0$, $V(b) = 0$ and $I(V, V) < 0$. Then for each small $s \ne 0$ the curve $c_s(t) = \exp(sV(t))$ is shorter than $\gamma$, with the same ends. In particular $I(V, V) \ge 0$ for all such $V$ if $\gamma$ is a shortest curve between its ends.
:::

::: proof
The map $f(s, t) = \exp(sV(t))$ is a variation of $\gamma$ with fixed ends and the field $V$, as in the proof of @cor:rgeo-critical. The function $e(s) = E(c_s)$ has $e'(0) = 0$ because $\gamma$ is a geodesic, and $e''(0) = I(V, V) < 0$. So $e(s) < e(0)$ for small $s \ne 0$. The inequality of Cauchy and Schwarz gives $L(c_s)^2 \le 2(b - a) E(c_s) < 2(b - a) E(\gamma) = L(\gamma)^2$.
:::

## Ends on submanifolds

Let $A$ and $B$ be embedded submanifolds with $\gamma(a) \in A$ and $\gamma(b) \in B$, and let $\gamma$ be orthogonal to both. Let $f(s, a) \in A$ and $f(s, b) \in B$ for all $s$. The curve $\alpha(s) = f(s, a)$ lies in $A$. Its acceleration in $M$ is its acceleration in $A$ plus $\mathrm{II}_A(\alpha', \alpha')$. The first part is tangent to $A$, so it is orthogonal to $\gamma'(a)$. The same holds at $b$. Hence the end terms are
$$ \langle Z, \gamma' \rangle \Big|_a^b = \langle \mathrm{II}_B(V, V), \gamma' \rangle(b) - \langle \mathrm{II}_A(V, V), \gamma' \rangle(a) . $$ {#eq:svar-ends}
They depend only on $V$. If $A$ and $B$ are totally geodesic, they are $0$.

Integration by parts shows which fields are critical. Let $V$ be smooth on the parts of the division $a = t_0 < t_1 < \dots < t_k = b$, and let $\Delta V'(t_i) = V'(t_i^+) - V'(t_i^-)$ be the jump at an inner time. On each part $\langle V', W' \rangle = \langle V', W \rangle' - \langle V'', W \rangle$, so
$$ I(V, W) = \langle V', W \rangle \Big|_a^b - \sum_{i=1}^{k-1} \langle \Delta V'(t_i), W(t_i) \rangle - \int_a^b \langle V'' + R_\gamma V, W \rangle \, dt . $$ {#eq:svar-parts}
Take $A$ at the start only and $W(b) = 0$. For a Jacobi field $V$ the bilinear form of @eq:svar-length, with its end term, is
$$ I(V, W) - \langle \mathrm{II}_A(V, W), \gamma' \rangle(a) = -\langle V'(a) + S_{\gamma'} V(a), W(a) \rangle . $$ {#eq:svar-focal-term}
It is $0$ for all $W(a) \in T_{\gamma(a)}A$ exactly if $V'(a) + S_{\gamma'} V(a) \perp T_{\gamma(a)}A$. This is the condition of @def:jac-focal: the critical fields are the $A$-Jacobi fields.

::: example ex:svar-circle (The distance from a circle)
In $\mathbb{R}^2$ let $A$ be a circle of radius $\rho$, and let $\gamma$ start at $A$, run straight to the centre and end after the length $b$ at a point $q$. The field $V(t) = (1 - \frac{t}{b}) E$ with a constant unit vector $E \perp \gamma'$ is tangent to $A$ at $t = 0$. There $\mathrm{II}_A(E, E)$ points to the centre and has the length $\frac{1}{\rho}$. So the second derivative of the length is $\frac{1}{b} - \frac{1}{\rho}$. It is negative for $b > \rho$. Behind the centre the segment is not the shortest way from the circle to $q$, not even among near ways. The centre is the focal point (@ex:jac-centres).
:::

## The null space

The *null space* of $I$ on $\mathcal{V}$ is the space of all $V \in \mathcal{V}$ with $I(V, W) = 0$ for all $W \in \mathcal{V}$.

::: lemma lem:svar-null (Null space of the index form)
The null space of $I$ on $\mathcal{V}$ consists of the Jacobi fields $J$ along $\gamma$ with $J(a) = 0$ and $J(b) = 0$. Its dimension is the multiplicity of $\gamma(b)$ as a conjugate point of $\gamma(a)$ along $\gamma$, or $0$ if the two are not conjugate.
:::

::: proof
A Jacobi field $J$ that is $0$ at both ends is orthogonal to $\gamma'$ (@exr:jac-two-zeros), so $J \in \mathcal{V}$, and @eq:svar-parts gives $I(J, W) = 0$ for $W \in \mathcal{V}$.

Conversely let $V$ be in the null space, smooth on the parts of a division. Let $\chi \ge 0$ be a smooth function on $[a, b]$ that is $0$ exactly at the times $t_0, \dots, t_k$. The field $W = \chi (V'' + R_\gamma V)$ is in $\mathcal{V}$, and @eq:svar-parts gives $\int \chi |V'' + R_\gamma V|^2 \, dt = 0$. So $V$ is a Jacobi field on each part. Now take $W \in \mathcal{V}$ with $W(t_i) = \Delta V'(t_i)$ for $0 < i < k$. Then $\sum_i |\Delta V'(t_i)|^2 = 0$. So $V'$ has no jumps, and by uniqueness for the linear equation the parts belong to one Jacobi field. The last claim is @def:jac-conjugate.
:::

::: check chk:svar-second
1. In $\mathbb{R}^n$ let $\gamma$ be a segment of length $L$ with unit speed and $V = \sin\frac{\pi t}{L} E$. Compute the second variation of the length.
2. Let $V = \varphi \gamma'$ with $\varphi(a) = \varphi(b) = 0$. What are the second variations of $E$ and of $L$?
3. On $S^2$ let $\gamma$ start orthogonally on a great circle $A$ and end at a point after the length $b$. Use $V = \cos\frac{\pi t}{2b} E$. For which $b$ is $\gamma$ not the shortest way from $A$ to its end?
:::
