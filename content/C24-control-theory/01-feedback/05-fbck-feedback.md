---
title: Feedback
---

A tank holds water at a level that we want to keep at a set point. Let $x$ be the level minus the set point. We choose the inflow $u$, and a leak takes out $r$ per second, so $x' = u - r$. If we knew $r$, the open plan $u = r$ would hold $x = 0$. We do not know $r$, and $r$ changes from one day to the next. A rule that looks at $x$ needs no value of $r$. We meet two such rules here, and only the second one brings $x$ back to $0$.

## Open loop and closed loop

::: definition def:fbck-feedback (Open loop and closed loop) {lean="none: no Lean tie is planned"}
Let $x' = f(x, u)$ be a control system. An **open-loop control** is an admissible control $u(t)$ that is fixed in advance as a function of the time. A **state feedback** is a map $k : X \to U$ for which $F(x) = f(x, k(x))$ is of class $C^1$ on $X$. The **closed-loop system** of $k$ is $x' = F(x)$.
:::

The closed-loop system is a control system with one control value, so @thm:fbck-caratheodory gives exactly one maximal solution from each start. Along it, the control is $u(t) = k(x(t))$. Later chapters also use laws with less smoothness, which are only continuous or locally Lipschitz, and they say there what a solution of the closed loop is. A controller can also carry a state $z$ of its own, with $z' = g(x, z)$ and $u = k(x, z)$. The closed loop is then a system for the pair $(x, z)$. @fig:fbck-loop shows the loop: the controller reads the state and sets the control, and the plant feels the control and the disturbance.

::: figure fig:fbck-loop {fig=c24-fbck-loop width=0.8}
A closed loop. The plant gets the control $u$ and the disturbance $d$, and gives the state $x$. The measurement takes $x$ back to the controller, which sets $u$.
:::

## The proportional law and the integral law

::: proposition prop:fbck-integral (Proportional and integral control) {lean="none: no Lean tie is planned"}
Let $x' = a x + b u + d$ with real numbers $a$, $b \ne 0$, $\kappa$ and $\kappa_I$, and an unknown constant $d$.

1. Under the law $u = -\kappa x$, the solution converges for each start $x^0$ and each $d$ if and only if $b \kappa > a$. Its limit is then $d / (b \kappa - a)$.
2. Under the law $u(t) = -\kappa x(t) - \kappa_I \int_0^t x(s) \, ds$, we get $x(t) \to 0$ for each $x^0$ and each $d$ if and only if $b \kappa > a$ and $b \kappa_I > 0$. Then $u(t) \to -d / b$.
:::

::: proof
*Part 1.* Put $p = b \kappa - a$. The closed loop is $x' = -p x + d$. For $p \ne 0$ its solution is $x(t) = e^{-p t} x^0 + (1 - e^{-p t}) d / p$, and for $p = 0$ it is $x^0 + d t$. If $p > 0$, then $x(t) \to d / p$. If $p < 0$, the start $x^0 = 1$ with $d = 0$ gives $e^{|p| t} \to \infty$, and if $p = 0$, the pair $x^0 = 0$, $d = 1$ gives $t \to \infty$.

*Part 2.* Put $z(t) = \int_0^t x$ and $q = b \kappa_I$. The closed loop is the linear system $x' = -p x - q z + d$, $z' = x$, with $z(0) = 0$. By @prop:fbck-linear it has one solution on $[0, \infty)$, and it is $C^1$. Then $x' = -p x - q z + d$ is $C^1$ as well, and
$$ x'' + p x' + q x = 0 , \qquad x(0) = x^0 , \quad x'(0) = -p x^0 + d . $$ {#eq:fbck-second-order}
Conversely, let $y$ solve $y'' + p y' + q y = 0$. Take $x^0 = y(0)$ and $d = y'(0) + p y(0)$. Then $x$ and $y$ solve the same problem, and the uniqueness in @prop:fbck-linear, for the system of the pair $(y, y')$, gives $x = y$. So each start of the pair $(y, y')$ comes from one pair $(x^0, d)$, and the claim is: each solution of $y'' + p y' + q y = 0$ tends to $0$ if and only if $p > 0$ and $q > 0$.

Let $\lambda_1$ and $\lambda_2$ be the roots of $s^2 + p s + q$. By @thm:lsys-order-n-basis each solution is a sum of terms $c \, t^k e^{\lambda_j t}$. If $\operatorname{Re} \lambda_1 < 0$ and $\operatorname{Re} \lambda_2 < 0$, then each term tends to $0$, and so does each solution. If a root has a real part $\alpha \ge 0$, then we can take it as $\lambda = \alpha + i \beta$ with $\beta \ge 0$, since the roots of a real polynomial come in conjugate pairs. The real solution $e^{\alpha t} \cos \beta t$ is at least $1$ at the times $2 \pi k / \beta$, or at all times for $\beta = 0$. So it does not tend to $0$.

It remains to show that both roots lie in $\operatorname{Re} s < 0$ if and only if $p > 0$ and $q > 0$. We have $\lambda_1 + \lambda_2 = -p$ and $\lambda_1 \lambda_2 = q$. If the roots are real, then $q > 0$ says that they have one sign, and $p > 0$ says that this sign is negative. If they are $\alpha \pm i \beta$ with $\beta \ne 0$, then $q = \alpha^2 + \beta^2 > 0$ always, and $-p = 2 \alpha$.

Last, let $x \to 0$. The function $x'$ is also a sum of terms $c \, t^k e^{\lambda_j t}$, so $x' \to 0$. Then $q z = d - p x - x' \to d$, and $u = -\kappa x - \kappa_I z \to -\kappa_I d / (b \kappa_I) = -d / b$.
:::

The law of part 2 is **integral control**. It finds the disturbance without a measurement of it: the integral $z$ of the error grows until the control cancels $d$. The law of part 1 is proportional control. It leaves the error $d / (b \kappa - a)$, which a large gain makes small but never $0$ for $d \ne 0$.

## Examples

In the tank, $a = 0$, $b = 1$ and $d = -r$. Let the leak be $r = 1$ and the start $x^0 = 0$. The law $u = -2 x$ gives $x(t) = -(1 - e^{-2 t}) / 2$, and the level stays $0.5$ below the set point. The law with $\kappa = \kappa_I = 2$ gives $x'' + 2 x' + 2 x = 0$ with $x(0) = 0$ and $x'(0) = d = -1$. The roots are $-1 \pm i$, so $x(t) = -e^{-t} \sin t$. The control tends to $-d / b = 1$, the leak. @fig:fbck-integral shows the two errors.

::: figure fig:fbck-integral {fig=c24-fbck-integral width=0.8}
The error of the tank $x' = u - 1$ from $x(0) = 0$. The proportional law $u = -2 x$ leaves the error $-0.5$. The integral law with $\kappa = \kappa_I = 2$ gives $-e^{-t} \sin t$, which tends to $0$.
:::

The hypothesis that $d$ is constant matters. Let $d(t) = d_0 + c t$, a disturbance that drifts. The same proof gives $x'' + p x' + q x = c$, and the constant $c / q$ solves this equation. For $p > 0$ and $q > 0$, each solution is $c / q$ plus a solution of @eq:fbck-second-order, so $x(t) \to c / q$, which is not $0$ for $c \ne 0$. For the tank with the leak $r(t) = 1 + 0.1 t$ and $\kappa_I = 2$, the error tends to $-0.05$.

::: check chk:fbck-feedback
1. For $x' = x + u + d$ under $u = -3 x$, find the limit of $x$.
2. For which $\kappa_I$ does $x' = -x + u + d$ under $u = -\kappa_I \int_0^t x$ give $x \to 0$?
3. Why does part 2 need $b \kappa_I > 0$ even when $b \kappa > a$?
:::
