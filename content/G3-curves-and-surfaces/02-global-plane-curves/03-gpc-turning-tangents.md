---
title: The theorem of turning tangents
---

The figure eight crosses itself and has index $0$, and the limaçon crosses itself and has index $2$. A curve that does not cross itself turns exactly once. This is the **theorem of turning tangents**, which Hopf proved in 1935 with a short argument on secants. It is the plane case of the Gauss-Bonnet theorem of Chapter 10, and Chapter 9 uses the form for curves with corners.

A closed curve $\boldsymbol{\beta}$ of length $L$, extended with period $L$, is a [[simple-closed-curve|simple closed curve]], as in N2, if $\boldsymbol{\beta}(s_1) = \boldsymbol{\beta}(s_2)$ only when $s_1 - s_2$ is a multiple of $L$. By the Jordan curve theorem (@thm:jordan-curve) its trace bounds a region, its interior.

::: theorem thm:gpc-hopf (Theorem of turning tangents)
A simple closed regular plane curve of class $C^1$ has the rotation index $1$ or $-1$.
:::

The proof looks at all the secants of the curve at once. Let $\boldsymbol{\beta}$ have unit speed and period $L$, and let
$$ \Delta = \{ (s_1, s_2) : 0 \le s_1 \le s_2 \le L \} $$
be a closed triangle. On it, define the [secant map]{.idx} $\boldsymbol{\psi} : \Delta \to S^1$ by
$$ \boldsymbol{\psi}(s_1, s_2) = \begin{cases} \mathbf{T}(s_1) & \text{if } s_1 = s_2 , \\ -\mathbf{T}(0) & \text{if } (s_1, s_2) = (0, L) , \\ \dfrac{\boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1)}{\lVert \boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1) \rVert} & \text{otherwise.} \end{cases} $$ {#eq:gpc-secant}
In the third case $0 < s_2 - s_1 < L$, so the denominator is not $0$ because the curve is simple.

::: lemma lem:gpc-secant (The secant map is continuous)
For a simple closed regular plane curve of class $C^1$, the map $\boldsymbol{\psi}$ is continuous on $\Delta$.
:::

::: proof
For all $s_1, s_2 \in \mathbb{R}$ put
$$ \mathbf{m}(s_1, s_2) = \int_0^1 \mathbf{T}\big(s_1 + u(s_2 - s_1)\big)\,du . $$
The integrand is continuous in $(s_1, s_2, u)$, so $\mathbf{m}$ is continuous. By the fundamental theorem of calculus $\boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1) = (s_2 - s_1)\,\mathbf{m}(s_1, s_2)$, and $\mathbf{m}(s, s) = \mathbf{T}(s)$.

On $\Delta$ minus the corner $(0, L)$, the vector $\mathbf{m}$ is not $\mathbf{0}$: off the diagonal because the curve is simple, and on the diagonal because $\mathbf{T}$ is a unit vector. There $\boldsymbol{\psi} = \mathbf{m}/\lVert \mathbf{m} \rVert$, which is continuous. Near the corner we use the period. For $(s_1, s_2) \in \Delta$ near $(0, L)$ but not equal to it, $0 < s_1 + L - s_2$ is small, and
$$ \boldsymbol{\beta}(s_2) - \boldsymbol{\beta}(s_1) = -\big( \boldsymbol{\beta}(s_1 + L) - \boldsymbol{\beta}(s_2) \big) = -(s_1 + L - s_2)\,\mathbf{m}(s_2, s_1 + L) . $$
So $\boldsymbol{\psi} = -\mathbf{m}(s_2, s_1 + L)/\lVert \mathbf{m}(s_2, s_1 + L) \rVert$ there. As $(s_1, s_2) \to (0, L)$ this tends to $-\mathbf{m}(L, L)/1 = -\mathbf{T}(L) = -\mathbf{T}(0)$, the value at the corner.
:::

::: proof (Proof of @thm:gpc-hopf)
The second coordinate $y$ of $\boldsymbol{\beta}$ takes its minimum at some parameter (@thm:extreme-value). By part 3 of @thm:gpc-rotation-integer we may start the curve there, so $y(s) \ge y(0)$ for all $s$. Then $y'(0) = 0$ and $\mathbf{T}(0) = \pm\mathbf{e}_1$. If $\mathbf{T}(0) = -\mathbf{e}_1$, reflect the curve in the $y$-axis. This changes the sign of the index (@exr:gpc-reflection-sign), keeps the curve simple and keeps the lowest point. So we may assume $\mathbf{T}(0) = \mathbf{e}_1$.

By @lem:gpc-secant and @thm:gpc-lifting, $\boldsymbol{\psi}$ has an angle function $\Psi$ on $\Delta$ with $\Psi(0, 0) = 0$. On the diagonal, $s \mapsto \Psi(s, s)$ is an angle function of $\mathbf{T}$, so
$$ 2\pi n_{\boldsymbol{\beta}} = \Psi(L, L) - \Psi(0, 0) = \big( \Psi(0, L) - \Psi(0, 0) \big) + \big( \Psi(L, L) - \Psi(0, L) \big) . $$
We follow the other two edges of the triangle, as in @fig:gpc-secant.

On the edge $s_1 = 0$, the vector $\boldsymbol{\psi}(0, s_2)$ points from the lowest point $\boldsymbol{\beta}(0)$ to $\boldsymbol{\beta}(s_2)$, so its second coordinate is at least $0$. Thus $\sin\Psi(0, s_2) \ge 0$ for all $s_2$. The continuous function $s_2 \mapsto \Psi(0, s_2)$ starts at $0$ and cannot pass through a value with negative sine. So it stays in $[0, \pi]$, by the intermediate value theorem. It ends at an angle of $\boldsymbol{\psi}(0, L) = -\mathbf{e}_1$, which is $\pi$. So $\Psi(0, L) = \pi$.

On the edge $s_2 = L$, the vector $\boldsymbol{\psi}(s_1, L)$ points from $\boldsymbol{\beta}(s_1)$ to $\boldsymbol{\beta}(L) = \boldsymbol{\beta}(0)$, the lowest point, so its second coordinate is at most $0$. Thus $s_1 \mapsto \Psi(s_1, L)$ starts at $\pi$, stays in $[\pi, 2\pi]$, and ends at an angle of $\boldsymbol{\psi}(L, L) = \mathbf{e}_1$, which is $2\pi$.

Together, $2\pi n_{\boldsymbol{\beta}} = \pi + \pi$, so $n_{\boldsymbol{\beta}} = 1$. Before the reflection, the index was $1$ or $-1$.
:::

::: figure fig:gpc-secant {fig=g3-gpc-secant width=1.0}
Hopf's proof. Left: a simple closed curve that starts at its lowest point $\boldsymbol{\beta}(0)$, with secants from $\boldsymbol{\beta}(0)$, which all point into the upper half plane. Right: the triangle $\Delta$. On the diagonal $\boldsymbol{\psi}$ is the tangent, on the left edge its angle grows from $0$ to $\pi$, and on the top edge from $\pi$ to $2\pi$.
:::

The sign of the index tells the direction. A simple closed curve has index $1$ when it runs counterclockwise, with its interior on the left, as the positively oriented boundary of N2 (@thm:green-general). We do not prove this. Only simplicity and class $C^1$ were used. In particular the proof does not use the Jordan curve theorem.

## Curves with corners

The boundary of a polygon or of a region on a surface often has corners. The theorem extends to such curves when the turn at each corner is counted.

Let $\boldsymbol{\beta} : [0, L] \to \mathbb{R}^2$ be a simple closed curve that is regular and of class $C^1$ on each piece $[s_{i-1}, s_i]$ of a partition $0 = s_0 < s_1 < \dots < s_k = L$. At the corner $\boldsymbol{\beta}(s_i)$ the curve arrives with the unit tangent $\mathbf{T}^-_i$, the one of the piece before, and leaves with $\mathbf{T}^+_i$, the one of the piece after. At $s_k = L$ the piece after is the first one. If $\mathbf{T}^+_i \ne -\mathbf{T}^-_i$, the [exterior angle]{.idx} at the corner is the number $\varepsilon_i \in (-\pi, \pi)$ with $\mathbf{T}^+_i = \mathbf{e}(\alpha + \varepsilon_i)$ for an angle $\alpha$ of $\mathbf{T}^-_i$. It is positive when the curve turns left at the corner. A corner with $\mathbf{T}^+_i = -\mathbf{T}^-_i$ is a cusp, where the curve turns back. @fig:gpc-piecewise shows a curve with three corners.

::: theorem thm:gpc-hopf-piecewise (Turning tangents for curves with corners)
Let $\boldsymbol{\beta}$ be a simple closed curve, regular and of class $C^1$ on each of its pieces, with no cusps. Let $\theta_i$ be an angle function of $\mathbf{T}$ on the $i$-th piece and $\varepsilon_i$ the exterior angle at its end. Then
$$ \sum_{i=1}^{k} \big( \theta_i(s_i) - \theta_i(s_{i-1}) \big) + \sum_{i=1}^{k} \varepsilon_i = \pm 2\pi . $$ {#eq:gpc-hopf-piecewise}
If the pieces are of class $C^2$, the first sum is $\int_0^L \kappa_s\,ds$.
:::

The left side is a multiple of $2\pi$ for the same reason as before: it follows the tangent from $\mathbf{T}(0)$ through all the pieces and corners back to $\mathbf{T}(0)$. Hopf's proof works with one change. On the diagonal of $\Delta$ the secant map has a jump at each corner, so one replaces each corner point by the arc of $S^1$ from $\mathbf{T}^-_i$ to $\mathbf{T}^+_i$ of angle $\varepsilon_i$. Hopf treats corners in this way in his paper [@hopf1935, Nr. 4]. Another proof rounds off each corner by a small arc and applies @thm:gpc-hopf to the rounded curve (@exr:gpc-rounded-triangle).

::: example ex:gpc-polygon-angles (The angles of a polygon)
For a convex polygon run counterclockwise, the pieces are segments with constant $\theta_i$, so the first sum in @eq:gpc-hopf-piecewise is $0$, and the exterior angles add up to $2\pi$. The exterior angle at a corner is $\pi$ minus the interior angle $\alpha_i$. So $k\pi - \sum \alpha_i = 2\pi$, and the interior angles of a convex $k$-gon add up to $(k - 2)\pi$. For a triangle this is $\pi$.
:::

::: figure fig:gpc-piecewise {fig=g3-gpc-piecewise width=0.7}
A curvilinear triangle bounded by two circular arcs and a segment, run counterclockwise. At each corner the arrows give $\mathbf{T}^-_i$ and $\mathbf{T}^+_i$, and the arc marks the exterior angle $\varepsilon_i$. The turning of the tangent along the arcs and the three exterior angles add up to $2\pi$.
:::

The sum in @eq:gpc-hopf-piecewise appears again in Chapter 9, for curves on a surface, where the turning of the tangent is measured by the geodesic curvature and an extra term with the Gauss curvature appears.

::: check chk:gpc-turning-tangents
1. Which step of Hopf's proof fails for the figure eight, which has index $0$?
2. A simple closed curve of class $C^2$ has $\kappa_s > 0$ everywhere. Show that it has the rotation index $1$.
3. Find the exterior angles of a square run clockwise, and check @eq:gpc-hopf-piecewise.
:::
