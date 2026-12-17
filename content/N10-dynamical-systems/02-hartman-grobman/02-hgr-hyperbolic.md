---
title: Hyperbolic fixed points
---

Near a fixed point $p$ a $C^1$ map is close to its derivative: $f(p + y) = p + Df(p) y + o(|y|)$. This section asks when the derivative decides what the orbits near $p$ do, and answers in the simplest case, where it contracts.

## The definition

::: definition def:hgr-hyperbolic-fixed-point (Hyperbolic fixed point)
Let $f$ be a $C^1$ map from an open set $U \subseteq \mathbb{R}^n$ to $\mathbb{R}^n$ with a fixed point $p$, and let $A = Df(p)$ be invertible. The point $p$ is a **hyperbolic fixed point** if $A$ is a hyperbolic linear map (@def:hgr-hyperbolic-linear). A periodic point $p$ of prime period $k$ is a hyperbolic periodic point if it is a hyperbolic fixed point of $f^k$.
:::

A hyperbolic fixed point is a *sink* if every eigenvalue of $A$ has modulus less than $1$, a *source* if every eigenvalue has modulus greater than $1$, and a *saddle* otherwise. In dimension one, $A = f'(p)$, and the sinks and sources are the attracting and repelling fixed points of @thm:orb-attracting and @prop:orb-repelling with $f'(p) \ne 0$. The neutral fixed points of @sec:orb-cobweb are the ones that are not hyperbolic. By @prop:orb-cycle-derivative, $D(f^k)(p) = Df(f^{k-1}(p)) \cdots Df(f(p)) \, Df(p)$, and the matrices for the different points of a cycle are conjugate by the chain rule, so all the points of a cycle are hyperbolic or none is.

::: example ex:hgr-henon (The fixed points of the Hénon map)
Hénon's map [@henon1976] is
$$ H(x, y) = (1 - a x^2 + y, \ b x) , $$ {#eq:hgr-henon}
with $a = 1.4$ and $b = 0.3$. A fixed point has $y = bx$ and $a x^2 + (1 - b) x - 1 = 0$, so
$$ x = \frac{-(1 - b) \pm \sqrt{(1 - b)^2 + 4a}}{2a} , $$
that is $x_+ = 0.6314$ and $x_- = -1.1314$. The derivative is the matrix with rows $(-2ax, 1)$ and $(b, 0)$, with trace $-2ax$ and determinant $-b$. At $p_+ = (0.6314, 0.1894)$ its eigenvalues are $-1.9237$ and $0.1559$, so $p_+$ is a saddle, with a reflection on the unstable side. At $p_- = (-1.1314, -0.3394)$ they are $3.2598$ and $-0.0920$, and $p_-$ is a saddle too. @fig:hgr-opening shows the orbits near $p_+$.
:::

## Flows and their time-one maps

A flow and its time-one map have the same equilibria and fixed points, and the same notion of hyperbolicity.

::: proposition prop:hgr-time-one (The time-one map at an equilibrium)
Let $\mathbf{p}$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ with $\mathbf{f}$ of class $C^1$, let $B = D\mathbf{f}(\mathbf{p})$, and let $\varphi_1$ be the time-one map of the flow. Then $D\varphi_1(\mathbf{p}) = e^{B}$, and $\mathbf{p}$ is a hyperbolic fixed point of $\varphi_1$ if and only if it is a hyperbolic equilibrium (@def:lzn-hyperbolic). The stable subspace of $e^B$ is the stable subspace of $B$, and the same holds for the unstable subspaces.
:::

::: proof
By @prop:lzn-flow-derivative, $D\varphi_t(\mathbf{p}) = e^{tB}$. If $\mu$ is an eigenvalue of $B$, then $e^{\mu}$ is an eigenvalue of $e^B$, with the same generalized eigenspace, and every eigenvalue of $e^B$ arises in this way. Since $|e^{\mu}| = e^{\operatorname{Re} \mu}$, the modulus is less than $1$, equal to $1$ or greater than $1$ when $\operatorname{Re} \mu$ is negative, zero or positive.
:::

The converse direction fails for maps that are not time-one maps. The planar map $(x, y) \mapsto (-2x, y/2)$ is a hyperbolic saddle, but no linear flow has it as its time-one map, by the remark at the end of @sec:hgr-linear-maps. @fig:hgr-time-one compares a flow near a saddle with the orbits of its time-one map.

::: figure fig:hgr-time-one {fig=n10-hgr-time-one panels=2 width=1.0}
(a) Solutions of the system $x' = -x$, $y' = y + x^2$ near its saddle at the origin, with the stable curve $y = -x^2/3$ and the unstable curve $x = 0$ in colour. (b) Orbits of the time-one map of the same system: the dots are the points that the solutions pass at the integer times, and they lie on the curves of panel (a).
:::

## Sinks attract

The adapted norm turns the linear contraction into a contraction of $f$ near $p$.

::: proposition prop:hgr-sink (Sinks attract)
Let $p$ be a sink of the $C^1$ map $f$, and let $\lambda < 1$ and the norm $\lVert \cdot \rVert$ be as in @thm:hgr-adapted-norm for $A = Df(p)$, with $E^s = \mathbb{R}^n$. For every $\mu$ with $\lambda < \mu < 1$ there is an $r > 0$ such that the ball $B$ of radius $r$ about $p$ in this norm has $f(B) \subseteq B$, and
$$ \lVert f^k(x) - p \rVert \le \mu^k \lVert x - p \rVert \qquad (x \in B, \ k \ge 0) . $$
:::

::: proof
Write $f(p + y) = p + Ay + R(y)$. Then $DR(0) = 0$, and since $DR$ is continuous there is an $r > 0$ with $\lVert DR(y) \rVert \le \mu - \lambda$ for $\lVert y \rVert \le r$. The ball is convex, so the mean value inequality (@thm:bder-mean-value) gives $\lVert R(y) \rVert \le (\mu - \lambda) \lVert y \rVert$ there. Then $\lVert f(p + y) - p \rVert \le \lambda \lVert y \rVert + (\mu - \lambda) \lVert y \rVert = \mu \lVert y \rVert$, which proves $f(B) \subseteq B$, and induction gives the estimate.
:::

The proposition is the map form of @thm:lzn-attracting of N4, and in dimension one it is @thm:orb-attracting. A source is a sink of $f^{-1}$, which exists near $p$ by the inverse function theorem (@thm:bder-inverse-function), so every point near a source other than $p$ leaves a neighbourhood. A saddle is harder: some points tend to $p$, most leave, and the next section shows that the picture is still that of the linear map.

::: check chk:hgr-hyperbolic
1. Classify the fixed point $0$ of $(x, y) \mapsto (x/2 + y^2, 3y + x^3)$.
2. Find the fixed points of the Hénon map for $a = 0$ and $b = 0.3$, and classify them.
3. The system $x' = -x$, $y' = -2y$ has the time-one map $(x, y) \mapsto (e^{-1} x, e^{-2} y)$. Is the origin a sink of this map?
:::
