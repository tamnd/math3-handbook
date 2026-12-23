---
title: Implicit functions of one variable
---

An equation $F(x, y) = 0$ describes a curve in the plane. When is this curve, near one of its points, the graph of a function $y = \varphi(x)$? For a few equations you can solve for $y$. For most equations, such as $x^2 y + y^3 = 2$ or $y^5 + y = x$, there is no convenient formula, and yet each $x$ gives exactly one $y$. In this section we prove the theorem in two variables with a picture and the intermediate value theorem. The next section proves the general theorem from the inverse function theorem.

## The theorem

The circle $F(x, y) = x^2 + y^2 - 1 = 0$ shows what to expect. Near the point $(0.6, 0.8)$, the circle is the graph of $\varphi(x) = \sqrt{1 - x^2}$. Near $(1, 0)$, it is not the graph of a function of $x$: each box around $(1, 0)$ holds two points of the circle above some $x < 1$, and none above $x > 1$. At $(1, 0)$ the tangent line is vertical, and the partial derivative $F_y = 2y$ is zero. @fig:inv-implicit-curve shows the two situations.

::: theorem thm:implicit-function-two-variables (Implicit function theorem in two variables)
Let $U \subseteq \mathbb{R}^2$ be open, let $F \colon U \to \mathbb{R}$ be of class $C^1$, and let $(a, b)$ be a point of $U$ with
$$ F(a, b) = 0 \qquad \text{and} \qquad F_y(a, b) \ne 0 . $$
Then there are open intervals $I$ with $a \in I$ and $J$ with $b \in J$, with $I \times J \subseteq U$, and a function $\varphi \colon I \to J$ of class $C^1$, such that for all $(x, y)$ in $I \times J$:
$$ F(x, y) = 0 \iff y = \varphi(x) . $$
The derivative of $\varphi$ is
$$ \varphi'(x) = -\frac{F_x\big(x, \varphi(x)\big)}{F_y\big(x, \varphi(x)\big)} \quad \text{for all } x \in I . $$ {#eq:inv-implicit-derivative}
:::

::: lean thm:implicit-function-two-variables
:::

::: figure fig:inv-implicit-curve {fig=n2-implicit-curve width=0.95}
(a) The unit circle. In a small box around $(0.6, 0.8)$ or $(0.6, -0.8)$, the circle is the graph of a function of $x$. In each box around $(1, 0)$ it is not, since the arc turns back. (b) The proof of @thm:implicit-function-two-variables. On the box, $F_y > 0$, so $F$ increases on each vertical segment. It is negative on the bottom side and positive on the top side, so it is zero at exactly one point of each vertical segment.
:::

::: proof
Replacing $F$ by $-F$ if needed, we may assume that $F_y(a, b) > 0$.

*The box.* Since $F_y$ is continuous and $U$ is open, there are $\delta > 0$ and $K > 0$ such that the closed box $Q = [a - \delta, a + \delta] \times [b - K, b + K]$ lies in $U$ and $F_y > 0$ on $Q$. On each vertical segment of $Q$, the function $y \mapsto F(x, y)$ has a positive derivative, so it is strictly increasing. In particular $F(a, b - K) < 0 < F(a, b + K)$, since $F(a, b) = 0$. The functions $x \mapsto F(x, b - K)$ and $x \mapsto F(x, b + K)$ are continuous, so there is a $D$ with $0 < D \le \delta$ such that
$$ F(x, b - K) < 0 < F(x, b + K) \quad \text{for } |x - a| < D . $$
Put $I = (a - D, a + D)$ and $J = (b - K, b + K)$.

*The function.* Let $x \in I$. The function $y \mapsto F(x, y)$ is continuous on $[b - K, b + K]$, negative at the bottom and positive at the top. By the intermediate value theorem (@thm:intermediate-value) it has a zero in $J$, and since it is strictly increasing, it has only one. Call this zero $\varphi(x)$. Then the points of $I \times J$ with $F = 0$ are exactly the points $(x, \varphi(x))$.

*Continuity.* Let $x_0 \in I$, and let $\varepsilon > 0$ be so small that $[\varphi(x_0) - \varepsilon, \varphi(x_0) + \varepsilon] \subseteq J$. Since $F(x_0, \cdot)$ is strictly increasing with the zero $\varphi(x_0)$,
$$ F\big(x_0, \varphi(x_0) - \varepsilon\big) < 0 < F\big(x_0, \varphi(x_0) + \varepsilon\big) . $$
By continuity of $F$ in $x$, the same two inequalities hold for all $x$ in $I$ near $x_0$. For these $x$ the zero $\varphi(x)$ of $F(x, \cdot)$ lies between $\varphi(x_0) - \varepsilon$ and $\varphi(x_0) + \varepsilon$. So $\varphi$ is continuous at $x_0$.

*The derivative.* Let $x$ and $x + h$ lie in $I$ with $h \ne 0$, and put $k = \varphi(x + h) - \varphi(x)$. The box $I \times J$ is convex, so the segment from $(x, \varphi(x))$ to $(x + h, \varphi(x) + k)$ lies in it. Both ends are zeros of $F$. By the mean value theorem in several variables (@prop:chain-mvt-scalar) there is a point $\mathbf{c}$ on the segment with
$$ 0 = F\big(x + h, \varphi(x) + k\big) - F\big(x, \varphi(x)\big) = F_x(\mathbf{c}) \, h + F_y(\mathbf{c}) \, k . $$
So $k/h = -F_x(\mathbf{c})/F_y(\mathbf{c})$. As $h \to 0$, also $k \to 0$ by continuity of $\varphi$, so $\mathbf{c} \to (x, \varphi(x))$. The partial derivatives are continuous, and $F_y \ne 0$ on the box, so $k/h$ tends to the right side of @eq:inv-implicit-derivative. This right side is a continuous function of $x$, so $\varphi$ is of class $C^1$.
:::

The function $\varphi$ is the **implicit function** defined by the equation $F(x, y) = 0$ near $(a, b)$. The theorem does not give a formula for it, but it gives its derivative in terms of $F$. You can also find the formula @eq:inv-implicit-derivative without the theorem, once you know that $\varphi$ is differentiable. Differentiate the identity $F(x, \varphi(x)) = 0$ by the chain rule, as in @eq:chain-implicit:
$$ F_x\big(x, \varphi(x)\big) + F_y\big(x, \varphi(x)\big) \, \varphi'(x) = 0 . $$
The theorem guarantees that $\varphi$ exists and is differentiable, so that this computation is valid.

The roles of $x$ and $y$ can change. If $F_x(a, b) \ne 0$, the same theorem with the variables swapped says that near $(a, b)$ the curve is the graph of a function $x = \psi(y)$. So near a point where $\nabla F \ne \mathbf{0}$, the zero set is a graph of a function of $x$ or of a function of $y$.

## Examples

::: example ex:inv-circle (The circle)
For $F(x, y) = x^2 + y^2 - 1$ we have $F_x = 2x$ and $F_y = 2y$. At $(0.6, 0.8)$, $F_y = 1.6 \ne 0$. The theorem gives $\varphi$ with $\varphi(0.6) = 0.8$, which is $\sqrt{1 - x^2}$, and
$$ \varphi'(0.6) = -\frac{2 \cdot 0.6}{2 \cdot 0.8} = -0.75 . $$
The formula $\varphi'(x) = -x/\sqrt{1 - x^2}$ gives the same value. At $(1, 0)$, $F_y = 0$ and the theorem does not apply to $y$. But $F_x = 2 \ne 0$, so near $(1, 0)$ the circle is the graph of a function of $y$, namely $x = \sqrt{1 - y^2}$. Only at points where both partial derivatives are zero does the theorem fail in both directions, and the circle has no such points.
:::

::: example ex:inv-cubic-curve (A curve without a formula)
Let $F(x, y) = x^2 y + y^3 - 2$. Then
$$ F_x = 2xy, \qquad F_y = x^2 + 3y^2 . $$
At $(1, 1)$, $F = 0$ and $F_y = 4 \ne 0$. So near $(1, 1)$ the curve is the graph of a $C^1$ function $\varphi$ with $\varphi(1) = 1$, and
$$ \varphi'(1) = -\frac{F_x(1, 1)}{F_y(1, 1)} = -\frac{2}{4} = -\frac12 . $$
The tangent line is $y = 1 - \tfrac12(x - 1)$, as in @fig:inv-implicit-slope, and it estimates $\varphi(1.1) \approx 0.95$. The cubic equation $y^3 + 1.21 y = 2$ has the root $0.94824$. Here $\varphi$ is defined on the whole line. For each $x$, the function $y \mapsto y^3 + x^2 y$ is strictly increasing and tends to $\pm\infty$, so it takes the value $2$ exactly once. For example $\varphi(0) = 2^{1/3}$.
:::

::: figure fig:inv-implicit-slope {fig=n2-implicit-slope width=0.6}
The curve $x^2 y + y^3 = 2$, the graph of an implicit function $\varphi$. At $(1, 1)$ the gradient $(F_x, F_y) = (2, 4)$ is normal to the curve, and the tangent line has the slope $-F_x/F_y = -\tfrac12$.
:::

The gradient $\nabla F(1, 1) = (2, 4)$ in the figure is orthogonal to the tangent direction $(1, -\tfrac12)$. This is the fact of Chapter 5 that the gradient is orthogonal to the level curve (@prop:chain-gradient-level-set). Formula @eq:inv-implicit-derivative says the same: the tangent direction $(1, \varphi'(x))$ satisfies $F_x \cdot 1 + F_y \cdot \varphi'(x) = 0$.

::: pitfall pit:inv-vertical-tangent
The condition $F_y(a, b) \ne 0$ is sufficient, but not necessary. For $F(x, y) = y^3 - x$ at $(0, 0)$, $F_y = 3y^2 = 0$, but the curve is the graph of $\varphi(x) = x^{1/3}$, a function that is continuous and not differentiable at $0$. For $F(x, y) = (y - x)^2$, also $F_y(0, 0) = 0$, and the zero set is the graph of $\varphi(x) = x$, which is differentiable. When $F_y(a, b) = 0$, the theorem does not decide. You must study the equation by hand. For $F(x, y) = x^2 - y^2$ at the origin, the zero set is the pair of lines $y = \pm x$, and it is not a graph over either axis near $(0, 0)$.
:::

::: check chk:inv-implicit-two
1. Show that the equation $y^5 + y = x$ defines $y$ as a $C^1$ function $\varphi$ of $x$ on all of $\mathbb{R}$, and find $\varphi'(2)$, where $\varphi(2) = 1$.
2. The equation $e^{y} + xy = 1$ holds at $(0, 0)$. Find the slope of the curve there.
:::
