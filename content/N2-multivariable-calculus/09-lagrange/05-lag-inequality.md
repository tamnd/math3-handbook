---
title: Inequality constraints
---

Many problems allow a region, not only its edge: the largest income for a budget of at most $c$, or the highest temperature on a closed plate. Take a region $D = \{\mathbf{x} \in U : g(\mathbf{x}) \le c\}$. An extreme point of $f$ on $D$ is either an inside point with $g < c$, where Chapter 7 applies and $\nabla f = \mathbf{0}$, or a point of the edge $g = c$, where the theorem of Lagrange applies. At an edge point the multiplier also has a sign.

::: proposition prop:lag-boundary-sign (The sign of the multiplier)
Let $f$ and $g$ be of class $C^1$ on an open set $U$ of $\mathbb{R}^n$, and let $D = \{\mathbf{x} \in U : g(\mathbf{x}) \le c\}$. Suppose that $f$ has a local maximum on $D$ at a point $\mathbf{a}$ with $g(\mathbf{a}) = c$ and $\nabla g(\mathbf{a}) \ne \mathbf{0}$. Then $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$ with $\lambda \ge 0$. At a local minimum on $D$ the same holds with $\lambda \le 0$.
:::

::: proof
A local maximum on $D$ is a local maximum on the smaller set $\{g = c\}$, so @thm:lagrange-one-constraint gives the number $\lambda$. Suppose that $\lambda < 0$, and move from $\mathbf{a}$ into the region along $-\nabla g(\mathbf{a})$: let $\mathbf{x}(t) = \mathbf{a} - t \nabla g(\mathbf{a})$, $\psi(t) = g(\mathbf{x}(t))$ and $\varphi(t) = f(\mathbf{x}(t))$. By the chain rule,
$$ \psi'(0) = -\lVert \nabla g(\mathbf{a}) \rVert^2 < 0 , \qquad \varphi'(0) = -\nabla f(\mathbf{a}) \cdot \nabla g(\mathbf{a}) = -\lambda \lVert \nabla g(\mathbf{a}) \rVert^2 > 0 . $$
A function with a negative derivative at 0 is smaller than its value at 0 for small $t > 0$, and with a positive derivative it is larger. So for small $t > 0$ we have $g(\mathbf{x}(t)) < c$, so $\mathbf{x}(t)$ lies in $D$, and $f(\mathbf{x}(t)) > f(\mathbf{a})$. This is false at a local maximum on $D$, so $\lambda \ge 0$. For a minimum, use $-f$.
:::

::: lean prop:lag-boundary-sign
:::

The sign has a plain meaning. The gradient $\nabla g$ points out of the region, since $g$ grows in its direction. At a maximum on the edge, $f$ must not grow into the region, so $\nabla f$ points out of the region too, or is zero.

For a compact region the method becomes:

1. Find the critical points of $f$ inside, where $g < c$.
2. Find the edge points where $\nabla g = \mathbf{0}$.
3. Solve the equations of Lagrange on the edge, and keep the sign of $\lambda$ for each solution.
4. Compare the values. The sign of $\lambda$ checks the result: a maximum on the edge must have $\lambda \ge 0$, and a minimum on the edge must have $\lambda \le 0$.

::: example ex:lag-disc (A function on the disc)
Find the extreme values of $f(x, y) = x^2 + 2y^2 - x$ on the closed unit disc $x^2 + y^2 \le 1$.

Inside, $\nabla f = (2x - 1, 4y) = \mathbf{0}$ only at $(\tfrac12, 0)$, with $f = -\tfrac14$. The edge is the circle, where $\nabla g = (2x, 2y) \ne \mathbf{0}$. The equations on the edge are
$$ 2x - 1 = 2\lambda x , \qquad 4y = 2\lambda y , \qquad x^2 + y^2 = 1 . $$
The second gives $y = 0$ or $\lambda = 2$.

- If $y = 0$, then $x = \pm 1$. At $(1, 0)$ the first equation gives $\lambda = \tfrac12$, and $f = 0$. At $(-1, 0)$ it gives $\lambda = \tfrac32$, and $f = 2$.
- If $\lambda = 2$, then $2x - 1 = 4x$, so $x = -\tfrac12$ and $y = \pm \sqrt3/2$, with $f = \tfrac14 + \tfrac32 + \tfrac12 = \tfrac94$.

So the largest value is $\tfrac94$, at $(-\tfrac12, \pm\sqrt3/2)$, with $\lambda = 2 \ge 0$ as the proposition requires. The smallest value is $-\tfrac14$, at the inside point $(\tfrac12, 0)$. The edge point $(1, 0)$ solves the equations but has $\lambda = \tfrac12 > 0$, so it cannot be a minimum on the disc: $f$ falls when we move from it into the disc. @fig:lag-disc shows the level curves.
:::

::: figure fig:lag-disc {fig=n2-lagrange-disc width=0.5}
Level curves of $f(x, y) = x^2 + 2y^2 - x$ and the unit circle. The smallest value $-\tfrac14$ on the disc is at the inside point $(\tfrac12, 0)$. The level curve $f = \tfrac94$ touches the circle from outside at the two points where $f$ is largest. The level curve $f = 0$ touches it from inside at $(1, 0)$, where the multiplier is positive.
:::

## Several inequalities

Problems of planning and of economics have many constraints $g_1 \le c_1, \dots, g_m \le c_m$. At a given point $\mathbf{a}$ of the region, a constraint is active if $g_i(\mathbf{a}) = c_i$, and inactive if $g_i(\mathbf{a}) < c_i$. Near $\mathbf{a}$ an inactive constraint does not restrict the points at all.

::: remark rem:lag-kkt (The conditions of Karush, Kuhn and Tucker)
Let $f$ have a local maximum at $\mathbf{a}$ on the region where $g_i \le c_i$ for $i = 1, \dots, m$, and let the gradients of the active constraints at $\mathbf{a}$ be linearly independent. Then there are numbers $\lambda_1, \dots, \lambda_m$ with
$$ \nabla f(\mathbf{a}) = \sum_{i=1}^{m} \lambda_i \nabla g_i(\mathbf{a}) , \qquad \lambda_i \ge 0 , \qquad \lambda_i \big( g_i(\mathbf{a}) - c_i \big) = 0 . $$
The last condition says that $\lambda_i = 0$ for each inactive constraint. These are the **Karush-Kuhn-Tucker conditions**. William Karush wrote them in his master's thesis of 1939 [@karush1939], and Harold Kuhn and Albert Tucker found them again in 1951 [@kuhn1951]. With the independence condition, the proof combines @thm:lagrange-several-constraints for the active constraints with the argument of @prop:lag-boundary-sign, used for one active constraint at a time. Weaker conditions need results about systems of linear inequalities, and they belong to the volume C4 Optimization.
:::

::: check chk:lag-inequality
1. Find the extreme values of $f(x, y) = xy$ on the closed disc $x^2 + y^2 \le 2$. Which inside point is a candidate, and what kind of point is it?
2. At the maximum points of part 1, check the sign of the multiplier.
:::
