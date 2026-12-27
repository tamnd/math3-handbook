---
title: Linking
---

The function $\Phi_N$ is at least $\beta$ on the sphere $\Gamma_N$ and at most $0$ on the boundary of the half ball $\Sigma_N$. This section shows that $\Phi_N$ then has a critical point with a value of at least $\beta$. The reason is topological: we cannot pull the half ball off the sphere while its boundary stays below the level $\beta$.

## The idea in three dimensions

Take a height function on $\mathbb{R}^3$, a circle $\Gamma$ and a half disc $\Sigma$ that meets $\Gamma$ in one point. The boundary of $\Sigma$ is a closed curve that is linked with the circle, as two links of a chain. The height is at least $\beta$ on $\Gamma$ and at most $0$ on $\partial\Sigma$. Now let all points run downhill. The curve $\partial\Sigma$ stays below the level $\beta$, so it never touches the circle. Hence it stays linked, and the moving surface always meets $\Gamma$. So at each time some point of the surface has a height of at least $\beta$. A point that runs downhill for a long time and does not get below $\beta$ must pass points where the slope is as small as we like. With enough control at infinity there is then a point where the slope is $0$. This is a **linking argument**. @fig:nsqz-linking shows the two sets.

::: figure fig:nsqz-linking {fig=g16-nsqz-linking width=0.9}
The half ball $\Sigma$, blue, in the space of the directions $E^- \oplus E^0$ and $e$, and the sphere $\Gamma$, orange, in $E^+$. One direction stands for $E^- \oplus E^0$, and two directions stand for $E^+$. The two sets meet in one point, on the axis of $e$. The curve $\partial\Sigma$ and the circle $\Gamma$ are linked.
:::

In our case the spaces have many dimensions. There we use the degree of a map between spheres in place of the picture.

## The gradient flow

Fix $N \ge 1$. Let $\kappa$ and $B_0$ be the numbers
$$ \kappa = \min\Bigl(2\varepsilon,\ 2\pi - 2\varepsilon,\ \frac{2(\pi + \varepsilon)}{M^2}\Bigr) > 0 , \qquad B_0 = \max_{z}|b(z)| , $$ {#eq:nsqz-kappa}
where $b$ is the map with compact support of @lem:nsqz-bounds. They do not depend on $N$. Write $Qz = 2(\pi + \varepsilon)(\mu_1z_1, \dots, \mu_nz_n)$, so that $\nabla K(z) = Qz + b(z)$.

::: lemma lem:nsqz-gap (No resonance at infinity) {lean="none: depends on the constants of the extended function"}
For each $x \in E_N$ we have $\lVert ix' - Qx \rVert_2 \ge \kappa\lVert x \rVert_2$, and
$$ \kappa\lVert x \rVert_2 \le B_0 + \sqrt{2\pi N}\,\lVert \nabla\Phi_N(x) \rVert . $$ {#eq:nsqz-coercive}
In particular $\lVert x \rVert_2 \le B_0/\kappa$ if $x$ is a critical point of $\Phi_N$.
:::

::: proof
The map $x \mapsto ix' - Qx$ multiplies the coordinate $j$ of the coefficient $x_k$ by $2\pi k - 2(\pi + \varepsilon)\mu_j$. For $j = 1$ this number is $2\pi(k - 1) - 2\varepsilon$. Its absolute value is $2\varepsilon$ for $k = 1$. It is at least $2\pi - 2\varepsilon$ for $k \ge 2$, and at least $2\pi$ for $k \le 0$. For $j \ge 2$ we have $2(\pi + \varepsilon)\mu_j \le \frac12(\pi + \varepsilon) < \pi$, since $M \ge 2$. So the absolute value is $2(\pi + \varepsilon)/M^2$ for $k = 0$ and more than $\pi$ for $k \ne 0$. The number $\kappa$ is at most $\pi$, since $2\varepsilon$ and $2\pi - 2\varepsilon$ have the sum $2\pi$. So all the absolute values are at least $\kappa$, and @eq:nsqz-parseval gives the first claim.

Let $w = \nabla\Phi_N(x)$. By @eq:nsqz-gradient the loop $ix' - P_N(\nabla K(x))$ has the coefficients $2\pi|k|w_k$ for $k \ne 0$ and $w_0$ for $k = 0$. Its norm satisfies
$$ \lVert ix' - P_N(\nabla K(x)) \rVert_2^2 = |w_0|^2 + \sum_{k \ne 0}2\pi|k| \cdot 2\pi|k||w_k|^2 \le 2\pi N\lVert w \rVert^2 . $$
Since $Qx \in E_N$, we have $P_N(\nabla K(x)) = Qx + P_N(b(x))$, and $\lVert P_N(b(x)) \rVert_2 \le \lVert b(x) \rVert_2 \le B_0$. So $\kappa\lVert x \rVert_2 \le \lVert ix' - Qx \rVert_2 \le B_0 + \sqrt{2\pi N}\lVert w \rVert$. At a critical point $w = 0$.
:::

The lemma replaces compactness. For large loops the equation is nearly the linear equation $ix' = Qx$. Its solutions turn with the frequency $1 + \varepsilon/\pi$ in the first coordinate, and slower in the others, and no such solution except $0$ closes after the time $1$.

The function $\Phi_N$ is smooth on $E_N$, since we may differentiate $\int K(x(t))\,dt$ under the integral. Consider the equation
$$ \frac{dx}{d\tau} = -\nabla\Phi_N(x) \qquad \text{on } E_N . $$ {#eq:nsqz-flow}
Its field is smooth. By @eq:nsqz-gradient and $\lVert x \rVert_2 \le \lVert x \rVert$ its length satisfies
$$ \lVert \nabla\Phi_N(x) \rVert \le \lVert x \rVert + \lVert \nabla K(x) \rVert_2 \le \bigl(1 + 2(\pi + \varepsilon)\bigr)\lVert x \rVert + B_0 . $$
So by @prop:exu-linear-growth all solutions exist for all times $\tau$. Let $\varphi_\tau(x)$ be the solution that starts at $x$. By @cor:dep-ck it is continuous in $(\tau, x)$. Along it
$$ \frac{d}{d\tau}\Phi_N(\varphi_\tau(x)) = -\lVert \nabla\Phi_N(\varphi_\tau(x)) \rVert^2 \le 0 . $$ {#eq:nsqz-descent}

## The half ball meets the sphere at all times

::: lemma lem:nsqz-intersection (Intersection) {lean="none: the proof uses the degree of a map of spheres, which this library has not defined yet"}
For each $\tau \ge 0$ the sets $\varphi_\tau(\Sigma_N)$ and $\Gamma_N$ have a common point.
:::

::: proof
Let $V = E_N^- \oplus E^0 \oplus \mathbb{R}$. On $V$ we use the norm $(\lVert y \rVert^2 + s^2)^{1/2}$. We regard $\Sigma_N$ as the set of the points $(y, s) \in V$ with $\lVert y \rVert \le \rho$ and $0 \le s \le \rho$. For $x \in \Sigma_N$ and $0 \le \sigma \le \tau$ put
$$ F_\sigma(x) = \bigl(\varphi_\sigma(x)^- + \varphi_\sigma(x)^0 ,\ \lVert \varphi_\sigma(x)^+ \rVert - \sqrt{2\pi S_0}\bigr) \in V . $$ {#eq:nsqz-degree-map}
This is continuous in $(\sigma, x)$, and $F_\sigma(x) = 0$ exactly if $\varphi_\sigma(x) \in \Gamma_N$. We must find a zero of $F_\tau$.

*On the boundary there is no zero.* For $x \in \partial\Sigma_N$ and each $\sigma \ge 0$, @lem:nsqz-linking-values and @eq:nsqz-descent give $\Phi(\varphi_\sigma(x)) \le \Phi(x) \le 0 < \beta$. On $\Gamma_N$ we have $\Phi \ge \beta$. So $\varphi_\sigma(x) \notin \Gamma_N$.

*The time $0$.* Here $F_0(y, s) = (y, \sqrt{2\pi}(s - \sqrt{S_0}))$. This is $A(x - p)$ with the point $p = (0, \sqrt{S_0})$ and an invertible linear map $A$ of $V$. Since $C > 2\pi$, we have $S_0 < \frac14$. Since $\nu \le \frac12$, we have $\rho^2 \ge 2(\pi + \varepsilon) > 1$. So $0 < \sqrt{S_0} < \rho$, and $p$ is an interior point of $\Sigma_N$.

*Spheres.* The set $\Sigma_N$ is compact and convex, and $p$ is in its interior. So each ray from $p$ meets $\partial\Sigma_N$ in exactly one point. Let $S$ be the unit sphere of $V$. The map $x \mapsto (x - p)/\lVert x - p \rVert$ from $\partial\Sigma_N$ to $S$ is continuous and bijective between compact spaces, so its inverse $\vartheta \colon S \to \partial\Sigma_N$ is continuous. The dimension of $V$ is $2nN + 2n + 1 \ge 5$, so $S$ is a sphere of the dimension $4$ or more. By the first step the maps
$$ G_\sigma = \frac{F_\sigma \circ \vartheta}{\lVert F_\sigma \circ \vartheta \rVert} \colon S \to S , \qquad 0 \le \sigma \le \tau , $$
are a homotopy from $G_0$ to $G_\tau$. The map $G_0$ is $v \mapsto Av/\lVert Av \rVert$. This is a homeomorphism of $S$, with the inverse $w \mapsto A^{-1}w/\lVert A^{-1}w \rVert$. So $\deg G_0 = \pm 1$, and $\deg G_\tau = \deg G_0$ (@thm:cell-degree-properties, parts 4 and 2).

*The contradiction.* Suppose that $F_\tau$ has no zero on $\Sigma_N$. For $0 \le \lambda \le 1$ the point $p + \lambda(\vartheta(v) - p)$ lies in $\Sigma_N$. So
$$ (\lambda, v) \mapsto \frac{F_\tau(p + \lambda(\vartheta(v) - p))}{\lVert F_\tau(p + \lambda(\vartheta(v) - p)) \rVert} $$
is a homotopy from a constant map to $G_\tau$. A constant map is not onto, so its degree is $0$ (part 3 of the same theorem), and $\deg G_\tau = 0$. This is a contradiction.
:::

@fig:nsqz-flow shows the lemma for a function on a plane.

::: figure fig:nsqz-flow {fig=g16-nsqz-flow width=0.95}
The flow @eq:nsqz-flow for the model $\Phi(y, s) = 3s^2 - 2s^3 - 3y^2$ on a plane, at the times $0$, $.04$ and $.08$. Blue: the image of the set $0 \le s \le 1.6$, $|y| \le 1.3$, which stands for $\Sigma$. Orange: the two points $(0, \pm\frac12)$, which stand for $\Gamma$. Gray: the part of $\{ \Phi \ge \frac12 \}$ with $s > 0$. The boundary runs down and never meets the gray set, so the image still contains the upper point. The black dot is the critical point $(0, 1)$.
:::

## Critical points

::: proposition prop:nsqz-critical-points (Critical points with bounds that do not depend on $N$) {lean="none: the proof uses the degree of a map of spheres, which this library has not defined yet"}
For each $N \ge 1$ the function $\Phi_N$ has a critical point $x_N \in E_N$ with
$$ \beta \le \Phi(x_N) \le \pi\rho^2 . $$ {#eq:nsqz-critical-value}
:::

::: proof
Let $A = \{ x \in E_N : \beta \le \Phi_N(x) \le \pi\rho^2 \}$, and suppose that $A$ contains no critical point.

*The gradient is bounded below.* We claim that there is an $\eta > 0$ with $\lVert \nabla\Phi_N \rVert \ge \eta$ on $A$. Otherwise there are points $x^{(i)} \in A$ with $\nabla\Phi_N(x^{(i)}) \to 0$. By @eq:nsqz-coercive the numbers $\lVert x^{(i)} \rVert_2$ are bounded. The space $E_N$ has a finite dimension, so a subsequence converges to a point $x \in E_N$. Since $A$ is closed and $\nabla\Phi_N$ is continuous, $x \in A$ and $\nabla\Phi_N(x) = 0$. This contradicts the assumption.

*The flow takes too long.* Take $\tau > \pi\rho^2/\eta^2$. By @lem:nsqz-intersection there is an $x \in \Sigma_N$ with $\varphi_\tau(x) \in \Gamma_N$, so $\Phi(\varphi_\tau(x)) \ge \beta$. Also $\Phi(x) \le \pi\rho^2$ by @lem:nsqz-linking-values. The value falls along the flow, so $\varphi_\sigma(x) \in A$ for $0 \le \sigma \le \tau$. By @eq:nsqz-descent
$$ \Phi(\varphi_\tau(x)) \le \pi\rho^2 - \eta^2\tau < 0 < \beta . $$
This is a contradiction.
:::

The number $\eta$ may depend on $N$, and so may the time $\tau$. This does no harm, since the result @eq:nsqz-critical-value contains neither of them. A bound of the value from both sides is what we carry to the limit.

::: check chk:nsqz-linking
1. Why does the proof need the flow of $-\nabla\Phi_N$ and not that of $+\nabla\Phi_N$?
2. What goes wrong in @lem:nsqz-gap if the slope at infinity is $2\pi$ instead of $\pi + \varepsilon$?
3. The function $\Phi(y, s) = e^{-s} - y^2$ on $\mathbb{R}^2$ has no critical point. Is its gradient bounded below by a positive number on the strip $\frac12 \le \Phi \le 1$?
4. Which dimension has the sphere $S$ in the proof of @lem:nsqz-intersection for $n = 2$ and $N = 3$?
:::
