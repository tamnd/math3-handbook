---
title: Moving planes
---

## Is a solution in a ball radial?

In a ball the equation $-\Delta u = f(u)$ and the boundary condition $u = 0$ do not change under rotations. Must $u$ be radial? Not in general. The eigenfunction $x_1 g(|x|)$ of the second eigenvalue is a solution for a linear $f$, and it is not radial. But it changes its sign. For *positive* solutions the answer is yes, for every Lipschitz function $f$.

The idea is to compare $u$ with its own mirror image. Let $B = B_R$, and for $0 < \lambda < R$ let
$$ \Sigma_\lambda = \{ x \in B : x_1 > \lambda \} , \qquad x^\lambda = (2\lambda - x_1, x_2, \dots, x_n) , \qquad w_\lambda(x) = u(x^\lambda) - u(x) . $$ {#eq:emx-reflection}
The set $\Sigma_\lambda$ is a *cap*, and $x^\lambda$ is the mirror image of $x$ in the plane $x_1 = \lambda$ (@fig:emx-moving-plane). For $x \in \Sigma_\lambda$ we have $|x|^2 - |x^\lambda|^2 = 4 \lambda (x_1 - \lambda) > 0$. So $x^\lambda \in B$, and $w_\lambda$ is defined on $\bar \Sigma_\lambda$. We want $w_\lambda \ge 0$ for all $\lambda > 0$. The plane starts at $\lambda = R$, where the cap is empty, and moves to the center.

::: figure fig:emx-moving-plane {fig=n11-emx-moving-plane width=0.95}
(a) The plane $x_1 = \lambda$ for $\lambda = 0.4$ in the unit disc, the cap $\Sigma_\lambda$, dark, and its mirror image, light. (b) The function $w_\lambda$ on the axis $x_2 = 0$ for $u = 1 - |x|^2$ and $\lambda = 0.2, 0.4, 0.6$. It is $4 \lambda (x_1 - \lambda)$: zero on the plane and positive in the cap.
:::

::: theorem thm:emx-moving-planes (Positive solutions in a ball are radial)
Let $f \colon [0, \infty) \to \mathbb{R}$ be Lipschitz on each bounded interval. Let $u$ be of class $C^2$ on the closed ball $\bar B$, $B = B_R \subset \mathbb{R}^n$, with $-\Delta u = f(u)$ and $u > 0$ in $B$ and $u = 0$ on $\partial B$. Then there is a function $\varphi$ with $u(x) = \varphi(|x|)$, and $\varphi'(r) < 0$ for $0 < r < R$.
:::

::: proof
*Step 1: the equation.* Let $\gamma$ be a Lipschitz constant of $f$ on $[0, \max u]$. In $\Sigma_\lambda$ put $c_\lambda(x) = -\frac{f(u(x^\lambda)) - f(u(x))}{w_\lambda(x)}$ where $w_\lambda(x) \ne 0$, and $c_\lambda(x) = 0$ elsewhere. This function is measurable with $|c_\lambda| \le \gamma$, and $-\Delta w_\lambda + c_\lambda w_\lambda = 0$ in $\Sigma_\lambda$. On the boundary of the cap: on the plane $x^\lambda = x$ and $w_\lambda = 0$. On the part of the sphere with $x_1 > \lambda$ we have $u(x) = 0$ and $x^\lambda \in B$, so $w_\lambda > 0$. Hence $w_\lambda \ge 0$ on $\partial \Sigma_\lambda$, and $w_\lambda \ne 0$.

We claim: *if $w_\lambda \ge 0$ in $\Sigma_\lambda$, then $w_\lambda > 0$ in $\Sigma_\lambda$, and $\partial_1 u < 0$ on $B \cap \{ x_1 = \lambda \}$.* The cap is convex, so it is connected. By @cor:emx-positive, for $c_\lambda$ of any sign, $w_\lambda > 0$ in $\Sigma_\lambda$ or $w_\lambda = 0$ there. By continuity the second case contradicts $w_\lambda > 0$ on the sphere. A point $x_0 \in B$ of the plane has an interior ball in the cap, with the outward normal $-e_1$. So the corollary gives $-\partial_1 w_\lambda(x_0) < 0$. Since $w_\lambda(x) = u(2\lambda - x_1, \dots) - u(x)$, we have $\partial_1 w_\lambda(x_0) = -2 \, \partial_1 u(x_0)$, and the claim follows.

*Step 2: the start.* Let $\delta > 0$ with $\gamma \, C_n^2 \, \delta^{2/n} < 1$, as in @prop:emx-small-volume. For $\lambda$ near $R$ we have $|\Sigma_\lambda| < \delta$. The function $w_\lambda$ is of class $C^2$ on the closed cap, so the remark after that proposition applies. Hence $w_\lambda \ge 0$ in $\Sigma_\lambda$.

*Step 3: no stop before the center.* Let $\lambda^*$ be the infimum of all $\lambda \in (0, R)$ such that $w_\mu \ge 0$ in $\Sigma_\mu$ for all $\mu \in [\lambda, R)$. Suppose that $\lambda^* > 0$. By continuity $w_{\lambda^*} \ge 0$ in $\Sigma_{\lambda^*}$: a point $x$ of this cap lies in $\Sigma_\mu$ for $\mu > \lambda^*$ close to $\lambda^*$, and $w_\mu(x) \to w_{\lambda^*}(x)$. By the claim $w_{\lambda^*} > 0$ there.

Choose a compact set $K \subset \Sigma_{\lambda^*}$ with $|\Sigma_{\lambda^*} \setminus K| < \frac \delta2$. The continuous function $w_{\lambda^*}$ has a positive minimum on $K$. Since $u$ is uniformly continuous, there is an $\varepsilon \in (0, \lambda^*)$ such that $w_\lambda > 0$ on $K$ and $|\Sigma_\lambda \setminus K| < \delta$ for $\lambda^* - \varepsilon < \lambda \le \lambda^*$. The open set $V = \Sigma_\lambda \setminus K$ has its boundary in $\partial \Sigma_\lambda \cup K$. So $w_\lambda \ge 0$ on $\partial V$, and $V$ is small. @prop:emx-small-volume gives $w_\lambda \ge 0$ in $V$, and so in $\Sigma_\lambda$. This contradicts the choice of $\lambda^*$. So $\lambda^* = 0$.

*Step 4: all directions.* Now $w_\lambda \ge 0$ for all $\lambda \in (0, R)$. By the claim $\partial_1 u < 0$ at all points of $B$ with $x_1 > 0$. For $\lambda \to 0$ we get $u(-x_1, x_2, \dots) \ge u(x)$ if $x_1 > 0$. The function $u(-x_1, x_2, \dots)$ solves the same problem, so the opposite inequality is true too. Hence $u$ is symmetric in the plane $x_1 = 0$. The direction $e_1$ was arbitrary, because the problem does not change under rotations. So $u$ is symmetric in each plane through $0$.

If $|x| = |y|$ and $x \ne y$, the reflection in the plane through $0$ with the normal $x - y$ takes $x$ to $y$. So $u(x) = u(y)$, and $u$ is radial. With $\varphi(r) = u(r e_1)$ we have $\varphi'(r) = \partial_1 u(r e_1) < 0$ for $0 < r < R$.
:::

This is the **method of moving planes**. The sign of $c_\lambda$ is unknown. It plays no part, because we use the principle only on small sets. In step 3 the compact set $K$ may be large, because there $w_\lambda > 0$ is known already.

## What cannot be dropped

::: example ex:emx-holder (A function f that is not Lipschitz)
Let $B = B_{\sqrt 2}$. The function $u_0(x) = 1 - (|x|^2 - 1)_+^3$ is of class $C^2$, positive in $B$, $0$ on $\partial B$, and $1$ for $|x| \le 1$. Add a bump on the flat part: $u(x) = u_0(x) + (1 - 4 |x - p|^2)_+^3$ with $|p| = \frac12$. The bump lives in $\bar B_{1/2}(p) \subset \bar B_1$. So $u$ is positive, of class $C^2$ and not radial.

A computation gives $-\Delta u = 24 \, t (1 + t) + 6n \, t^2$ with $t = (1 - u)^{1/3}$ where $u < 1$, and $-\Delta u = 24 n \, \sigma^2 - 96 \, \sigma (1 - \sigma)$ with $\sigma = (u - 1)^{1/3}$ where $u > 1$. So $-\Delta u = f(u)$ with a continuous $f$. But $f(s)$ is of the size $|s - 1|^{1/3}$ near $s = 1$, and $f$ is not Lipschitz there.
:::

The domain is important too, because the image of the cap must lie in it. This is true for a set that is symmetric in the plane $x_1 = 0$ and convex in the direction $x_1$ (@exr:emx-convex-direction). In an annulus $\{ \rho < |x| < R \}$ the image of a cap falls into the hole, and the conclusion is false. Coffman studied $-\Delta u + m^2 u = u^3$ in a plane annulus. The number of positive solutions that are different up to rotations tends to infinity for $m \to \infty$ [@coffman1984]. @fig:emx-annulus shows two solutions for $m = 0$ that we computed.

::: figure fig:emx-annulus {fig=n11-emx-annulus width=0.95}
Positive solutions of $-\Delta u = u^3$ in the annulus $1 < |x| < 2$ with $u = 0$ on both circles, computed on a polar grid with $60 \times 256$ points. Level lines at $20$, $40$, $60$ and $80$ percent of the maximum. (a) The radial solution. (b) A solution that has its maximum in one direction only.
:::

::: check chk:emx-moving-planes
1. For which $x_1$ is $w_\lambda$ on the axis defined if $R = 1$ and $\lambda = 0.4$? Check the values in @fig:emx-moving-plane (b).
2. Where does the proof use $u > 0$ in $B$?
3. Let $n = 1$ and $R = 1$. Prove the theorem in this case with the uniqueness theorem for initial value problems: reflect $u$ at a point where $u' = 0$.
4. Can $\varphi'(R) = 0$ happen? Can it happen if $f(0) \ge 0$?
:::
