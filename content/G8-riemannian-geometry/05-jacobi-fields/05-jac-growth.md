---
title: Curvature and growth
---

## Short geodesics

::: proposition prop:jac-taylor (The first correction)
Let $v, w \in T_pM$ be orthonormal and $K = K(v, w)$. The Jacobi field along $\gamma_v$ with $J(0) = 0$ and $J'(0) = w$ satisfies
$$ |J(t)|^2 = t^2 - \tfrac{1}{3} K t^4 + O(t^5) , \qquad |J(t)| = t - \tfrac{1}{6} K t^3 + O(t^4) . $$ {#eq:jac-taylor}
:::

::: proof
Write $J$ in a parallel frame, so that derivatives of $J$ are derivatives of its components. By @eq:jac-equation $J''(0) = -R_\gamma J(0) = 0$. One more derivative gives $J''' = -R_\gamma' J - R_\gamma J'$, where $R_\gamma'$ is the derivative of the matrix. So $J'''(0) = -R_\gamma w$, with $R_\gamma$ at $t = 0$. Taylor's formula is $J(t) = tw - \frac{t^3}{6} R_\gamma w + O(t^4)$, and
$$ |J(t)|^2 = t^2 - \tfrac{2}{6} \, t^4 \langle R_\gamma w, w \rangle + O(t^5) . $$
Here $\langle R_\gamma w, w \rangle = \langle R(w, v)v, w \rangle = K$. The second formula is the square root.
:::

So $K(v, w)$ is the first term by which two geodesics in the plane of $v, w$ spread differently from lines. Integrated over a circle this is @eq:rcur-circle again.

::: figure fig:jac-growth {fig=g8-jac-growth width=1.0}
(a) The length $|J| = \mathrm{sn}_k(t)$ for the constant curvatures $k = -1, -\frac{1}{2}, 0, \frac{1}{2}, 1$, from the highest curve to the lowest. (b) The number $6(t - |J|)/t^3$ for the same curves. For $t \to 0$ it has the limit $k$, as @eq:jac-taylor says.
:::

## Curvature at most zero

::: proposition prop:jac-nonpositive (No conjugate points if $K \le 0$)
Let $\gamma \colon [0, b] \to M$ be a geodesic that is not constant, and suppose that $K(\sigma) \le 0$ for each plane $\sigma$ that contains some $\gamma'(t)$. Then $\gamma(0)$ has no conjugate point along $\gamma$. If $J$ is a Jacobi field with $J(0) = 0$ and $J'(0) = w$, then $|J|$ is a convex function and
$$ |J(t)| \ge t \, |w| \qquad \text{for } 0 \le t \le b . $$ {#eq:jac-growth}
:::

::: proof
Let $w \ne 0$. For each $t$ the number $\langle R_\gamma J, J \rangle$ is $K(J, \gamma')$ times the square of the area of the parallelogram of $J, \gamma'$, or $0$ if the two are dependent. So $\langle R_\gamma J, J \rangle \le 0$, and
$$ \tfrac{1}{2} \big( |J|^2 \big)'' = |J'|^2 + \langle J, J'' \rangle = |J'|^2 - \langle R_\gamma J, J \rangle \ge 0 . $$
Hence $(|J|^2)'$ never decreases. For small $t > 0$ it is positive, because $J = tw + O(t^2)$ in a parallel frame. So $|J|^2$ is strictly increasing, and $J \ne 0$ on $(0, b]$. There is no conjugate point.

On $(0, b]$ the function $|J|$ is smooth with $|J|' = \langle J, J' \rangle / |J|$, and
$$ |J|'' = \frac{|J'|^2 - \langle R_\gamma J, J \rangle}{|J|} - \frac{\langle J, J' \rangle^2}{|J|^3} \ge -\frac{\langle R_\gamma J, J \rangle}{|J|} \ge 0 $$ {#eq:jac-convex}
by the inequality of Cauchy and Schwarz. So $|J|$ is convex. A convex function lies above its tangent at $0$. Since $|J|(0) = 0$ and $|J|/t \to |w|$ for $t \to 0$, this is @eq:jac-growth.
:::

In words: if $K \le 0$, then $\exp_p$ never shortens a vector. With $v \in \mathcal{E}_p$ and $J(1) = d(\exp_p)_v(w)$ the inequality is
$$ | d(\exp_p)_v(w) | \ge |w| . $$ {#eq:jac-expanding}
A later chapter builds on this: on a complete manifold with $K \le 0$ the map $\exp_p$ is a covering.

*The hypothesis is sharp.* In $\mathbb{R}^n$ there is equality for all $t$. On a sphere of any large radius $a$ the curvature $\frac{1}{a^2}$ is as small as you like, but $|J| = a \sin\frac{t}{a} < t$, and at $a\pi$ there is a conjugate point. If there is equality in @eq:jac-growth at $t = b$, then the convex function $|J|$ is $t|w|$ on $[0, b]$. By @eq:jac-convex $\langle R_\gamma J, J \rangle = 0$ there. But the curvature may be negative as near to $\gamma$ as you like (@exr:jac-linear-growth).

The proposition compares $M$ with the flat space. With another constant $k$ in the place of $0$ there are similar bounds by $\mathrm{sn}_k$, from above and from below. They are the subject of the chapter on comparison.

::: check chk:jac-growth
1. Estimate the distance at $t = \frac{1}{2}$ of two unit speed geodesics with the angle $0.01$ if $K = 4$ at the start.
2. Let $K \le 0$ and let $J$ be a Jacobi field with $J(0) = 0$ and $|J(1)| = 3$. What does convexity say about $|J(2)|$?
3. Where does the proof of @prop:jac-nonpositive use $J(0) = 0$?
:::
