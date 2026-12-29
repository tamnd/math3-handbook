---
title: Lagrange multipliers in ordered spaces
---

Minimize $\lvert x \rvert^2$ over the points $x \in \mathbb{R}^2$ with $x_1 + x_2 \ge 2$. With a multiplier $\lambda \ge 0$ for the constraint $2 - x_1 - x_2 \le 0$, the Lagrangian is $\lvert x \rvert^2 + \lambda (2 - x_1 - x_2)$. Its minimum over $x$ is at $x = (\frac{\lambda}{2}, \frac{\lambda}{2})$, with the value $2 \lambda - \frac12 \lambda^2$. The maximum over $\lambda \ge 0$ is $2$, at $\lambda = 2$, the primal value at $(1, 1)$. This is the Lagrange duality of C4 (@thm:kkt-convex-slater). Here the constraint lies in a normed space ordered by a cone.

## Constraints in an ordered space

In this section $X$ is a real vector space and $Z$ is a normed space. Let $K \subseteq Z$ be a convex cone: $K + K \subseteq K$ and $t K \subseteq K$ for $t \ge 0$. Write $a \le_K b$ when $b - a \in K$. The dual cone is $K^* = \{ y \in Z^* : \langle k, y \rangle \ge 0 \text{ for all } k \in K \}$. A map $G \colon X \to Z$ is $K$-convex if
$$ G((1 - \theta) x + \theta x') \le_K (1 - \theta) G(x) + \theta G(x') \qquad (x, x' \in X , \ 0 \le \theta \le 1) . $$
Then $x \mapsto \langle G(x), y \rangle$ is convex for $y \in K^*$. Let $f \colon X \to (-\infty, +\infty]$ be convex. The problem and its Lagrangian are
$$ p = \inf \{ f(x) : G(x) \le_K 0 \} , \qquad L(x, y) = f(x) + \langle G(x), y \rangle \quad (y \in K^*) . $$ {#eq:frdl-lagrange-problem}
A Slater point is an $x_0 \in \operatorname{dom} f$ with $-G(x_0) \in \operatorname{int} K$.

::: theorem thm:frdl-lagrange (Lagrange multipliers in an ordered space) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f$, $G$ and $K$ be as above, with $\operatorname{int} K \ne \emptyset$. Suppose that there is a Slater point, and that $p > -\infty$. Then there is a $\bar y \in K^*$ with
$$ p = \inf_{x \in X} L(x, \bar y) = \max_{y \in K^*} \inf_{x \in X} L(x, y) . $$ {#eq:frdl-lagrange-duality}
For such a $\bar y$, a point $\bar x$ with $G(\bar x) \le_K 0$ is a solution exactly when $L(\bar x, \bar y) = \min_x L(x, \bar y)$ and $\langle G(\bar x), \bar y \rangle = 0$.
:::

::: proof
Perturb the constraint: let $F(x, u) = f(x) + \iota_K(u - G(x))$ on $X \times Z$. Then $F(x, 0) = f(x)$ for feasible $x$, and $F(x, 0) = +\infty$ otherwise.

$F$ is convex. Let $u - G(x)$ and $u' - G(x')$ be in $K$, and let $\bar x$ and $\bar u$ be the points with the weights $1 - \theta$ and $\theta$. Then $\bar u - G(\bar x)$ is the sum of $(1 - \theta)(u - G(x)) + \theta (u' - G(x'))$ and $(1 - \theta) G(x) + \theta G(x') - G(\bar x)$, both in $K$. So the constraint set is convex in $(x, u)$.

The dual. Put $u = G(x) + k$ with $k \in K$. Then
$$ F^*(0, y) = \sup_{x \in \operatorname{dom} f} \Big( \langle G(x), y \rangle - f(x) + \sup_{k \in K} \langle k, y \rangle \Big) . $$
Since $K$ is a cone, $\sup_{k \in K} \langle k, y \rangle$ is $0$ if $-y \in K^*$ and $+\infty$ otherwise. So $F^*(0, -y) = -\inf_x L(x, y)$ for $y \in K^*$, and $F^*(0, -y) = +\infty$ for $y \notin K^*$. The dual problem of @def:frdl-perturbation-function is to maximize $\inf_x L(x, y)$ over $y \in K^*$.

No gap. Let $x_0$ be a Slater point, and take $r > 0$ with $B(-G(x_0), r) \subseteq K$. For $\lVert u \rVert < r$ we get $u - G(x_0) \in K$, so $F(x_0, u) = f(x_0)$. Also $p \le f(x_0) < +\infty$, so $p$ is finite. Part 2 of @thm:frdl-stability gives a dual solution $-\bar y$ with value $p$, and $\bar y \in K^*$. This is @eq:frdl-lagrange-duality.

The conditions. Let $\bar x$ be feasible. Since $-G(\bar x) \in K$ and $\bar y \in K^*$, we have $\langle G(\bar x), \bar y \rangle \le 0$, so
$$ p = \inf_x L(x, \bar y) \le L(\bar x, \bar y) = f(\bar x) + \langle G(\bar x), \bar y \rangle \le f(\bar x) . $$
The point $\bar x$ is a solution exactly when $f(\bar x) = p$, that is, when both inequalities are equalities.
:::

The sufficiency needs no Slater point: if $\bar x$ is feasible, $y \in K^*$, $L(\bar x, y) = \min_x L(x, y)$ and $\langle G(\bar x), y \rangle = 0$, then $f(x) \ge L(x, y) \ge L(\bar x, y) = f(\bar x)$ for every feasible $x$.

The cone $K$ need not be closed, since $K^*$ does not see its closure. The interior of $K$ only makes $F(x_0, \cdot)$ bounded near $0$. For $K = [0, \infty)^m$ in $\mathbb{R}^m$ the theorem is @thm:kkt-convex-slater. In $C(T)$, $T$ compact, the positive cone has interior points, and a multiplier is a positive measure (@exr:frdl-measure-multiplier).

## A problem without a multiplier

In $\ell^2$ the closed convex cone $K = \{ z : z_n \ge 0 \text{ for all } n \}$ has no interior point. Without a Slater point a multiplier can fail to exist, even with no gap.

::: example ex:frdl-no-multiplier (No multiplier in $\ell^2$)
Let $X = \mathbb{R}$, $Z = \ell^2$ and $K$ as above, so that $K^* = K$ when we identify $(\ell^2)^*$ with $\ell^2$. Let $f(x) = -x$ and $G(x) = \big( \frac{x}{n} - \frac{1}{n^2} \big)_{n \ge 1} \in \ell^2$. The map $G$ is affine, so it is $K$-convex. The constraint $G(x) \le_K 0$ says $x \le 1/n$ for all $n$, that is, $x \le 0$ (@fig:frdl-no-multiplier). So $p = 0$, attained at $\bar x = 0$.

For $y \in K$ the two series below converge by Cauchy-Schwarz, and $L(x, y) = x \big( \sum_n \frac{y_n}{n} - 1 \big) - \sum_n \frac{y_n}{n^2}$. So $\inf_x L(x, y) = -\sum_n y_n / n^2$ if $\sum_n y_n / n = 1$, and $-\infty$ otherwise. In the first case some $y_n > 0$, so the value is $< 0$, and $y = N e_N$ gives $-1/N$. Hence $d = 0 = p$, but no $y \in K^*$ attains $d$: there is no Lagrange multiplier.
:::

::: figure fig:frdl-no-multiplier {fig=c17-frdl-no-multiplier width=0.95}
(a) The constraints $x \le 1/n$ of @ex:frdl-no-multiplier for $n = 1, \dots, 8$. Together they leave $x \le 0$. (b) The dual values $-1/N$ of the vectors $y = N e_N$. They tend to the primal value $0$, and none of them reaches it.
:::

::: check chk:frdl-lagrange
Minimize $x_1 + x_2$ over $x \in \mathbb{R}^2$ with $\lvert x \rvert^2 \le 2$. (a) Write $G$ and $K$, and find a Slater point. (b) Compute $\inf_x L(x, y)$ for $y > 0$, and find $\bar y$, $\bar x$ and $p$.
:::
