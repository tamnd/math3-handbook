---
title: Elementary regions
---

In Chapter 10 we integrated over the regions between two graphs, either graphs over the $x$-axis or graphs over the $y$-axis. The proof of the last section works for a region of both kinds.

::: definition def:elementary-region (Elementary region)
A set $D \subseteq \mathbb{R}^2$ is an **elementary region** if it has the three properties below.

1. $D = \{ (x, y) : a \le x \le b, \ \varphi_1(x) \le y \le \varphi_2(x) \}$ for continuous functions $\varphi_1 \le \varphi_2$ on $[a, b]$.
2. $D = \{ (x, y) : c \le y \le d, \ \psi_1(y) \le x \le \psi_2(y) \}$ for continuous functions $\psi_1 \le \psi_2$ on $[c, d]$.
3. The boundary of $D$ is a piecewise $C^1$ closed curve.
:::

::: lean def:elementary-region
:::

A disc, a triangle, a rectangle and the region between the graphs of $y = x^2$ and $y = x$ for $0 \le x \le 1$ are elementary regions. @fig:green-elementary shows the last one described in both ways. An annulus is not one, because a vertical line through its hole meets it in two segments.

::: figure fig:green-elementary {fig=n2-green-elementary width=0.95}
The region $D$ between $y = x^2$ and $y = x$ for $0 \le x \le 1$, described in two ways. On the left it is the region between the graphs of $\varphi_1(x) = x^2$ and $\varphi_2(x) = x$, cut by vertical strips. On the right it is the region between the graphs of $\psi_1(y) = y$ and $\psi_2(y) = \sqrt{y}$ over the $y$-axis, cut by horizontal strips. In both pictures the boundary runs counterclockwise.
:::

::: theorem thm:green-elementary (Green's theorem for an elementary region) {lean="none: the proof needs line integrals over the graphs that bound an elementary region, and it is long"}
Let $D$ be an elementary region, let $U$ be an open set that contains $D$, and let $\mathbf{F} = (P, Q)$ be a vector field of class $C^1$ on $U$. Then
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$
:::

::: proof
As for the rectangle, we prove the two formulas of @eq:green-two-halves with $D$ in place of $R$.

We use the first description of $D$ for the integral of $P \, dx$. The positively oriented boundary consists of four pieces. First come the graph $C_1$ of $\varphi_1$ from left to right and the segment $C_2$ on the line $x = b$ upwards. Then come the graph $C_3$ of $\varphi_2$ from right to left and the segment $C_4$ on the line $x = a$ downwards. A segment can be a single point, as at both ends in @fig:green-elementary, and then it gives nothing. On $C_2$ and $C_4$ the coordinate $x$ is constant, so they give 0.

Let $(x(t), y(t))$ for $\alpha \le t \le \beta$ be a piecewise $C^1$ parametrization of $C_1$, with $x(\alpha) = a$ and $x(\beta) = b$. The points lie on the graph of $\varphi_1$, so $y(t) = \varphi_1(x(t))$. The function $g(u) = P(u, \varphi_1(u))$ is continuous on $[a, b]$. The substitution rule of N1 (@thm:substitution), applied on each piece where the parametrization is $C^1$, gives
$$ \int_{C_1} P \, dx = \int_\alpha^\beta g(x(t)) \, x'(t) \, dt = \int_a^b P(u, \varphi_1(u)) \, du . $$
In the same way $C_3$ runs from $u = b$ to $u = a$ and gives $-\int_a^b P(u, \varphi_2(u)) \, du$. For each $u$ the fundamental theorem of calculus in $y$ gives $P(u, \varphi_2(u)) - P(u, \varphi_1(u)) = \int_{\varphi_1(u)}^{\varphi_2(u)} \partial P / \partial y \, (u, y) \, dy$. So by Fubini's theorem for a region (@thm:fubini-region)
$$ \int_{\partial D} P \, dx = -\int_a^b \int_{\varphi_1(u)}^{\varphi_2(u)} \frac{\partial P}{\partial y}(u, y) \, dy \, du = -\iint_D \frac{\partial P}{\partial y} \, dA . $$

For the integral of $Q \, dy$ we use the second description. Now the boundary consists of the graph of $\psi_2$ upwards, a horizontal segment at $y = d$, the graph of $\psi_1$ downwards and a horizontal segment at $y = c$. This is the same closed curve with the same direction, only cut into other pieces, so the line integral is the same. The horizontal segments give 0 to $\int Q \, dy$, and the computation above with $x$ and $y$ exchanged gives
$$ \int_{\partial D} Q \, dy = \int_c^d \big( Q(\psi_2(v), v) - Q(\psi_1(v), v) \big) \, dv = \iint_D \frac{\partial Q}{\partial x} \, dA . $$
The sum of the two formulas is the theorem.
:::

The third condition of @def:elementary-region makes the line integral over $\partial D$ exist. The proof uses only the continuity of $\varphi_1$ and $\varphi_2$, and not their derivatives. This matters for a disc: the lower half circle is the graph of $-\sqrt{r^2 - x^2}$, which has no derivative at $x = \pm r$, but the circle itself is a $C^1$ curve.

::: example ex:green-parabola-region (A region between two graphs)
Let $D$ be the region of @fig:green-elementary and $\mathbf{F} = (xy, x^2)$. Then $\operatorname{curl} \mathbf{F} = 2x - x = x$, and
$$ \iint_D x \, dA = \int_0^1 \int_{x^2}^{x} x \, dy \, dx = \int_0^1 (x^2 - x^3) \, dx = \frac{1}{3} - \frac{1}{4} = \frac{1}{12} . $$
To check this, we compute the line integral. On the lower curve $(t, t^2)$ for $0 \le t \le 1$ we have $dx = dt$ and $dy = 2t \, dt$, so it gives $\int_0^1 (t^3 + 2t^3) \, dt = 3/4$. The upper curve is $(t, t)$, run from $t = 1$ to $t = 0$. It gives $\int_1^0 (t^2 + t^2) \, dt = -2/3$. The sum is $3/4 - 2/3 = 1/12$.
:::

::: example ex:green-triangle (A line integral around a triangle)
Let $T$ be the triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$, with its boundary counterclockwise. To compute $\int_{\partial T} (x + y^2) \, dx + (3x + \sin y) \, dy$ directly, we need three integrals. By Green's theorem it is
$$ \iint_T (3 - 2y) \, dA = 3 \cdot \frac{1}{2} - 2 \int_0^1 \int_0^{1 - x} y \, dy \, dx = \frac{3}{2} - \int_0^1 (1 - x)^2 \, dx = \frac{3}{2} - \frac{1}{3} = \frac{7}{6} . $$
The term $\sin y$ has no effect, since its partial derivative in $x$ is 0.
:::

::: check chk:green-elementary
1. Describe the closed disc of radius 2 around the origin in the two ways of @def:elementary-region.
2. Use Green's theorem to compute $\int_{\partial D} y^3 \, dx - x^3 \, dy$ for the unit disc $D$.
:::
