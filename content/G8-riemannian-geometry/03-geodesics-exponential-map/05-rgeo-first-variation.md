---
title: The first variation
---

A shortest curve cannot become shorter when we move it a little. This condition is an equation: the derivative of the length is zero. It gives the geodesic equation again, and it works for curves whose ends can move.

For a piecewise smooth curve $c \colon [a, b] \to M$ we use the length and the energy
$$ L(c) = \int_a^b |c'| \, dt , \qquad E(c) = \frac12 \int_a^b |c'|^2 \, dt . $$ {#eq:rgeo-energy}
The inequality of Cauchy and Schwarz gives $L(c)^2 \le 2(b - a) E(c)$, with equality exactly for constant speed. The energy has no root, so it is easier to differentiate.

A variation of $c$ is a continuous map $f \colon (-\delta, \delta) \times [a, b] \to M$ with $f(0, t) = c(t)$ that is smooth on the strips $a = t_0 < t_1 < \dots < t_k = b$ between finitely many times. Write $c_s = f(s, \cdot)$. The variation field is $V(t) = \partial_s f(0, t)$. It is continuous along $c$. Let $\Delta_i = c'(t_i^+) - c'(t_i^-)$ be the jump of the velocity at $t_i$, for $0 < i < k$.

::: theorem thm:rgeo-first-variation (First variation of energy and length)
The **first variation of energy** is
$$ \frac{d}{ds} E(c_s) \Big|_{s = 0} = \langle V, c' \rangle \Big|_a^b - \sum_{i=1}^{k-1} \langle V(t_i), \Delta_i \rangle - \int_a^b \langle V, D_t c' \rangle \, dt . $$ {#eq:rgeo-first-variation}
If $c$ has the constant speed $\ell > 0$, then $\frac{d}{ds} L(c_s)|_{s=0}$ is the right side divided by $\ell$.
:::

::: proof
On each strip we use @eq:lcc-symmetry:
$$ \partial_s \, \tfrac12 |\partial_t f|^2 = \langle D_s \partial_t f, \partial_t f \rangle = \langle D_t \partial_s f, \partial_t f \rangle = \partial_t \langle \partial_s f, \partial_t f \rangle - \langle \partial_s f, D_t \partial_t f \rangle . $$
Put $s = 0$ and integrate over $[t_{i-1}, t_i]$. The first term gives $\langle V, c' \rangle$ at the two ends of the strip. In the sum over $i$, the time $t_i$ contributes $\langle V(t_i), c'(t_i^-) - c'(t_i^+) \rangle$. This proves @eq:rgeo-first-variation. For the length, $\partial_s |\partial_t f| = \langle D_s \partial_t f, \partial_t f \rangle / |\partial_t f|$ near $s = 0$, and at $s = 0$ the denominator is $\ell$.
:::

::: corollary cor:rgeo-critical (Critical curves are geodesics)
A piecewise smooth curve $c \colon [a, b] \to M$ is a geodesic exactly if $\frac{d}{ds} E(c_s)|_{s=0} = 0$ for each variation with fixed ends $c_s(a) = c(a)$ and $c_s(b) = c(b)$.
:::

::: proof
If $c$ is a geodesic and the ends are fixed, all terms of @eq:rgeo-first-variation are $0$. For the converse, each piecewise smooth field $V$ along $c$ with $V(a) = 0$ and $V(b) = 0$ is the field of the variation $f(s, t) = \exp(sV(t))$. It is defined for small $|s|$, because $[a, b]$ is compact and $\mathcal{E}$ is open.

Take $V = \chi D_t c'$, where $\chi \ge 0$ is smooth, $\chi = 0$ at all $t_i$, and $\chi > 0$ elsewhere. Then $\int \chi |D_t c'|^2 dt = 0$, so $c$ is a geodesic on each strip. Now take a field $V$ with $V(t_i) = \Delta_i$. Then $\sum_i |\Delta_i|^2 = 0$. So the velocity has no jumps, and by the uniqueness in @thm:rgeo-geodesic-flow the pieces are parts of one geodesic.
:::

A critical curve does not have to be shortest. On $S^2$ a great circle arc of length $\frac{3\pi}{2}$ is critical. Whether it is a minimum near by is a question for the second variation in Chapter 7.

::: corollary cor:rgeo-perpendicular (Shortest curves between submanifolds)
Let $A, B \subseteq M$ be embedded submanifolds, and let $c \colon [a, b] \to M$ be a curve of constant speed $\ell > 0$ with $c(a) \in A$ and $c(b) \in B$. Suppose that no piecewise smooth curve from $A$ to $B$ is shorter. Then $c$ is a geodesic, and it is orthogonal to $A$ at $c(a)$ and to $B$ at $c(b)$.
:::

::: proof
The curve is a shortest one between its own ends, so it is a geodesic by @cor:rgeo-shortest-is-geodesic. Let $u \in T_{c(a)}A$, and let $\alpha$ be a curve in $A$ with $\alpha(0) = c(a)$ and $\alpha'(0) = u$. In a chart around $c(a)$ put
$$ f(s, t) = c(t) + \chi(t) (\alpha(s) - \alpha(0)) , $$
where $\chi$ is smooth, $\chi(a) = 1$, and $\chi = 0$ outside a short interval in which $c$ is in the chart. For the other $t$ let $f(s, t) = c(t)$. This variation starts on $A$ and ends at $c(b)$, and $V(a) = u$. So $L(c_s)$ has a minimum at $s = 0$, and the first variation gives $0 = -\langle u, c'(a) \rangle/\ell$. The other end is the same.
:::

::: example ex:rgeo-nearest-line (The nearest point on a line)
Which point of the line $x = 0$ of the half-plane is nearest to $p = (1, 1)$? The geodesics that meet the line at a right angle are the half circles with centre $0$. The one through $p$ meets the line at $q = (0, \sqrt2)$. By the distance formula of Section 1.6, the distance from $p$ to $(0, y)$ is
$$ \operatorname{arcosh}\Big(1 + \frac{1 + (1 - y)^2}{2y}\Big) = \operatorname{arcosh} \frac{2 + y^2}{2y} . $$
The fraction has its minimum $\sqrt2$ at $y = \sqrt2$. So $q$ is the nearest point, at the distance $\operatorname{arcosh} \sqrt2 = 0.8814$.
:::

::: check chk:rgeo-first-variation
1. Why does @thm:rgeo-first-variation need $\ell > 0$ for the length?
2. Let $c$ be a closed curve, and let all $c_s$ be closed. Which closed curves are critical for $E$?
3. Compute $L$ and $E$ for $c(t) = (t^2, 0)$, $0 \le t \le 1$, in $\mathbb{R}^2$, and compare $L^2$ with $2E$.
:::
