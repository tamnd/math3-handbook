---
title: Second-order conditions and saddles
---

An ε-stationary point may be a saddle. This section turns the second-order conditions of Chapter 3 into a goal for methods, and follows gradient descent near one saddle.

## Second-order stationary points

Let $f$ be of class $C^2$. By @prop:kkt-second-order-unconstrained, a local minimizer $x^*$ has $\nabla f(x^*) = 0$ and a positive semidefinite Hessian $\nabla^2 f(x^*)$, and a critical point with a positive definite Hessian is a strict local minimizer. With constraints, @thm:kkt-second-order tests the Hessian of the Lagrange function on the critical cone. We use the first condition as a goal. We write $\lambda_{\min}(H)$ for the smallest eigenvalue of a symmetric matrix $H$, so that $H$ is positive semidefinite exactly when $\lambda_{\min}(H) \ge 0$.

::: definition def:ncvx-second-order-stationary (Second-order stationary point)
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$. A point $x$ is a **second-order stationary point** of $f$ if $\nabla f(x) = 0$ and $\lambda_{\min}(\nabla^2 f(x)) \ge 0$. Let the Hessian be Lipschitz with the constant $\rho$, and let $\varepsilon > 0$. A point $x$ is an ε-second-order stationary point if
$$ \lVert \nabla f(x) \rVert \le \varepsilon \qquad \text{and} \qquad \lambda_{\min} \big( \nabla^2 f(x) \big) \ge -\sqrt{\rho \varepsilon} . $$ {#eq:ncvx-eps-second-order}
:::

::: lean def:ncvx-second-order-stationary
:::

The two tolerances scale alike: $\sqrt{\rho \varepsilon}$ has the units of the Hessian. The scaling comes from the cubic regularization of Newton's method of Y. Nesterov and B. Polyak, which finds such points [@nesterov2018, Section 4.1].

::: definition def:ncvx-strict-saddle (Strict saddle point)
Let $f$ be of class $C^2$. A critical point $x$ of $f$ is a **strict saddle point** if $\lambda_{\min}(\nabla^2 f(x)) < 0$.
:::

::: lean def:ncvx-strict-saddle
:::

At a strict saddle there is a direction $d$ with $d^{\mathsf T} \nabla^2 f(x) d < 0$, a direction of negative curvature, and $f$ decreases along it at second order. So a strict saddle is not a local minimizer. Each critical point of a $C^2$ function is either a second-order stationary point or a strict saddle. The trouble is that a second-order stationary point need not be a local minimizer. The function $f(x, y) = x^2 + y^3$ has the single critical point $0$, with the Hessian $\operatorname{diag}(2, 0)$, which is positive semidefinite. Yet $f(0, y) = y^3 < 0$ for $y < 0$. @sec:ncvx-hard shows that no efficient test can decide such cases in general. Second-order stationarity is the goal that methods can reach.

## A function with one saddle

The function
$$ f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4 $$ {#eq:ncvx-saddle}
is the model of this chapter (@fig:ncvx-opening), with the Hessian $\operatorname{diag}(1, 3y^2 - 1)$.

::: proposition prop:ncvx-saddle-example (Gradient descent on a function with a saddle) {lean="none: the claims on the critical points and the runs of gradient descent need a long analysis of this function"}
For the function @eq:ncvx-saddle:

1. The critical points are $(0, 0)$, a strict saddle, and $(0, \pm 1)$, the two global minimizers, with $f = -\frac14$.
2. On the strip $S = \{ (x, y) : \lvert y \rvert \le \sqrt3 \}$ the gradient is Lipschitz with $L = 8$, and gradient descent with the step $t = \frac18$ maps $S$ into itself.
3. From a start in $S$, gradient descent with the step $\frac18$ converges to $(0, 1)$ if $y_0 > 0$, to $(0, -1)$ if $y_0 < 0$, and to the saddle $(0, 0)$ if $y_0 = 0$.
:::

::: proof
1. The gradient vanishes when $x = 0$ and $y(y^2 - 1) = 0$. At $0$ the Hessian is $\operatorname{diag}(1, -1)$, so $0$ is a strict saddle. At $(0, \pm 1)$ it is $\operatorname{diag}(1, 2)$. Since $-\frac12 y^2 + \frac14 y^4 = \frac14 (y^2 - 1)^2 - \frac14$, we have $f \ge -\frac14$, with equality exactly at $(0, \pm 1)$.
2. On $S$ the eigenvalues of the Hessian are $1$ and $3y^2 - 1 \in [-1, 8]$, so the gradient is Lipschitz with $L = 8$ on the convex set $S$. One step with $t = \frac18$ maps $(x, y)$ to $(\frac78 x, \varphi(y))$ with
$$ \varphi(y) = y - \frac{y^3 - y}{8} = \frac{y (9 - y^2)}{8} . $$
The function $\varphi$ is odd, and $\varphi'(y) = (9 - 3y^2)/8 \ge 0$ on $[-\sqrt3, \sqrt3]$. So $\varphi$ is increasing there, and $\lvert \varphi(y) \rvert \le \varphi(\sqrt3) = 3\sqrt3/4 < \sqrt3$.
3. The first coordinate is $(\frac78)^k x_0 \to 0$. The fixed points of $\varphi$ are the solutions of $y(1 - y^2) = 0$, that is $0$ and $\pm 1$. Let $0 < y < 1$. Then $\varphi(y) - y = y(1 - y^2)/8 > 0$ and $\varphi(y) < \varphi(1) = 1$, so the sequence $y_k$ increases and stays below $1$. Its limit is a fixed point in $(0, 1]$, so it is $1$. For $1 < y_0 \le \sqrt3$ the same argument shows that $y_k$ decreases to $1$. Negative $y_0$ follow by symmetry, and $y_0 = 0$ gives $y_k = 0$ for all $k$.
:::

The strip matters. From $y_0 = 3$ the step is too long for the local curvature: $\varphi(3) = 0$, and from there the iterates converge to the saddle.

## The stable manifold

The set of starts from which the iterates converge to the saddle is the line $y = 0$. It is the stable manifold of the fixed point $0$ of the map $g(x, y) = (\frac78 x, \varphi(y))$. The derivative $Dg(0) = \operatorname{diag}(\frac78, \frac98)$ has one eigenvalue below $1$ and one above, so $0$ is a hyperbolic fixed point of $g$. For flows, such a set is a manifold tangent to the stable directions (@thm:lzn-stable-manifold). N4 states this theorem and proves the case of a saddle in the plane, and N10 proves it in general (@thm:stm-stable-manifold-flows). @fig:ncvx-stable-manifold shows the paths near the saddle.

::: figure fig:ncvx-stable-manifold {fig=c4-ncvx-stable-manifold width=0.8}
Gradient descent with the step $\frac18$ near the saddle of $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$, from $x_0 = \pm 1.2$ with $y_0 \in \{0, \pm 0.002, \pm 0.02, \pm 0.1, \pm 0.35\}$. Each step multiplies $x$ by $\frac78$ and, near the saddle, $y$ by about $\frac98$. The paths with $y_0 = 0$ stay on the line $y = 0$, the stable manifold, and converge to the saddle. The others come close to the saddle and leave it along the $y$-axis toward $(0, \pm 1)$, the later the smaller $\lvert y_0 \rvert$ is.
:::

The line $y = 0$ has area zero, so a start drawn at random avoids it with probability $1$. The test `TestRandomStarts` draws $1000$ starts uniformly from $[-1, 1]^2$, with the seed $12$, and the function `Run` runs gradient descent with the step $\frac18$ from each until $\lVert \nabla f \rVert \le 10^{-10}$. All of them end at the minimizer on the side of their $y_0$: $504$ at $(0, 1)$ and $496$ at $(0, -1)$. The iterates spend on average $3.60$ steps within the distance $\frac12$ of the saddle, and at most $56$. The longest run takes $173$ steps.

## Slow escape

A start close to the stable manifold escapes, but late. Near the saddle $y$ grows by about the factor $\frac98$ per step, so from $y_0 = \delta$ the iterates need about $\log(1/(2\delta))/\log(9/8)$ steps to reach $\lvert y \rvert = \frac12$. From $(1, \delta)$, the count of iterates within $\frac12$ of the saddle is $9, 29, 48, \dots, 224$ for $\delta = 10^{-1}, 10^{-2}, \dots, 10^{-12}$ (`TestSlowEscape`). Each factor $10$ in $\delta$ costs about $19.5$ steps, as @fig:ncvx-slow-escape shows.

::: figure fig:ncvx-slow-escape {fig=c4-ncvx-slow-escape width=0.8}
The number of iterates of gradient descent with the step $\frac18$ within the distance $\frac12$ of the saddle of @eq:ncvx-saddle, from $(1, \delta)$, against $\delta = 10^{-1}, \dots, 10^{-12}$ on a logarithmic axis. The dots are the counts $9, 29, 48, \dots, 224$. The line is $\log(1/(2\delta))/\log(\frac98)$, with the slope $19.55$ per factor $10$ in $\delta$. The time spent near a saddle grows like $\log(1/\delta)$.
:::

The constant is $1/\log(1 + t \lvert \lambda_{\min} \rvert)$, large when the negative curvature is weak, and a path may pass many saddles in a row.

::: check chk:ncvx-saddles
Let $f(x, y) = x^2 + y^3$ on the strip $\lvert y \rvert \le \frac16$. Show that $0$ is a second-order stationary point that is not a local minimizer. Run gradient descent with the step $t = \frac14$ from $(1, y_0)$ with $0 < y_0 \le \frac16$. Where do the iterates go? Is the set of starts that converge to $0$ of area zero? Which hypothesis of @def:ncvx-strict-saddle fails?
:::
