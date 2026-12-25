---
title: The mean value property
---

A holomorphic function has at the centre of a circle the mean of its values on the circle (@prop:cif-mean-value). Real parts of holomorphic functions inherit this, and so do harmonic functions.

## The mean over a circle

::: definition def:harm-mean-value-property (Mean value property)
A continuous function $u \colon U \to \mathbb{R}$ on an open set $U$ has the **mean value property** when each $a \in U$ has a radius $\rho_a > 0$ such that
$$ u(a) = \frac{1}{2\pi} \int_0^{2\pi} u(a + re^{it}) \, dt \qquad \text{for } 0 < r < \rho_a . $$ {#eq:harm-mean}
:::

::: lean def:harm-mean-value-property
:::

The definition asks for the mean only on small circles. Harmonic functions have it on all circles that, with their insides, lie in $U$.

::: theorem thm:harm-mean-value (Mean value theorem for harmonic functions)
Let $u$ be harmonic on an open set $U$, and let $\bar D(a, r) \subseteq U$. Then @eq:harm-mean holds for this $r$. In particular $u$ has the mean value property.
:::

::: proof
The closed disc is compact and $U$ is open, so $D(a, R) \subseteq U$ for some $R > r$. By @thm:harm-conjugate-exists there is a holomorphic $f$ on $D(a, R)$ with $\operatorname{Re} f = u$. Take real parts in @eq:cif-mean-value.
:::

::: lean thm:harm-mean-value
:::

@fig:harm-mean-value shows the values of a harmonic function on a circle. They lie above and below the value at the centre, and the areas above and below are equal.

::: figure fig:harm-mean-value {fig=n5-harm-mean-value width=0.6}
The values $u(a + e^{it})$ for $0 \le t \le 2\pi$ of the harmonic function $u = e^x \cos y$ on the unit circle about $a = 0.5 + 0.3i$. The horizontal line is the value $u(a) = e^{0.5} \cos 0.3 \approx 1.575$ at the centre, and the mean of the curve is the same number.
:::

## The maximum principle

::: theorem thm:harm-maximum (Maximum principle)
Let $U$ be a region and $u$ harmonic on $U$.

1. If $u$ has a local maximum or a local minimum at a point of $U$, then $u$ is constant on $U$.
2. If $U$ is bounded and $u$ extends to a continuous function on $\bar U$, then $u$ takes its maximum and its minimum over $\bar U$ at points of the boundary $\partial U$.
:::

::: proof
1. Let $u$ have a local maximum $M = u(a)$, with $u \le M$ on $D(a, \rho)$. For $0 < r < \rho$, @thm:harm-mean-value gives
$$ 0 = \frac{1}{2\pi} \int_0^{2\pi} \big( M - u(a + re^{it}) \big) \, dt . $$
The integrand is continuous and not negative, so it is $0$. Thus $u = M$ on $D(a, \rho)$.

Let $E$ be the set of points of $U$ with a neighbourhood on which $u = M$. It is open, and it contains $a$. Let $b \in U$ be a limit of points of $E$, and take a disc $D(b, s) \subseteq U$. On it $u = \operatorname{Re} f$ for a holomorphic $f$. The disc meets $E$ in a nonempty open set, and there $f' = u_x - iu_y = 0$. By the [[identity-theorem]], $f' = 0$ on $D(b, s)$, so $f$ is constant and $b \in E$. So $E$ is closed in $U$. The region $U$ is connected, so $E = U$. For a local minimum apply this to $-u$.

2. The set $\bar U$ is compact, so $u$ takes its maximum at some point $b$. If $b \in U$, part 1 makes $u$ constant on $U$, and by continuity on $\bar U$. Then the maximum is also taken on $\partial U$, which is not empty since $U$ is bounded. The same holds for the minimum.
:::

::: lean thm:harm-maximum
:::

The proof of part 1 shows more: a harmonic function on a region that is constant on a nonempty open subset is constant. N2 proved part 2 by another method (@prop:hder-no-interior-max).

## The Dirichlet problem

::: definition def:harm-dirichlet-problem (Dirichlet problem)
Let $U$ be a bounded region and $g \colon \partial U \to \mathbb{R}$ continuous. The **Dirichlet problem** for $U$ and $g$ asks for a function $u$ that is continuous on $\bar U$, harmonic on $U$, and equal to $g$ on $\partial U$.
:::

::: lean def:harm-dirichlet-problem
:::

In physics, $g$ is a temperature held fixed on the edge of a plate, and $u$ is the steady temperature inside. Or $g$ is the electric potential on the boundary of a region without charges, and $u$ is the potential inside. @sec:harm-physics returns to these models.

::: corollary cor:harm-uniqueness (Uniqueness for the Dirichlet problem)
The Dirichlet problem for a bounded region has at most one solution.
:::

::: proof
Let $u_1$ and $u_2$ be solutions. Then $w = u_1 - u_2$ is continuous on $\bar U$, harmonic on $U$ and $0$ on $\partial U$. By @thm:harm-maximum its maximum and its minimum over $\bar U$ are $0$. So $w = 0$.
:::

::: lean cor:harm-uniqueness
:::

The corollary also gives stability. If $u_1$ and $u_2$ solve the problem with boundary values $g_1$ and $g_2$, then $|u_1 - u_2| \le \max_{\partial U} |g_1 - g_2|$ on $\bar U$. Small errors in the boundary values give small errors inside.

Existence is harder. For the disc, @sec:harm-dirichlet writes the solution as an integral. For a general bounded region the problem can fail to have a solution. The punctured disc $0 < |z| < 1$ is an example: @exr:harm-perron asks you to show this, and to see when the method of Perron succeeds.

Boundedness is needed for uniqueness. On the upper half plane, $u = 0$ and $u = \operatorname{Im} z$ are both harmonic and both vanish on the real axis.

::: check chk:harm-mean-value
1. Check @eq:harm-mean for $u = x^2 - y^2$, $a = 0$ and each $r > 0$ by direct integration.
2. Let $u$ be harmonic on $D(0, 2)$ with $u = 3$ on the circle $|z| = 1$. What is $u(0)$? What is $u$ on $D(0, 1)$?
3. Can a nonconstant harmonic function on $D(0, 1)$ take its largest value over $D(0, 1/2)$ at the point $0$?
:::
