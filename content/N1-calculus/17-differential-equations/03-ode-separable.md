---
title: Separable equations
---

An equation $y' = g(x)\,h(y)$, where the right side is a function of $x$ times a function of $y$, is a **separable equation**. Examples are $y' = ky$, $y' = xy$ and $y' = y^2$. The idea of the method is to divide by $h(y)$ and to integrate both sides. Suppose that $h(y_0) \ne 0$. Let $H$ be an antiderivative of $1/h$ near $y_0$ and $G$ an antiderivative of $g$. For a solution $y$, the chain rule gives
$$ \frac{d}{dx} H\big(y(x)\big) = \frac{y'(x)}{h(y(x))} = g(x) , $$
so $H(y(x)) = G(x) + C$. If we can solve this equation for $y(x)$, we have the solution.

::: proposition prop:ode-separable (Separation of variables)
Let $g$ be continuous on an open interval $I$ and $h$ continuous on an open interval $J$. Let $x_0 \in I$ and $y_0 \in J$ with $h(y_0) \ne 0$, and let $J_0 \subseteq J$ be an open interval around $y_0$ on which $h$ has no zero. Let
$$ G(x) = \int_{x_0}^x g(t)\,dt, \qquad H(y) = \int_{y_0}^y \frac{dt}{h(t)} \quad (y \in J_0) . $$
A function $y$ on an interval $I_0 \subseteq I$ that contains $x_0$, with values in $J_0$, solves $y' = g(x)h(y)$, $y(x_0) = y_0$, if and only if $H(y(x)) = G(x)$ for all $x \in I_0$. There is such a solution on an open interval around $x_0$, and on each interval it is unique.
:::

::: proof
The function $1/h$ is continuous and has no zero on $J_0$, so by the intermediate value theorem (@thm:intermediate-value) it has one sign there. By @thm:ftc-first, $H' = 1/h$, so $H$ is strictly monotone on $J_0$, and $H(J_0)$ is an open interval that contains $H(y_0) = 0$.

If $y$ is a solution, then $(H \circ y)' = y'/h(y) = g = G'$ by the chain rule. The two functions $H \circ y$ and $G$ have the same derivative and the value 0 at $x_0$, so they agree on $I_0$ by @prop:zero-derivative-constant. Conversely, let $H(y(x)) = G(x)$ on $I_0$. Then $y = H^{-1} \circ G$. By @thm:inverse-derivative the inverse $H^{-1}$ is differentiable with derivative $1/H'(H^{-1}(s)) = h(H^{-1}(s))$, so $y' = h(y)\, g$ by the chain rule, and $y(x_0) = H^{-1}(0) = y_0$.

The function $G$ is continuous with $G(x_0) = 0$, and $H(J_0)$ is an open interval around 0. So $G(x) \in H(J_0)$ for all $x$ in an open interval around $x_0$, and there $y = H^{-1} \circ G$ is a solution. On each interval $I_0$ the solution must be $H^{-1} \circ G$, because $H$ is injective.
:::

::: lean prop:ode-separable
:::

::: example ex:ode-separable-blowup (The equation y' = y^2)
Solve $y' = y^2$, $y(0) = 1$. With $g = 1$ and $h(y) = y^2$, we get $\int_1^y dt/t^2 = 1 - 1/y$ and $G(x) = x$. So $1 - 1/y = x$, and
$$ y(x) = \frac{1}{1 - x} \qquad (x < 1) . $$
The solution exists on $(-\infty, 1)$ and tends to $\infty$ as $x \to 1$. For $y(0) = y_0 > 0$ the same steps give $y = y_0/(1 - y_0 x)$, which ends at $x = 1/y_0$: the larger the start, the sooner the end.
:::

::: pitfall pit:ode-lost-solutions (Division by zero loses solutions)
The method divides by $h(y)$. If $h(c) = 0$, then the constant function $y = c$ is a solution, and the formula of the method does not contain it. For $y' = y^2$ the solution $y = 0$ is lost, since no value of $C$ in $y = 1/(C - x)$ gives it. For $y' = 3y^{2/3}$ the loss is worse. The method gives $y = (x - c)^3$, and the zero solution can be joined to these curves, so that the problem with $y(0) = 0$ has infinitely many solutions (@sec:ode-picard).
:::

## The logistic equation

A population cannot grow like $e^{rt}$ for ever: the food runs out. In 1838 Verhulst proposed a growth rate that falls as the population $y$ approaches a limit $K$, the carrying capacity. This gives the **logistic equation**
$$ y' = r y \left( 1 - \frac{y}{K} \right), \qquad r, K > 0 . $$ {#eq:ode-logistic}
For small $y$ the factor in brackets is near 1, and $y$ grows like $e^{rt}$. Near $K$ the factor is near 0, and the growth stops. The constant functions $y = 0$ and $y = K$ are solutions.

Let $0 < y_0 < K$. Separate the variables, and use the partial fractions $\dfrac{K}{y(K - y)} = \dfrac1y + \dfrac{1}{K - y}$:
$$ \int \frac{K\,dy}{y(K - y)} = \ln \frac{y}{K - y} = rt + C . $$
At $t = 0$ this gives $C = \ln(y_0/(K - y_0))$. We solve for $y$ and get
$$ y(t) = \frac{K}{1 + \left( \dfrac{K}{y_0} - 1 \right) e^{-rt}} . $$ {#eq:ode-logistic-solution}
A direct check shows that @eq:ode-logistic-solution solves the problem for each $y_0 > 0$, also for $y_0 > K$, and for all $t \ge 0$. For $y_0 < K$ the solution increases to $K$. By @eq:ode-logistic the rate $y'$ is largest when $y = K/2$, so the curve is steepest when it crosses $K/2$, at $t^* = \ln(K/y_0 - 1)/r$. For $y_0 > K$ the solution decreases to $K$. @fig:ode-logistic shows five solutions.

::: figure fig:ode-logistic {fig=n1-logistic width=0.8}
Solutions of the logistic equation $y' = y(1 - y)$ with $r = K = 1$, for $y_0 = 0.02, 0.1, 0.5, 1.5, 2$. The dashed lines are $y = K = 1$ and $y = K/2$. Each solution below $K$ has the shape of an S. It is steepest where it crosses $K/2$, at $t^* = \ln(1/y_0 - 1)$, for example $t^* = 3.89$ for $y_0 = 0.02$.
:::

For $r = K = 1$ and $y_0 = 0.1$, @eq:ode-logistic-solution gives $y(4) = 1/(1 + 9e^{-4}) = 0.858486$. @sec:ode-euler computes the same value with Euler's method.

::: check chk:ode-separable
1. Solve $y' = e^{-y}$, $y(0) = 0$. On which interval does the solution exist?
2. Solve $y' = x/y$, $y(0) = 1$.
3. A logistic population has $r = 0.5$ per year, $K = 100$ and $y_0 = 10$. When does it reach 50?
:::
