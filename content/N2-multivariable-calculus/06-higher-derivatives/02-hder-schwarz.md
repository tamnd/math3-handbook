---
title: Schwarz's theorem
---

Why should $f_{xy}$ and $f_{yx}$ agree? Both measure how the slope in one direction changes as you move in the other direction. A single quantity contains both. Fix a point $(a, b)$ and small numbers $h, k \ne 0$, and let
$$ S(h, k) = f(a + h, b + k) - f(a + h, b) - f(a, b + k) + f(a, b) . $$ {#eq:hder-double-difference}
This is the sum of the values of $f$ at the four corners of a rectangle with signs $+$ and $-$ in turn, as in @fig:hder-mixed-partials.

::: figure fig:hder-mixed-partials {fig=n2-mixed-partials width=0.55}
The double difference $S(h, k)$. The values of $f$ at the corners $(a + h, b + k)$ and $(a, b)$ enter with the sign $+$, the values at the other two corners with the sign $-$. Grouping the corners by columns gives a difference in $x$ of differences in $y$, and grouping them by rows gives a difference in $y$ of differences in $x$.
:::

Group the four terms by columns. With $g(x) = f(x, b + k) - f(x, b)$ we get $S(h, k) = g(a + h) - g(a)$, a difference in $x$ of a difference in $y$. Group them by rows. With $q(y) = f(a + h, y) - f(a, y)$ we get $S(h, k) = q(b + k) - q(b)$, a difference in $y$ of a difference in $x$. Divided by $hk$, the first form tends to $f_{xy}$ and the second to $f_{yx}$, if the limits behave. The theorem says when they do.

::: theorem thm:schwarz (Schwarz's theorem) {lean="none: this library has it only for a function whose derivative is differentiable at the point, which is a stronger condition"}
Let $U \subseteq \mathbb{R}^2$ be open, let $f \colon U \to \mathbb{R}$, and let $(a, b) \in U$. Suppose that $f_x$, $f_y$, $f_{xy}$ and $f_{yx}$ exist on $U$ and that $f_{xy}$ and $f_{yx}$ are continuous at $(a, b)$. Then
$$ f_{xy}(a, b) = f_{yx}(a, b) . $$
:::

::: proof
Choose $r > 0$ with the square $[a - r, a + r] \times [b - r, b + r]$ in $U$, and let $0 < |h|, |k| < r$.

Take the first grouping, $S(h, k) = g(a + h) - g(a)$ with $g(x) = f(x, b + k) - f(x, b)$. The function $g$ is differentiable between $a$ and $a + h$ with $g'(x) = f_x(x, b + k) - f_x(x, b)$. By the mean value theorem (@thm:mean-value) there is a $\xi$ between $a$ and $a + h$ with
$$ S(h, k) = h \, \big( f_x(\xi, b + k) - f_x(\xi, b) \big) . $$
The function $y \mapsto f_x(\xi, y)$ has the derivative $f_{xy}(\xi, y)$. By the mean value theorem again there is an $\eta$ between $b$ and $b + k$ with
$$ S(h, k) = hk \, f_{xy}(\xi, \eta) . $$
The second grouping gives in the same way a point $(\xi', \eta')$ of the rectangle with $S(h, k) = hk \, f_{yx}(\xi', \eta')$. So
$$ f_{xy}(\xi, \eta) = f_{yx}(\xi', \eta') . $$
Now let $h = k \to 0$. Both points tend to $(a, b)$, since they lie in the rectangle with corners $(a, b)$ and $(a + h, b + k)$. By the continuity of $f_{xy}$ and $f_{yx}$ at $(a, b)$, the left side tends to $f_{xy}(a, b)$ and the right side to $f_{yx}(a, b)$. So the two limits agree.
:::

In $n$ variables two of the coordinates play the roles of $x$ and $y$ and the others stay fixed. So the theorem gives $\partial_j \partial_i f(\mathbf{a}) = \partial_i \partial_j f(\mathbf{a})$ whenever both mixed partial derivatives are continuous at $\mathbf{a}$.

::: proposition prop:hessian-symmetric (The Hessian matrix is symmetric)
Let $U \subseteq \mathbb{R}^n$ be open and let $f \colon U \to \mathbb{R}$ have continuous second partial derivatives on $U$. Then $H_f(\mathbf{a})$ is a symmetric matrix for each $\mathbf{a} \in U$.
:::

::: proof
The entry $(i, j)$ is $\partial_j \partial_i f(\mathbf{a})$ and the entry $(j, i)$ is $\partial_i \partial_j f(\mathbf{a})$. Apply @thm:schwarz to the function of $x_i$ and $x_j$ that you get from $f$ when the other coordinates are fixed at those of $\mathbf{a}$.
:::

::: lean prop:hessian-symmetric
:::

The continuity cannot be dropped. The next example is due to Peano.

::: example ex:hder-peano-counterexample (Mixed partial derivatives that differ)
Let
$$ f(x, y) = \frac{xy(x^2 - y^2)}{x^2 + y^2} \quad \text{for } (x, y) \ne (0, 0), \qquad f(0, 0) = 0 . $$
For $(x, y) \ne (0, 0)$ the quotient rule gives
$$ f_x(x, y) = \frac{y(x^4 + 4x^2 y^2 - y^4)}{(x^2 + y^2)^2} , \qquad f_y(x, y) = \frac{x(x^4 - 4x^2 y^2 - y^4)}{(x^2 + y^2)^2} . $$
At the origin $f(x, 0) = 0$ and $f(0, y) = 0$, so $f_x(0, 0) = f_y(0, 0) = 0$. The formulas then give $f_x(0, y) = -y$ for all $y$ and $f_y(x, 0) = x$ for all $x$. So
$$ f_{xy}(0, 0) = \frac{d}{dy} (-y) = -1 , \qquad f_{yx}(0, 0) = \frac{d}{dx} \, x = 1 . $$
The function is of class $C^1$: since $|x^4 + 4x^2y^2 - y^4| \le 3(x^2 + y^2)^2$, we have $|f_x(x, y)| \le 3|y|$, and in the same way $|f_y(x, y)| \le 3|x|$, so both partial derivatives are continuous at the origin. Away from the origin a longer computation gives
$$ f_{xy}(x, y) = f_{yx}(x, y) = \frac{(x^2 - y^2)(x^4 + 10x^2y^2 + y^4)}{(x^2 + y^2)^3} . $$
This is $1$ on the $x$-axis and $-1$ on the $y$-axis, so it has no limit at the origin. @thm:schwarz does not apply, and its conclusion fails. @fig:hder-schwarz-counterexample shows the graph and the two slopes.
:::

::: figure fig:hder-schwarz-counterexample {fig=n2-schwarz-counterexample width=0.95}
Peano's example. (a) The graph of $f(x, y) = xy(x^2 - y^2)/(x^2 + y^2)$ over a square around the origin; it is flat to first order at the origin. (b) The two functions behind the mixed partial derivatives: $f_x(0, y) = -y$ has the slope $-1$, so $f_{xy}(0, 0) = -1$, while $f_y(x, 0) = x$ has the slope $1$, so $f_{yx}(0, 0) = 1$.
:::

::: check chk:hder-schwarz
1. Compute $S(h, k)$ for $f(x, y) = xy$ at $(0, 0)$ and divide by $hk$.
2. In @ex:hder-peano-counterexample, check the formula $f_x(0, y) = -y$ from the definition of the partial derivative, without the general formula for $f_x$.
:::
