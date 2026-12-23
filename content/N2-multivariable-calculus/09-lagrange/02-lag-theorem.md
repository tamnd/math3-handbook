---
title: The theorem of Lagrange
---

We now prove the rule $\nabla f = \lambda \nabla g$ for one constraint in $\mathbb{R}^n$. The constraint set $g = c$ is then a surface of dimension $n - 1$ near each point where $\nabla g \ne \mathbf{0}$, and the implicit function theorem writes it as a graph.

::: theorem thm:lagrange-one-constraint (Lagrange, one constraint)
Let $U$ be an open set of $\mathbb{R}^n$, let $f$ and $g$ be functions of class $C^1$ on $U$, let $c$ be a number, and let $S = \{\mathbf{x} \in U : g(\mathbf{x}) = c\}$. Suppose that $f$ has a local extremum on $S$ at $\mathbf{a}$, and that $\nabla g(\mathbf{a}) \ne \mathbf{0}$. Then there is exactly one number $\lambda$ with
$$ \nabla f(\mathbf{a}) = \lambda \, \nabla g(\mathbf{a}) . $$ {#eq:lag-rule}
:::

::: proof
Since $\nabla g(\mathbf{a}) \ne \mathbf{0}$, some partial derivative of $g$ at $\mathbf{a}$ is not zero. Number the variables so that $\partial_n g(\mathbf{a}) \ne 0$, and write $\mathbf{x} = (\mathbf{u}, v)$ with $\mathbf{u}$ in $\mathbb{R}^{n-1}$ and $v$ in $\mathbb{R}$, and $\mathbf{a} = (\mathbf{b}, a_n)$.

We use the implicit function theorem (@thm:implicit-function). It gives an open set $V$ of $\mathbb{R}^{n-1}$ that contains $\mathbf{b}$, an open set $W$ of $\mathbb{R}^n$ that contains $\mathbf{a}$, and a $C^1$ function $\varphi \colon V \to \mathbb{R}$ with $\varphi(\mathbf{b}) = a_n$. The points of $S \cap W$ are exactly the points $(\mathbf{u}, \varphi(\mathbf{u}))$ with $\mathbf{u}$ in $V$. Differentiate $g(\mathbf{u}, \varphi(\mathbf{u})) = c$ with respect to $u_i$ by the chain rule, at $\mathbf{u} = \mathbf{b}$:
$$ \partial_i g(\mathbf{a}) + \partial_n g(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = 0 , \qquad i = 1, \dots, n - 1 . $$ {#eq:lag-implicit-slope}

Let $h(\mathbf{u}) = f(\mathbf{u}, \varphi(\mathbf{u}))$ for $\mathbf{u}$ in $V$. Take a local maximum of $f$ on $S$; the minimum is the same with $-f$. For $\mathbf{u}$ close to $\mathbf{b}$, the point $(\mathbf{u}, \varphi(\mathbf{u}))$ lies in $S$ and is close to $\mathbf{a}$, since $\varphi$ is continuous. So $h(\mathbf{u}) \le f(\mathbf{a}) = h(\mathbf{b})$ near $\mathbf{b}$: the function $h$ has a local maximum at the point $\mathbf{b}$ of the open set $V$. By Fermat's rule (@thm:fermat-rn) all its partial derivatives at $\mathbf{b}$ are zero, and by the chain rule
$$ \partial_i f(\mathbf{a}) + \partial_n f(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = 0 , \qquad i = 1, \dots, n - 1 . $$

Put $\lambda = \partial_n f(\mathbf{a}) / \partial_n g(\mathbf{a})$. Then $\partial_n f(\mathbf{a}) = \lambda \, \partial_n g(\mathbf{a})$. For $i < n$, the last display and @eq:lag-implicit-slope give
$$ \partial_i f(\mathbf{a}) = -\partial_n f(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = -\lambda \, \partial_n g(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = \lambda \, \partial_i g(\mathbf{a}) . $$
So $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$. The number $\lambda$ is unique because $\nabla g(\mathbf{a}) \ne \mathbf{0}$.
:::

::: lean thm:lagrange-one-constraint
:::

::: definition def:lagrange-multiplier (Lagrange multiplier and Lagrange function)
The number $\lambda$ of @eq:lag-rule is the **Lagrange multiplier** of $\mathbf{a}$. The **Lagrange function** of $f$ and the constraint $g = c$ is
$$ L(\mathbf{x}, \lambda) = f(\mathbf{x}) - \lambda \big( g(\mathbf{x}) - c \big) , $$
a function of the $n + 1$ variables $(\mathbf{x}, \lambda)$.
:::

::: lean def:lagrange-multiplier
:::

The partial derivatives of $L$ with respect to $x_1, \dots, x_n$ are the coordinates of $\nabla f - \lambda \nabla g$, and the partial derivative with respect to $\lambda$ is $c - g(\mathbf{x})$. So the critical points of $L$ are exactly the solutions of the $n + 1$ equations
$$ \nabla f(\mathbf{x}) = \lambda \, \nabla g(\mathbf{x}) , \qquad g(\mathbf{x}) = c . $$ {#eq:lag-system}
The theorem turns a problem with a constraint into a search for critical points without one, at the price of one more unknown.

## The method

The theorem gives a condition that each extreme point must meet, not a proof that a point is extreme. To find the largest and smallest values of $f$ on $S$:

1. Show that the extreme values exist. If $S$ is closed and bounded, it is compact, and $f$ has a largest and a smallest value on $S$ by @thm:extreme-value-rn.
2. Find the points of $S$ where $\nabla g = \mathbf{0}$. The theorem says nothing there, so they stay on the list.
3. Solve the system @eq:lag-system. Its solutions are the other candidates.
4. Compute $f$ at all candidates. The largest value is the maximum and the smallest is the minimum.

::: example ex:lag-circle (The product on a circle)
Take $f(x, y) = xy$ and $g(x, y) = x^2 + y^2 = 2$. The circle is compact, so $f$ has a largest and a smallest value on it. The gradient $\nabla g = (2x, 2y)$ is zero only at the origin, which is not on the circle. The system @eq:lag-system is
$$ y = 2\lambda x , \qquad x = 2\lambda y , \qquad x^2 + y^2 = 2 . $$
Put the first equation into the second: $x = 4\lambda^2 x$. If $x = 0$, then $y = 0$ by the first equation, and $(0, 0)$ is not on the circle. So $x \ne 0$ and $\lambda^2 = \tfrac14$. For $\lambda = \tfrac12$ we get $y = x$, so $2x^2 = 2$ and the points are $(1, 1)$ and $(-1, -1)$, with $f = 1$. For $\lambda = -\tfrac12$ we get $y = -x$ and the points $(1, -1)$ and $(-1, 1)$, with $f = -1$. So the largest value is 1 and the smallest is $-1$, as the parametrization showed in @sec:lag-curve.
:::

::: example ex:lag-quartic (A curve without a simple parametrization)
Find the extreme values of $f(x, y) = x^2 + y^2$ on the curve $x^4 + y^4 = 1$, the squared distances from the origin. The curve is closed and bounded, since $x^4 \le 1$ and $y^4 \le 1$ on it. The gradient $\nabla g = (4x^3, 4y^3)$ is zero only at the origin, which is not on the curve. The system is $2x = 4\lambda x^3$, $2y = 4\lambda y^3$, $x^4 + y^4 = 1$.

If $x = 0$, then $y^4 = 1$ and the points are $(0, \pm 1)$ with $f = 1$; the case $y = 0$ gives $(\pm 1, 0)$ with $f = 1$. If $x \ne 0$ and $y \ne 0$, then $x^2 = y^2 = 1/(2\lambda)$. Then $2x^4 = 1$, so $x^2 = y^2 = 1/\sqrt2$ and $f = \sqrt2 \approx 1.414$. The largest value of $f$ is $\sqrt2$, at the four points $(\pm 2^{-1/4}, \pm 2^{-1/4})$, and the smallest is 1, at the four points on the axes. The curve is a rounded square: its corners are at distance $2^{1/4} \approx 1.189$ from the origin, and its sides at distance 1.
:::

::: pitfall pit:lag-degenerate (A zero gradient of the constraint)
The theorem needs $\nabla g(\mathbf{a}) \ne \mathbf{0}$, and step 2 of the method is not a formality. Take $f(x, y) = x$ on the curve $g(x, y) = y^2 - x^3 = 0$ of @fig:lag-failure. On the curve $x^3 = y^2 \ge 0$, so $x \ge 0$, and the smallest value of $f$ is 0, at the origin. But $\nabla f = (1, 0)$ and $\nabla g = (-3x^2, 2y)$, and at the origin $\nabla g = \mathbf{0}$. The equation $(1, 0) = \lambda (0, 0)$ has no solution. In fact the system @eq:lag-system has no solution at all: the second equation $0 = 2\lambda y$ gives $\lambda = 0$ or $y = 0$, and both make the first equation $1 = -3\lambda x^2$ false. A search that skips step 2 finds no minimum, although there is one.
:::

::: figure fig:lag-failure {fig=n2-lagrange-failure width=0.45}
The curve $y^2 = x^3$ and the level lines $x = 0, \tfrac12, 1$ (dashed) of $f(x, y) = x$. The smallest value of $f$ on the curve is at the cusp, where $\nabla g = \mathbf{0}$ and the rule $\nabla f = \lambda \nabla g$ fails. At $(1, 1)$ the gradients are not parallel, and $f$ is not extreme there.
:::

## What the multiplier measures

The multiplier is more than a tool for the proof. Let the level $c$ of the constraint vary, and let $M(c)$ be the largest value of $f$ on the set $g = c$. In @ex:lag-circle with the circle $x^2 + y^2 = c$, the largest value of $xy$ is $M(c) = c/2$, so $M'(c) = \tfrac12$, which is the multiplier we found. This is no accident.

::: proposition prop:lag-multiplier-rate (The multiplier as a rate)
Let $f$ and $g$ be of class $C^1$ on an open set $U$ of $\mathbb{R}^n$. Let $\mathbf{a}(c)$, for $c$ in an open interval, be a differentiable curve in $U$ with $g(\mathbf{a}(c)) = c$, such that $\nabla f(\mathbf{a}(c)) = \lambda(c) \nabla g(\mathbf{a}(c))$ for each $c$. Then
$$ \frac{d}{dc} f(\mathbf{a}(c)) = \lambda(c) . $$
:::

::: proof
By the chain rule, $\frac{d}{dc} f(\mathbf{a}(c)) = \nabla f(\mathbf{a}(c)) \cdot \mathbf{a}'(c) = \lambda(c) \, \nabla g(\mathbf{a}(c)) \cdot \mathbf{a}'(c)$. Differentiate $g(\mathbf{a}(c)) = c$: the chain rule gives $\nabla g(\mathbf{a}(c)) \cdot \mathbf{a}'(c) = 1$.
:::

::: lean prop:lag-multiplier-rate
:::

So $\lambda$ is the rate at which the best value changes when the constraint is relaxed. In economics, where $f$ is a profit and $g \le c$ a budget, $\lambda$ is the price that one more unit of budget is worth, and it is called the shadow price.

::: check chk:lag-theorem
1. Use the method to find the extreme values of $f(x, y) = x + 2y$ on the ellipse $x^2 + 4y^2 = 8$.
2. In part 1 let the right side be $c$ in place of 8. Find the largest value $M(c)$ and check that $M'(8)$ is the multiplier of the maximum.
:::
