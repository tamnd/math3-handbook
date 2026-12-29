---
title: Polars and the bipolar theorem
---

The dual cone of C4 (@def:cvxs-dual-cone) and the polar set of N7 (@def:wtop-polar) are two cases of one construction. In this section $(X, Y)$ is a dual pair (@def:csep-dual-pair), and closures in $X$ and $Y$ are taken in $\sigma(X, Y)$ and $\sigma(Y, X)$.

## Polars

Take the half-line $A = \{ (t, 0) : t \ge 0 \}$ in $\mathbb{R}^2$. The vectors $y$ with $\langle a, y \rangle \le 1$ for each $a \in A$ are those with $t y_1 \le 1$ for each $t \ge 0$, so they form the half-plane $y_1 \le 0$. The vectors $x$ with $\langle x, y \rangle \le 1$ on this half-plane satisfy $x_2 = 0$ and $x_1 \ge 0$, and they form $A$ again.

A cone in a vector space is a nonempty set $K$ with $t K \subseteq K$ for each $t \ge 0$. So $0 \in K$.

::: definition def:csep-polar (One-sided polar, polar cone) {lean="none: Mathlib has the absolute polar as LinearMap.polar, and the one-sided polar is left to a later pass"}
Let $(X, Y)$ be a dual pair, and let $A \subseteq X$. The one-sided polar of $A$ is
$$ A^\circ = \{ y \in Y : \langle a, y \rangle \le 1 \text{ for each } a \in A \} . $$
For a cone $K \subseteq X$, the **polar cone** $K^-$ and the dual cone $K^*$ are
$$ K^- = \{ y \in Y : \langle k, y \rangle \le 0 \text{ for each } k \in K \} , \qquad K^* = -K^- . $$
The polars of subsets of $Y$ are subsets of $X$, defined in the same way, and $A^{\circ\circ} = (A^\circ)^\circ$.
:::

For $X = Y = \mathbb{R}^n$ the cone $K^*$ is the dual cone of @def:cvxs-dual-cone. The polar set of N7 is the absolute polar $\{ f \in X^* : \lvert f(x) \rvert \le 1 \text{ for } x \in A \}$. It is the one-sided polar of $A \cup (-A)$, and the two polars agree when $A = -A$. In this chapter $A^\circ$ means the one-sided polar.

For a cone $K$ the one-sided polar is the polar cone, $K^\circ = K^-$ (@exr:csep-polar-of-cone). Each polar is convex, contains $0$, and is closed, as an intersection of closed half-spaces. The polar reverses inclusions, and $A \subseteq A^{\circ\circ}$.

## The bipolar theorem

The **bipolar theorem** finds the set $A^{\circ\circ}$.

::: theorem thm:csep-bipolar (Bipolar theorem) {lean="none: the one-sided bipolar theorem is left to a later pass"}
Let $(X, Y)$ be a dual pair, and let $A \subseteq X$. Then $A^{\circ\circ}$ is the closure of $\operatorname{conv}(A \cup \{ 0 \})$ in $\sigma(X, Y)$.
:::

::: proof
Let $D$ be this closure. The set $A^{\circ\circ}$ contains $A$ and $0$, and it is convex and closed in $\sigma(X, Y)$. So $D \subseteq A^{\circ\circ}$.

Conversely let $x_0 \notin D$. Apply part 2 of @thm:csep-separation in $X$ with $\sigma(X, Y)$ to the compact set $\{ x_0 \}$ and the closed convex set $D$. It gives a continuous linear functional with a larger value at $x_0$ than on $D$. By @thm:csep-dual-pair it is $\langle \cdot , y \rangle$ for some $y \in Y$. So $\beta = \sup_D \langle \cdot , y \rangle < \langle x_0, y \rangle$, and $\beta \ge 0$ since $0 \in D$. Choose $\gamma$ with $\beta < \gamma < \langle x_0, y \rangle$. Then $\gamma > 0$, and $\langle a, y / \gamma \rangle \le \beta / \gamma < 1$ for each $a \in A$. So $y / \gamma \in A^\circ$. But $\langle x_0, y / \gamma \rangle > 1$, so $x_0 \notin A^{\circ\circ}$.
:::

For a cone $K$ the set $\operatorname{conv} K$ is the convex cone that $K$ generates. So $K^{--}$ is the closed convex cone that $K$ generates, and $K^{--} = K$ for a closed convex cone $K$. Since $(-L)^- = -(L^-)$, also $K^{**} = K^{--}$. This extends @prop:cvxs-bidual-cone from $\mathbb{R}^n$ to any dual pair.

@fig:csep-polar shows a set $A$ of three points of $\mathbb{R}^2$ whose convex hull does not contain $0$. Each point $a$ gives a half-plane $\langle a, y \rangle \le 1$, and $A^\circ$ is the unbounded region cut out by the three half-planes.

::: figure fig:csep-polar {fig=c17-csep-polar width=0.95}
Left: the points $p_1 = (\frac32, \frac12)$, $p_2 = (\frac12, \frac32)$ and $p_3 = (-1, \frac12)$ of $A$, the origin, and the convex hull of $A$ and $0$, which is $A^{\circ\circ}$. Right: the polar $A^\circ$, cut off by the window. It is unbounded, since $0$ is on the boundary of the hull. Its two corners are $(\frac12, \frac12)$ and $(-\frac47, \frac67)$.
:::

1. Subspaces. For a subspace $M$ of $X$, $M^\circ = M^- = \{ y : \langle m, y \rangle = 0 \text{ for } m \in M \}$, the annihilator. The bipolar theorem gives $M^{\circ\circ} = \overline{M}$.
2. Balls. For $1 < p < \infty$, the dual pair $(\ell^p, \ell^q)$ and the closed unit ball $A$ of $\ell^p$, the polar $A^\circ$ is the closed unit ball of $\ell^q$. Indeed $\sup_{a \in A} \langle a, y \rangle = \lVert y \rVert_q$ by Hölder's inequality and @prop:refl-holder-norm.
3. A disk with $0$ on its boundary. Let $A = \{ x \in \mathbb{R}^2 : \lVert x - e_1 \rVert \le 1 \}$. Then $\sup_A \langle \cdot , y \rangle = y_1 + \lVert y \rVert$, and $A^\circ$ is the set $y_1 + \lVert y \rVert \le 1$. Squaring $\lVert y \rVert \le 1 - y_1$ gives $y_1 \le \frac12 (1 - y_2^2)$, the region to the left of a parabola. Again $0$ on the boundary of $A$ makes the polar unbounded.
4. Nonnegative functions. Let $1 \le p < \infty$, $X = L^p[0, 1]$, $Y = L^q[0, 1]$ with $\langle u, v \rangle = \int_0^1 u v \, dt$, and $K = \{ u : u \ge 0 \text{ a.e.} \}$. Then $K^- = \{ v : v \le 0 \text{ a.e.} \}$. Indeed, if $v \in K^-$ and $E = \{ v > 0 \}$ had positive measure, then $u = 1_E$ would give $\langle u, v \rangle > 0$. So $K^*$ is the cone of the nonnegative functions in $L^q$.

## Support functions

The polar of a set records one level set of a function on $Y$. The whole function carries more information.

::: proposition prop:csep-support-function (Support functions) {lean="none: Mathlib has no support function"}
Let $(X, Y)$ be a dual pair, and let $A \subseteq X$ be nonempty. Its support function is $\sigma_A(y) = \sup_{a \in A} \langle a, y \rangle$, with values in $(-\infty, \infty]$.

1. $\sigma_A(t y) = t \sigma_A(y)$ for $t > 0$, $\sigma_A(y + y') \le \sigma_A(y) + \sigma_A(y')$, and $\sigma_A = \sigma_{\overline{\operatorname{conv}}\, A}$, where the closure is taken in $\sigma(X, Y)$.
2. $A^\circ = \{ y : \sigma_A(y) \le 1 \}$.
3. The closure of $\operatorname{conv} A$ is $\{ x : \langle x, y \rangle \le \sigma_A(y) \text{ for each } y \in Y \}$. In particular two closed convex sets with the same support function are equal.
:::

::: proof
Part 1. A supremum of linear functions is positively homogeneous and subadditive. A convex combination of points of $A$ gives at most the largest of their values, and a limit of a net gives at most the supremum, as $\langle \cdot , y \rangle$ is continuous. Part 2 restates @def:csep-polar.

Part 3. Each point of the closed convex hull $D$ satisfies the inequalities by part 1. If $x_0 \notin D$, part 2 of @thm:csep-separation and @thm:csep-dual-pair give a $y$ with $\langle x_0, y \rangle > \sup_D \langle \cdot , y \rangle = \sigma_A(y)$.
:::

For a cone $K$ the support function is $0$ on $K^-$ and $\infty$ outside $K^-$. A set that is not convex has the same support function as its closed convex hull, so part 3 needs closed convex sets.

## Calculus of polar cones

::: proposition prop:csep-cone-calculus (Polar cones of sums and intersections) {lean="none: no Lean tie is planned"}
Let $(X, Y)$ be a dual pair, and let $K_1, K_2 \subseteq X$ be convex cones.

1. $(K_1 + K_2)^- = K_1^- \cap K_2^-$.
2. If $K_1$ and $K_2$ are closed in $\sigma(X, Y)$, then $(K_1 \cap K_2)^-$ is the closure of $K_1^- + K_2^-$ in $\sigma(Y, X)$.
:::

::: proof
Part 1. Let $y \in (K_1 + K_2)^-$. For $k_1 \in K_1$ we have $k_1 = k_1 + 0 \in K_1 + K_2$, so $\langle k_1, y \rangle \le 0$, and in the same way for $K_2$. Conversely, if $y \in K_1^- \cap K_2^-$, then $\langle k_1 + k_2, y \rangle \le 0$.

Part 2. Apply part 1 to the cones $K_1^-$ and $K_2^-$ of the dual pair $(Y, X)$. With @thm:csep-bipolar this gives $(K_1^- + K_2^-)^- = K_1^{--} \cap K_2^{--} = K_1 \cap K_2$. Take polar cones once more. The set $K_1^- + K_2^-$ is a convex cone, so @thm:csep-bipolar gives $(K_1 \cap K_2)^- = (K_1^- + K_2^-)^{--} = \overline{K_1^- + K_2^-}$.
:::

The closure in part 2 is necessary. The sum of two closed convex cones need not be closed, even in $\mathbb{R}^3$ (@exr:csep-cones-sum).

::: check chk:csep-polars
1. Find the polar of the square $[-1, 1]^2$ in $\mathbb{R}^2$.
2. Find $K^-$ for $K = \{ x \in \mathbb{R}^2 : x_2 \ge \lvert x_1 \rvert \}$.
3. Let $A = \{ e_1 \}$ in $\mathbb{R}^2$. Find $A^\circ$ and $A^{\circ\circ}$.
:::
