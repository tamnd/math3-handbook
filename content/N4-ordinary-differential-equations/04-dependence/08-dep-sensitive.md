---
title: Sensitive dependence
---

The theorems of this chapter hold on each bounded interval of time. A small change of the start gives a small change of the solution up to a given time $T$. A method with a small step gives a small error up to $T$. Both bounds contain the factor $e^{LT}$. This section looks at an equation where this factor is real: the solutions part at an exponential rate, and yet they stay in a bounded set. The opening figure of the chapter showed two of its solutions.

## The Lorenz equations

In 1963 Lorenz studied a model of convection in a layer of fluid heated from below, cut down to three equations [@lorenz1963]:
$$ x' = \sigma (y - x) , \qquad y' = x (\rho - z) - y , \qquad z' = xy - \beta z , $$ {#eq:dep-lorenz}
with $\sigma = 10$, $\rho = 28$ and $\beta = 8/3$. Roughly, $x$ measures the speed of the rolling motion and $y$ and $z$ measure the differences of temperature. The right side is a polynomial, so the flow is of class $C^\infty$ (@cor:dep-ck) on its domain.

The equilibria solve $y = x$, $x(\rho - 1 - z) = 0$ and $x^2 = \beta z$. So they are the origin and the two points
$$ C_\pm = \big( \pm\sqrt{\beta(\rho - 1)}, \, \pm\sqrt{\beta(\rho - 1)}, \, \rho - 1 \big) = \big( \pm\sqrt{72}, \, \pm\sqrt{72}, \, 27 \big) . $$
At the origin the Jacobian matrix has the block $\begin{bmatrix} -10 & 10 \\ 28 & -1 \end{bmatrix}$ in $(x, y)$, with the trace $-11$ and the determinant $-270$. So it has one positive eigenvalue, about $11.8$, and the origin repels solutions in one direction. The divergence of the field is
$$ \operatorname{div} \mathbf{f} = -\sigma - 1 - \beta = -\tfrac{41}{3} $$
everywhere. By @prop:dep-volume each region of initial states loses volume by the factor $e^{-41t/3}$.

Volume shrinks, but the solutions do not all go to an equilibrium. A solution goes round $C_+$ a few times, crosses to go round $C_-$ a few times, and so on, in a pattern that never repeats. @fig:dep-lorenz shows one solution in the $(x, z)$ plane. It stays in a bounded part of space, as the next proposition proves.

::: proposition prop:dep-lorenz-bounded (The Lorenz solutions are bounded)
Let $V(x, y, z) = x^2 + y^2 + (z - \sigma - \rho)^2$. Along each solution of @eq:dep-lorenz,
$$ \frac{d}{dt} V = -2 \big( \sigma x^2 + y^2 + \beta z^2 - \beta(\sigma + \rho) z \big) . $$
There is a number $M$ such that $V(\mathbf{x}(t)) \le \max\big(V(\mathbf{x}(0)), M\big)$ for all $t \ge 0$. In particular, each solution exists for all $t \ge 0$ and stays bounded.
:::

::: proof
The derivative of $V$ along a solution is
$$ 2x \sigma(y - x) + 2y \big( x(\rho - z) - y \big) + 2(z - \sigma - \rho)(xy - \beta z) . $$
The terms in $xy$ are $2\sigma xy + 2\rho xy - 2(\sigma + \rho) xy = 0$, and the terms $-2xyz$ and $2xyz$ cancel. What remains is $-2\sigma x^2 - 2y^2 - 2\beta z^2 + 2\beta(\sigma + \rho)z$, the formula.

The set $E$ where $\sigma x^2 + y^2 + \beta z^2 \le \beta(\sigma + \rho) z$ is an ellipsoid, so it is compact, and $V$ has a maximum $M$ on it. Outside $E$, $\frac{d}{dt}V < 0$. Let $c = \max(V(\mathbf{x}(0)), M)$, and suppose $V(\mathbf{x}(t)) > c$ for some $t > 0$ in the maximal interval. Let $s$ be the last time before $t$ with $V(\mathbf{x}(s)) = c$. On $(s, t]$, $V(\mathbf{x}) > c \ge M$, so $\mathbf{x}$ lies outside $E$, and $V$ decreases there. Then $V(\mathbf{x}(t)) < V(\mathbf{x}(s)) = c$, which is false. So the solution stays in the compact set $\{V \le c\}$, and by @thm:exu-blowup it exists for all $t \ge 0$.
:::

::: lean prop:dep-lorenz-bounded
:::

::: figure fig:dep-lorenz {fig=n4-dep-lorenz width=0.55}
One solution of the Lorenz equations for $0 \le t \le 40$, from a start near the attractor, drawn in the $(x, z)$ plane. The dots mark the equilibria $C_\pm$ with $z = 27$, which the solution circles in turn. The origin is the third equilibrium.
:::

The proposition says that each solution comes into the region $\{V \le M\}$ and stays bounded. Together with the loss of volume, this means that the solutions crowd onto a bounded set of volume $0$. This set is called the Lorenz attractor, and the figure shows a part of it. Its shape is the subject of Volume N10.

## Two starts

The opening figure used the start $\boldsymbol{\xi} \approx (13.79, 12.95, 34.90)$, the point that the solution from $(1, 1, 1)$ reaches at the time $20$, and the second start $\boldsymbol{\xi} + 10^{-8} \mathbf{e}_1$. Both solutions were computed by the Runge-Kutta method with $h = 0.001$. @fig:dep-error-growth shows their distance $d(t)$ on a logarithmic scale. Up to $d \approx 10^{-2}$ the logarithm of $d$ grows along a line, with many small waves, and a line fitted to this part has the slope $0.88$. So the distance grows on average like $e^{0.88 t}$. The distance first reaches $1$ at $t \approx 18.2$, with the step $0.001$ and with the step $0.0005$. After that it stops growing, since both solutions stay on the bounded attractor, and it moves up and down between about $1$ and the size of the attractor.

::: figure fig:dep-error-growth {fig=n4-dep-error-growth width=0.8}
The distance $d(t)$ in $\mathbb{R}^3$ of the two Lorenz solutions of the opening figure, which start at the distance $10^{-8}$, on a logarithmic scale. The dashed line has the slope $0.88$ fitted to the part where $d < 10^{-2}$. After the time $18$ the distance is of the size of the attractor and stops growing.
:::

By @eq:dep-two-starts the distance can grow at most like $e^{Lt}$, with a Lipschitz constant $L$ on a region that contains the attractor. Along the computed solution the operator norm $\lVert D\mathbf{f} \rVert$ reaches about $30$, so the bound allows far more than the growth seen. The true rate comes from the variational equation. Along the solution, $X(t)$ stretches one direction by about $e^{0.88t}$ on average, while $\det X(t) = e^{-41t/3}$ by Liouville's formula.

The behaviour of the figure has a name.

::: definition def:dep-sensitive (Sensitive dependence on initial conditions)
Let $A$ be an invariant set of a flow $\varphi$ on which all solutions exist for $t \ge 0$. The flow has **sensitive dependence on initial conditions** on $A$ if there is a $\delta > 0$ with the following property. For each $\boldsymbol{\xi} \in A$ and each $\varepsilon > 0$ there are a point $\boldsymbol{\eta} \in A$ with $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \varepsilon$ and a time $t \ge 0$ with $\lVert \varphi_t(\boldsymbol{\eta}) - \varphi_t(\boldsymbol{\xi}) \rVert \ge \delta$.
:::

::: lean def:dep-sensitive
:::

The definition does not contradict @prop:dep-flow-continuous. Continuity fixes the time $T$ first, and then asks for a small $\varepsilon$. Sensitive dependence fixes $\varepsilon$ first, and then lets the time grow. By @eq:dep-two-starts the time $t$ in the definition is at least $\tfrac1L \log(\delta/\varepsilon)$, so it grows only like the logarithm of the precision.

The definition is of interest on a bounded set. The flow $\varphi_t(\xi) = \xi e^t$ of $x' = x$ on $\mathbb{R}$ has sensitive dependence, but its solutions leave every bounded set. In the Lorenz flow the solutions stay bounded, and nearby solutions part. Lorenz drew from his computations that slightly different initial states can evolve into considerably different states [@lorenz1963]. A proof that his flow has sensitive dependence is much harder and is beyond this book.

## What a computation can give

A numerical method makes a small error in each step, and on the Lorenz attractor the equation grows these errors like a change of the start. So a computed solution is close to the exact solution only for a limited time. The two runs from $\boldsymbol{\xi}$ with the steps $0.001$ and $0.0005$ differ by $5.4 \cdot 10^{-6}$ at the time $10$, and their distance reaches $1$ at $t \approx 21.8$. Even errors of rounding, of the size $10^{-16}$, grow to the size $1$ in a time of about $40$ at the rate $0.88$. No method in floating point arithmetic computes the solution from $\boldsymbol{\xi}$ at the time $100$.

What survives is the statistics of the motion. Over $[20, 220]$ the time mean of $z(t)$, computed from three starts with two step sizes each, lies between $23.49$ and $23.71$ in all six runs, although the six solutions differ completely.

The tolerance of a solver as in @sec:dep-step-control does not change this. It controls the error of each step, and the global error is then about $\mathrm{tol}$ times the growth factor $e^{0.88t}$. For the spring of the last section the factor was about $1$. On the attractor the factor is about $4 \cdot 10^{7}$ at $t = 20$ and $10^{38}$ at $t = 100$.

::: check chk:dep-sensitive
1. Check that $C_+ = (\sqrt{72}, \sqrt{72}, 27)$ is an equilibrium of @eq:dep-lorenz.
2. Two solutions of a system part at the rate $e^{0.9t}$. The start is known to $10^{-6}$, and the solution is useful while the error is below $0.1$. For how long is it useful? How long with a start known to $10^{-12}$?
3. Does the rotation $x' = -y$, $y' = x$ have sensitive dependence on initial conditions on the unit circle? Why?
:::
