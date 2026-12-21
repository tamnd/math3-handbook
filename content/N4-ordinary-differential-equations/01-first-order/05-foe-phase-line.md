---
title: Autonomous equations and the phase line
---

The logistic equation $y' = ry(1 - y/K)$ has a right side that does not depend on $t$. For such equations the direction field is the same on every vertical line, and a picture on one line describes all solutions. This section makes that statement precise.

::: definition def:foe-autonomous (Autonomous equation)
An equation $y' = f(y)$, in which the right side depends on $y$ and not on $t$, is an **autonomous equation**. We take $f$ of class $C^1$ on an open interval $I$, so that $f$ is locally Lipschitz and @thm:picard-lindelof gives a unique solution through each point of $\mathbb{R} \times I$.
:::

::: lean def:foe-autonomous
:::

If $y$ is a solution of an autonomous equation, then so is each shift $t \mapsto y(t - s)$, since $\frac{d}{dt} y(t - s) = f(y(t - s))$. So the solutions with $y(t_0) = y_0$ are shifts of the solution with $y(0) = y_0$, and it is enough to study the initial time $0$.

::: definition def:foe-equilibrium (Equilibrium)
A point $c \in I$ with $f(c) = 0$ is an **equilibrium** of $y' = f(y)$. The constant function $y = c$ is then a solution, an equilibrium solution.
:::

::: lean def:foe-equilibrium
:::

## The behaviour of one solution

::: theorem thm:foe-phase-line (Solutions of an autonomous equation)
Let $f$ be of class $C^1$ on an open interval $I$, and let $y$ be a solution of $y' = f(y)$ with $y(0) = y_0$, on its largest interval of existence.

1. If $f(y_0) = 0$, then $y$ is the constant $y_0$.
2. If $f(y_0) \ne 0$, then $f(y(t))$ has the sign of $f(y_0)$ for all $t$, and $y$ is strictly monotone.
3. Let $a < y_0 < b$ be equilibria with $f > 0$ on $(a, b)$. Then $y$ exists for all $t \in \mathbb{R}$, it increases, and $y(t) \to b$ as $t \to \infty$ and $y(t) \to a$ as $t \to -\infty$. The same holds with $f < 0$ on $(a, b)$, with the roles of $a$ and $b$ exchanged.
:::

::: proof
1. The constant $y_0$ is a solution, and solutions are unique.

2. If $f(y(t_1)) = 0$ for some $t_1$, then $y(t_1)$ is an equilibrium, and by uniqueness $y$ is the constant $y(t_1)$. Then $f(y_0) = 0$, which is false. So the continuous function $t \mapsto f(y(t))$ has no zeros, and by the intermediate value theorem it keeps one sign. Since $y' = f(y)$, the function $y$ is strictly monotone.

3. The solution can not reach $a$ or $b$, by part 2, so it stays in $(a, b)$ and increases. Let $L$ be the Lipschitz constant of $f$ on $[a, b]$. Define
$$ G(z) = \int_{y_0}^{z} \frac{ds}{f(s)} \qquad (a < z < b) . $$ {#eq:foe-time-map}
By the chain rule, $\frac{d}{dt} G(y(t)) = y'(t)/f(y(t)) = 1$, so $G(y(t)) = t$ for all $t$ in the interval of existence. Now $0 < f(s) = f(s) - f(b) \le L (b - s)$ for $s < b$, so
$$ G(z) \ge \int_{y_0}^{z} \frac{ds}{L (b - s)} = \frac{1}{L} \ln \frac{b - y_0}{b - z} \to \infty \quad (z \to b) . $$
The solution exists for all $t$. To see it, let $g = f$ on $[a, b]$ and $g = 0$ outside. Since $f(a) = f(b) = 0$, the function $g$ is continuous and Lipschitz with the constant $L$ on all of $\mathbb{R}$, so by @thm:cmap-picard-lindelof the equation $y' = g(y)$ has a solution with $y(0) = y_0$ on each interval $[-T, T]$. By part 2 for $g$ it stays in $(a, b)$, where $g = f$, so it is our solution. Being increasing and bounded, $y$ has a limit $y_\infty \le b$ as $t \to \infty$. If $y_\infty < b$, then $G(y(t)) \le G(y_\infty) < \infty$ for all $t$, which contradicts $G(y(t)) = t$. So $y_\infty = b$. The limit at $-\infty$ is $a$ by the same argument with $f(s) - f(a) \le L(s - a)$.
:::

Part 3 uses the Lipschitz condition at the equilibria. Without it, a solution can reach an equilibrium in finite time, as @exr:foe-continuous-f shows for $y' = -2\sqrt{|y|}$.

The formula $G(y(t)) = t$ is the solution of the separable equation $dy/f(y) = dt$. The theorem uses it only to measure time, and we do not need to invert $G$.

## The phase line

By @thm:foe-phase-line, the behaviour of each solution is fixed by the equilibria and the sign of $f$ between them. We draw this on a line. The **phase line** of $y' = f(y)$ is the interval $I$ with the equilibria marked as points, and with an arrow on each interval between equilibria: upward where $f > 0$ and downward where $f < 0$.

::: example ex:foe-phase-line (A cubic)
For $y' = y(1 - y)(y - 2)$ the equilibria are $0$, $1$ and $2$. The sign of $f$ is $+$ on $(-\infty, 0)$, $-$ on $(0, 1)$, $+$ on $(1, 2)$ and $-$ on $(2, \infty)$. So the solutions between $0$ and $1$ decrease to $0$, and the solutions between $1$ and $2$ increase to $2$; backward in time, both tend to $1$. A solution above $2$ decreases to $2$, and a solution below $0$ increases to $0$; backward in time, both go to infinity in finite time, as for $y' = -y^3$. @fig:foe-phase-line shows the phase line on the left of the solutions.
:::

::: figure fig:foe-phase-line {fig=n4-foe-phase-line width=0.8}
Solutions of $y' = y(1 - y)(y - 2)$ and its phase line (left). The equilibria $0$ and $2$ attract, and the equilibrium $1$ repels. The solutions are shifts of one another along each band between equilibria.
:::

An equilibrium $c$ is a [sink]{.idx} if nearby solutions on both sides tend to $c$, and a [source]{.idx} if they move away on both sides. It is [semistable]{.idx} if they tend to $c$ on one side and move away on the other. These words are local versions of the stability that Chapter 10 defines for systems.

::: proposition prop:foe-sign-test (The derivative test)
Let $c$ be an equilibrium of $y' = f(y)$. If $f'(c) < 0$, then $c$ is a sink. If $f'(c) > 0$, then $c$ is a source.
:::

::: proof
If $f'(c) < 0$, then $f(y)/(y - c) \to f'(c) < 0$ as $y \to c$, so there is $\delta > 0$ with $f > 0$ on $(c - \delta, c)$ and $f < 0$ on $(c, c + \delta)$. By part 3 of @thm:foe-phase-line, the solutions that start in these two intervals tend to $c$. The case $f'(c) > 0$ is the same with the signs reversed and the limit at $-\infty$.
:::

When $f'(c) = 0$ the test says nothing. The three equations $y' = -y^3$, $y' = y^3$ and $y' = y^2$ have $f'(0) = 0$, and $0$ is a sink, a source and a semistable equilibrium. Near a sink, a solution of $y' = f(y)$ satisfies $y - c \approx C e^{f'(c) t}$, so the number $-f'(c)$ is the rate of approach. For $y' = -y^3$ the approach is slower than any exponential: the solution $y = 1/\sqrt{2t + 1}$ has $y \to 0$ like $t^{-1/2}$.

::: pitfall pit:foe-equilibrium-in-time
A solution does not reach a sink in finite time, and the theorem proves it: the equilibrium solution is the only solution through $c$. Plots of numerical solutions often seem to reach the equilibrium, because the distance falls below the width of the line. The claim "the solution reaches $c$ at $t = 3$" is false whenever $f$ is Lipschitz near $c$.
:::

## Harvesting

Let $y$ be a fish population in units of the carrying capacity, with logistic growth at rate $1$, and let the fish be caught at a constant rate $h \ge 0$:
$$ y' = y (1 - y) - h . $$ {#eq:foe-harvest}
The equilibria solve $y^2 - y + h = 0$. For $h < \tfrac14$ there are two,
$$ y_\pm = \frac{1 \pm \sqrt{1 - 4h}}{2} , $$
and $f > 0$ between them. So the larger one $y_+$ is a sink and the smaller one $y_-$ is a source. A population above $y_-$ survives and tends to $y_+$. A population below $y_-$ decreases and reaches $0$ in finite time, which means that the fishery collapses. For $h = 0.16$ the two equilibria are $0.2$ and $0.8$. @fig:foe-harvest shows this case and two larger rates.

::: figure fig:foe-harvest {fig=n4-foe-harvest width=1.0}
Solutions of $y' = y(1 - y) - h$ for $h = 0.16$ (left), $h = 0.25$ (middle) and $h = 0.3$ (right). The sink and the source come together at $y = \tfrac12$ when $h = \tfrac14$ and then disappear, and all solutions reach $0$.
:::

For $h = \tfrac14$ the two equilibria meet at $\tfrac12$, where $f'(\tfrac12) = 0$; it is semistable. For $h > \tfrac14$ there is no equilibrium, $f < 0$ everywhere, and every population dies out. The largest catch that the population can carry for ever is $h = \tfrac14$, the maximum of $y(1 - y)$; in the units of the logistic equation $y' = ry(1 - y/K)$ it is $rK/4$, the [maximum sustainable yield]{.idx}. A fishery that is run at that rate is at the edge: a small loss of fish moves the population below the semistable point, and it collapses. The change at $h = \frac14$ is the subject of the next section.

::: check chk:foe-phase-line
1. Draw the phase line of $y' = \sin y$ and classify its equilibria.
2. For $y' = y^2(1 - y)$, which equilibrium does the derivative test fail at, and what is its type?
3. In @eq:foe-harvest with $h = 0.16$ and $y(0) = 0.1$, does the population survive?
:::
