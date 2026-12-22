---
title: "Hilbert's question"
---

## A linear equation about which we know little

The nineteenth problem in Hilbert's list of 1900 asks if the solutions of regular variational problems are always analytic [@hilbert1902b]. Take a smooth function $G$ on $\mathbb{R}^n$ whose second derivatives satisfy
$$ a_0 |\xi|^2 \le D^2 G(p) \, \xi \cdot \xi \le a_1 |\xi|^2 \qquad \text{for all } p, \xi \in \mathbb{R}^n . $$ {#eq:edg-convex}
If $u$ minimizes $\int_U G(\nabla u) \, dx$ among all functions with the same boundary values, then
$$ \operatorname{div} \nabla G(\nabla u) = 0 \quad \text{in } U . $$ {#eq:edg-euler}
Is $u$ smooth? For $G(p) = \frac12 |p|^2$ this is the Laplace equation, and the answer is yes. In general we differentiate @eq:edg-euler in the direction $x_k$. The function $v = \partial_k u$ satisfies
$$ \operatorname{div} (A \nabla v) = 0 , \qquad A(x) = D^2 G(\nabla u(x)) . $$ {#eq:edg-linearized}
This is a linear equation, and by @eq:edg-convex it is uniformly elliptic. If $A$ were Hölder continuous, Chapter 6 would give $v \in C^{1,\gamma}$. But $A$ is as smooth as $\nabla u$, and this is what we want to show. We know that $\nabla u \in L^2$, and so $A$ is measurable and bounded. That is all.

The estimates of Chapter 4 need a Lipschitz matrix, and those of Chapter 6 a Hölder continuous one. Meyers' theorem needs nothing. It gives $\nabla v \in L^p$ for some $p > 2$, and in the plane this is enough (@cor:ecz-plane). For $n \ge 3$ it is not. So we must find out what is true for *every* bounded matrix $A$.

## How much can be true

::: proposition prop:edg-sharp-exponent (A solution that is not smoother)
Let $0 < a_0 \le a_1$ and $\alpha = \sqrt{a_0 / a_1}$. There is a symmetric matrix $A$ on $\mathbb{R}^n$ that satisfies @eq:ewk-elliptic with $a_0$ and $a_1$, such that $u = r^\alpha \cos \theta$ is a weak solution of $\operatorname{div}(A \nabla u) = 0$ in each ball. Here $r$ and $\theta$ are polar coordinates in the plane of $x_1$ and $x_2$. Near $0$ this $u$ is in $C^{0,\gamma}$ exactly for $\gamma \le \alpha$.
:::

::: proof
Let $e_r$ and $e_\theta$ be the unit vectors of the polar coordinates. Let $A(x)$ multiply $e_\theta$ by $a_0$, and $e_r$ and the vectors orthogonal to the plane by $a_1$. Then
$$ A \nabla u = a_1 \alpha \, r^{\alpha - 1} \cos \theta \, e_r - a_0 \, r^{\alpha - 1} \sin \theta \, e_\theta . $$
For $r > 0$ this field is smooth, and its divergence is $(a_1 \alpha^2 - a_0) \, r^{\alpha - 2} \cos \theta = 0$. We have $|\nabla u|^2 \le r^{2\alpha - 2}$, which is locally integrable, and so $u \in H^1(B)$ for each ball $B$. Let $\varphi \in C_c^\infty(B)$. We integrate by parts on $\{ r > \varepsilon \}$. The integral over $\{ r = \varepsilon \}$ is at most $C \varepsilon \cdot \varepsilon^{\alpha - 1} = C \varepsilon^\alpha \to 0$. So $\int_B A \nabla u \cdot \nabla \varphi \, dx = 0$. The function $u$ is homogeneous of degree $\alpha$ in $(x_1, x_2)$ and smooth away from $r = 0$, so it is in $C^{0,\alpha}$. No larger exponent is possible, because $u = r^\alpha$ on the ray $\theta = 0$.
:::

::: example ex:edg-four (Contrast 4 and contrast 9)
For $a_0 = 1$ and $a_1 = 4$ the exponent is $\frac12$ (@fig:edg-sharp). The function $r^{1/2} \cos \theta$ is continuous, but its gradient is unbounded. For $a_1 = 9$ the exponent is $\frac13$. Heat flows easily along the rays and badly around the center. A ray on the warm side therefore stays warm far inside, and a large part of the difference is made up near the center.
:::

::: figure fig:edg-sharp {fig=n11-edg-sharp width=0.9}
(a) Level lines of $u = r^{1/2} \cos \theta$ in the unit disc. (b) The matrix for $a_0 = 1$ and $a_1 = 4$. Each ellipse is the image of a small circle under $A$. Its long axis points to the center, so $A$ has no limit there.
:::

So Hölder continuity is the most that we can hope for, and the exponent must tend to $0$ if $a_1 / a_0 \to \infty$. In the plane $\sqrt{a_0 / a_1}$ is also the worst case among symmetric matrices, by a theorem of Piccinini and Spagnolo [@piccininispagnolo1972] that we do not prove.

A jump does not always cost smoothness.

::: example ex:edg-wall (The wall again)
Let $A = 1$ for $x_1 < \frac12$ and $A = 4$ for $x_1 > \frac12$ in the unit square, with $u = 1$ on the left side, $u = 0$ on the right side, and no flow through the others. The solution depends only on $x_1$, and it is the one of @ex:ewk-wall: the slopes are $-1.6$ and $-0.4$. It is Lipschitz, which means exponent $1$. A plane interface breaks $\nabla u$ but not more. The singular points in @fig:edg-opening are the points where grains meet at corners, and @ex:edg-quadrants computes their exponent.
:::

::: check chk:edg-opening
1. In @prop:edg-sharp-exponent exchange $a_0$ and $a_1$ in the definition of $A$. Which exponent do you get? Does this contradict the last sentence of the proposition?
2. Why does @prop:edg-sharp-exponent not contradict Meyers' theorem? For which $p$ is $\nabla u \in L^p(B_1)$ if $n = 2$?
3. For $G(p) = \sqrt{1 + |p|^2}$ compute $D^2 G$ in dimension $1$. Does @eq:edg-convex hold?
:::
