---
title: Blaschke's selection theorem
---

## Bounded sequences of bodies

A bounded sequence of points in $\mathbb{R}^n$ has a convergent subsequence. The same holds for convex bodies, and this is the tool that proves that bodies with extreme properties exist.

::: theorem thm:cbod-blaschke (Selection theorem) {lean="none: Mathlib does not have the selection theorem"}
Let $K_1, K_2, \dots$ be convex bodies in a ball $RB$. Then a subsequence converges in $d_H$ to a convex body $K \subseteq RB$.
:::

This is the **Blaschke selection theorem**.

::: proof
Let $h_j = h_{K_j}$. By @eq:cbod-support-lipschitz each $h_j$ is $R$-Lipschitz, and $|h_j(u)| \le R$ for unit $u$. By @prop:asc-lipschitz-family the restrictions of the $h_j$ to the compact sphere form a bounded, uniformly equicontinuous family. By @thm:asc-arzela-ascoli and @thm:cpt-sequential-equivalence a subsequence, again called $h_j$, converges uniformly on $S^{n-1}$ to a continuous function $g$.

Put $h(x) = |x| \, g(x/|x|)$ for $x \ne 0$ and $h(0) = 0$. Then $h_j(x) = |x| \, h_j(x/|x|) \to h(x)$ for each $x$. The two conditions of @def:cbod-sublinear are equalities and inequalities between finitely many values, so they pass to pointwise limits, and $h$ is sublinear. By @thm:cbod-support, $h = h_K$ for a convex body $K$. Now @prop:cbod-metric gives $d_H(K_j, K) = \max_{S^{n-1}} |h_j - g| \to 0$. Finally $h_K \le R|x|$, so $K \subseteq RB$ by @prop:cbod-support-rules.
:::

So a closed and bounded set of convex bodies is compact, as in the Heine-Borel theorem. A continuous function on such a set has a largest and a least value. Volume is such a function.

## Volume is continuous

::: proposition prop:cbod-volume (Volume is continuous) {lean="none: Mathlib does not have this statement"}
If $K_j \to K$ in $\mathcal{K}^n$, then $\operatorname{vol}(K_j) \to \operatorname{vol}(K)$.
:::

::: proof
Each body is compact, so it is a Borel set. Let $\varepsilon > 0$. For large $j$ we have $K_j \subseteq K + \varepsilon B$. The sets $K + B/k$ decrease to $K$ as $k \to \infty$, since $K$ is closed. Their indicator functions are at most the indicator function of $K + B$. So by @thm:mct-dominated, $\operatorname{vol}(K + B/k) \to \operatorname{vol}(K)$. Hence $\limsup_j \operatorname{vol}(K_j) \le \operatorname{vol}(K)$.

If $\operatorname{vol}(K) = 0$, this is all. Let $\operatorname{vol}(K) > 0$. Then $K$ does not lie in a hyperplane, so its relative interior from @prop:cvxh-relative-interior is an interior. After a translation $\rho B \subseteq K$ with $\rho > 0$, so $h_K(u) \ge \rho$ for unit $u$. Let $0 < \delta < \rho$, and let $j$ be so large that $d_H(K_j, K) \le \delta$. For unit $u$,
$$ \Big( 1 - \frac{\delta}{\rho} \Big) h_K(u) = h_K(u) - \frac{\delta}{\rho} h_K(u) \le h_K(u) - \delta \le h_{K_j}(u) . $$
By homogeneity and @prop:cbod-support-rules, $(1 - \delta/\rho) K \subseteq K_j$. By @thm:cvar-linear, $\operatorname{vol}(K_j) \ge (1 - \delta/\rho)^n \operatorname{vol}(K)$. This holds for each $\delta$, so $\liminf_j \operatorname{vol}(K_j) \ge \operatorname{vol}(K)$.
:::

::: pitfall pit:cbod-volume-interior
A limit of bodies with interior points can be flat. The rectangles $[0, 1] \times [0, 1/j]$ tend to the segment $[0, 1] \times \{0\}$. So the bodies with interior points do not form a closed subset of $\mathcal{K}^n$, and an existence proof must keep the volume away from $0$.
:::

## Bodies with an extreme property

::: example ex:cbod-largest-triangle (A largest triangle in a body)
Let $K$ be a convex body in the plane. The area of the triangle $\operatorname{conv}\{a, b, c\}$ is $\frac12 |\det(b - a, c - a)|$, a continuous function on the compact set $K \times K \times K$. By @thm:extreme-value-rn it has a largest value, so $K$ holds a triangle of largest area. Here compactness of $K$ is enough.
:::

::: example ex:cbod-least-triangle (A least triangle around a body)
Let $K$ be a plane body with $B(z, \rho) \subseteq K$ for some $\rho > 0$, and let $A_0$ be the infimum of the areas of the triangles that hold $K$. Each such triangle has the area at least $\operatorname{vol}(K) > 0$. Take triangles $T_j \supseteq K$ with areas $a_j \to A_0$ and $a_j \le A_0 + 1$.

The corners stay bounded. If $x \in T_j$, then $T_j$ holds the triangle with apex $x$ and with base the diameter of $B(z, \rho)$ orthogonal to $x - z$. This triangle has the area $\rho |x - z|$, so $|x - z| \le (A_0 + 1)/\rho$. By @thm:bolzano-weierstrass-rn the corners of a subsequence converge to three points, with the triangle $T$ as their hull. Then $T_j \to T$ in $d_H$, and $K \subseteq T_j \subseteq T + \varepsilon_j B$ with $\varepsilon_j \to 0$ gives $K \subseteq T$. The area is continuous in the corners, so $T$ has the area $A_0$.
:::

The selection theorem does the same work for whole bodies. A body of constant width means a body with $w_K(u) = 1$ for all unit $u$.

::: example ex:cbod-least-constant-width (A least body of constant width)
Let $\mathcal{W}$ be the set of plane bodies $K$ with $0 \in K$ and $w_K(u) = 1$ for all unit $u$. For $x, y \in K$ and $u = (x - y)/|x - y|$ we have $|x - y| = \langle x - y, u \rangle \le w_K(u) = 1$, so $K \subseteq B$. By @eq:cbod-metric the width $w_K(u)$ is continuous in $K$, and a limit of sets that contain $0$ contains $0$. So $\mathcal{W}$ is closed. By @thm:cbod-blaschke it is compact, and by @prop:cbod-volume the area has a least value on $\mathcal{W}$. The Blaschke-Lebesgue theorem says that the Reuleaux triangle of width $1$ gives this least value (@exr:cbod-blaschke-lebesgue).
:::

::: check chk:cbod-selection

1. Does the sequence of intervals $[0, j]$ in $\mathbb{R}$ have a convergent subsequence?
2. In the proof of @thm:cbod-blaschke, why is the limit $h$ a support function and not only a continuous function?
3. In @ex:cbod-least-triangle, why must the area of the limit triangle be positive?
:::
