---
title: Existence and uniqueness
---

The formulas of the last sections solve special equations. Most equations, such as $y' = x^2 + y^2$, have no solution in terms of the elementary functions. Then two questions come first. Does the initial value problem have a solution? Does it have only one? The second answer is not always yes.

::: example ex:ode-non-unique (Many solutions from one point)
Consider $y' = 3y^{2/3}$, $y(0) = 0$, where $y^{2/3} = (y^2)^{1/3} \ge 0$. The function $y = 0$ is a solution, and so is $y = x^3$, since $(x^3)' = 3x^2 = 3(x^3)^{2/3}$. For each $c \ge 0$ the function
$$ y_c(x) = \begin{cases} 0, & x \le c , \\ (x - c)^3, & x > c \end{cases} $$
is a solution too: both pieces solve the equation, and at $x = c$ both have the value 0 and the derivative 0. So the problem has infinitely many solutions (@fig:ode-non-uniqueness). A ball that rests at the top of this curve can start to roll at any moment.
:::

::: figure fig:ode-non-uniqueness {fig=n1-non-uniqueness width=0.8}
Solutions of $y' = 3y^{2/3}$ with $y(0) = 0$: the zero function and the functions $y_c$ for $c = 0, \tfrac12, 1, \tfrac32$, which stay at 0 up to $c$ and then follow $(x - c)^3$. For $x < 0$ the curve $x^3$ is drawn too. Through each point $(p, 0)$ with $p > 0$ go infinitely many solutions: the zero function, which stays on the axis, and each $y_c$ with $c \ge p$, which leaves the axis at $c$.
:::

The right side $3y^{2/3}$ is continuous, but near $y = 0$ it grows too fast as a function of $y$: $3y^{2/3}/y = 3y^{-1/3} \to \infty$ as $y \to 0^+$. The following condition excludes this.

::: definition def:lipschitz (Lipschitz condition)
Let $D \subseteq \mathbb{R}^2$. A function $f : D \to \mathbb{R}$ satisfies a **Lipschitz condition** in $y$ on $D$ with the constant $L \ge 0$ if
$$ |f(x, y) - f(x, z)| \le L\, |y - z| \quad\text{for all } (x, y), (x, z) \in D . $$
:::

::: lean def:lipschitz
:::

If for each fixed $x$ the function $y \mapsto f(x, y)$ is differentiable with a derivative of size at most $L$, the condition holds by @prop:mvt-lipschitz. So $f(x, y) = y - x$ satisfies it with $L = 1$ on $\mathbb{R}^2$, and $f(x, y) = y^2$ with $L = 2b$ on the strip $|y| \le b$, since $|y^2 - z^2| = |y + z|\,|y - z|$. The function $3y^{2/3}$ satisfies it on no rectangle that contains a point with $y = 0$.

We call $f : D \to \mathbb{R}$ continuous if $f(x_n, y_n) \to f(x, y)$ whenever $(x, y) \in D$, all $(x_n, y_n) \in D$, $x_n \to x$ and $y_n \to y$. Then for a continuous function $y$ on an interval, with its graph in $D$, the function $t \mapsto f(t, y(t))$ is continuous, by @thm:sequential-criterion.

## The integral equation

The first step of the proof turns the differential equation into an equation with an integral, which is easier to handle with limits.

::: lemma lem:ode-integral-equation (The integral form)
Let $f : D \to \mathbb{R}$ be continuous, let $I$ be an interval with $x_0 \in I$, and let $y : I \to \mathbb{R}$ be continuous with $(x, y(x)) \in D$ for $x \in I$. Then $y$ solves the initial value problem @eq:ode-ivp on $I$ if and only if
$$ y(x) = y_0 + \int_{x_0}^x f(t, y(t))\,dt \quad\text{for all } x \in I . $$ {#eq:ode-integral-equation}
:::

::: proof
The integrand $t \mapsto f(t, y(t))$ is continuous. If $y$ is a solution, then $y'$ is this continuous function, and @thm:ftc-second gives $y(x) - y(x_0) = \int_{x_0}^x y'$, which is @eq:ode-integral-equation. If @eq:ode-integral-equation holds, then $y(x_0) = y_0$, and by @thm:ftc-first $y$ is differentiable with $y'(x) = f(x, y(x))$.
:::

::: lean lem:ode-integral-equation
:::

## Picard iteration

The equation @eq:ode-integral-equation says that $y$ is a fixed point of the map that sends a function $u$ to $y_0 + \int_{x_0}^x f(t, u(t))\,dt$. Chapter 6 found fixed points of a continuous map of an interval into itself (@prop:fixed-point-interval). Here we look for a fixed point among functions, and we try the simplest method: we apply the map again and again. Start with the constant function $y_0$ and let
$$ \varphi_0(x) = y_0, \qquad \varphi_{n+1}(x) = y_0 + \int_{x_0}^x f\big(t, \varphi_n(t)\big)\,dt . $$ {#eq:ode-picard}
This is **Picard iteration**, and the functions $\varphi_n$ are the Picard iterates.

::: example ex:ode-picard-exp (Picard iteration for y' = y)
For $y' = y$, $y(0) = 1$, we get $\varphi_0 = 1$, $\varphi_1(x) = 1 + \int_0^x 1\,dt = 1 + x$, $\varphi_2(x) = 1 + \int_0^x (1 + t)\,dt = 1 + x + x^2/2$, and by induction
$$ \varphi_n(x) = 1 + x + \frac{x^2}{2!} + \cdots + \frac{x^n}{n!} . $$
The iterates are the partial sums of the series of $\exp$, and they converge to $e^x$, uniformly on each bounded interval (@fig:ode-picard-iterates).
:::

::: figure fig:ode-picard-iterates {fig=n1-picard-iterates width=0.8}
The Picard iterates $\varphi_0, \dots, \varphi_4$ for $y' = y$, $y(0) = 1$ on $[-2, 2]$, and the solution $e^x$ (in colour). Each iterate adds one term of the series. On $[-1, 1]$ the error of $\varphi_4$ is at most $e/5! = 0.023$.
:::

::: theorem thm:picard-lindelof (Picard and Lindelöf)
Let $a, b > 0$ and $R = [x_0 - a, x_0 + a] \times [y_0 - b, y_0 + b]$. Let $f : R \to \mathbb{R}$ be continuous, with $|f| \le M$ on $R$ for a number $M > 0$, and let $f$ satisfy a Lipschitz condition in $y$ on $R$ with the constant $L$. Let $h = \min(a, b/M)$ and $J = [x_0 - h, x_0 + h]$. Then the problem $y' = f(x, y)$, $y(x_0) = y_0$ has exactly one solution on $J$, and the Picard iterates converge to it uniformly on $J$.
:::

::: proof
*Step 1: the iterates stay in $R$.* We show by induction that each $\varphi_n$ is continuous on $J$ with $|\varphi_n(x) - y_0| \le b$. For $\varphi_0$ this is clear. If it holds for $\varphi_n$, then $t \mapsto f(t, \varphi_n(t))$ is continuous on $J$ with size at most $M$. So $\varphi_{n+1}$ is defined and continuous by @thm:ftc-first, and $|\varphi_{n+1}(x) - y_0| \le M|x - x_0| \le Mh \le b$.

*Step 2: the differences shrink fast.* We show by induction that for $x \in J$,
$$ |\varphi_{n+1}(x) - \varphi_n(x)| \le \frac{M L^n |x - x_0|^{n+1}}{(n + 1)!} . $$ {#eq:ode-picard-step}
For $n = 0$ this is the bound of Step 1. Assume it for $n$, and let $x \ge x_0$; the case $x < x_0$ is the same. By the Lipschitz condition,
$$ |\varphi_{n+2}(x) - \varphi_{n+1}(x)| \le \int_{x_0}^x \big| f(t, \varphi_{n+1}(t)) - f(t, \varphi_n(t)) \big|\,dt \le L \int_{x_0}^x \frac{M L^n (t - x_0)^{n+1}}{(n + 1)!}\,dt , $$
and the last integral is $M L^{n+1} (x - x_0)^{n+2}/(n + 2)!$.

*Step 3: the iterates converge.* Write $\varphi_n = y_0 + \sum_{k=0}^{n-1} (\varphi_{k+1} - \varphi_k)$. By @eq:ode-picard-step the $k$-th term has size at most $M_k = M L^k h^{k+1}/(k + 1)!$ on $J$, and $\sum M_k$ converges, by comparison with the series of $\exp(Lh)$. By @thm:weierstrass-m-test, $\varphi_n$ converges uniformly on $J$ to a function $y$, which is continuous by @thm:uniform-limit-continuous and satisfies $|y - y_0| \le b$.

*Step 4: the limit solves the equation.* For $t \in J$, $|f(t, \varphi_n(t)) - f(t, y(t))| \le L |\varphi_n(t) - y(t)|$, so $f(t, \varphi_n(t)) \to f(t, y(t))$ uniformly on $J$. By @thm:uniform-limit-integral the integrals in @eq:ode-picard converge, and in the limit $n \to \infty$ we get @eq:ode-integral-equation. By @lem:ode-integral-equation, $y$ is a solution on $J$.

*Step 5: there is no other solution.* Let $z$ be a solution on $J$; by @def:ode-first-order its graph lies in $R$. Let $u = |y - z|$. By @eq:ode-integral-equation for $y$ and $z$ and the Lipschitz condition, $u(x) \le L \int_{x_0}^x u(t)\,dt$ for $x \ge x_0$ in $J$. Grönwall's inequality below, with $C = 0$, gives $u = 0$ there. The case $x < x_0$ follows in the same way after the change of variable $x \mapsto 2x_0 - x$.
:::

::: lean thm:picard-lindelof
:::

::: theorem thm:gronwall (Grönwall's inequality)
Let $u$ be continuous and $u \ge 0$ on $[x_0, x_1]$, and let $C, L \ge 0$ with
$$ u(x) \le C + L \int_{x_0}^x u(t)\,dt \quad\text{for all } x \in [x_0, x_1] . $$
Then $u(x) \le Ce^{L(x - x_0)}$ for all $x \in [x_0, x_1]$.
:::

::: proof
Let $U(x) = C + L \int_{x_0}^x u(t)\,dt$. By @thm:ftc-first, $U' = Lu \le LU$. So
$$ \big( e^{-L(x - x_0)} U(x) \big)' = e^{-L(x - x_0)} \big( U'(x) - L U(x) \big) \le 0 , $$
and the function $e^{-L(x - x_0)} U(x)$ is decreasing by @prop:derivative-sign-monotone. At $x_0$ its value is $C$. So $u(x) \le U(x) \le Ce^{L(x - x_0)}$.
:::

::: lean thm:gronwall
:::

With $C > 0$ the same argument shows that solutions depend continuously on the initial value: two solutions with $y(x_0) = y_0$ and $z(x_0) = z_0$ satisfy $|y(x) - z(x)| \le |y_0 - z_0|\, e^{L|x - x_0|}$ (@exr:ode-continuous-dependence). The factor $e^{L|x - x_0|}$ is the growth that @fig:ode-direction-field showed.

The interval $J$ of the theorem can be much shorter than the interval on which the solution exists. For $y' = y^2$, $y(0) = 1$, the rectangle with $a = b = 1$ gives $M = 4$, $L = 4$ and $h = \tfrac14$, while the solution $1/(1 - x)$ of @ex:ode-separable-blowup exists on $(-\infty, 1)$. The theorem can be applied again at the end points of $J$ to extend the solution step by step; a later volume on differential equations does this. For linear equations @thm:linear-first-order already gives the solution on the whole interval. Without the Lipschitz condition, a continuous right side still gives at least one solution near $x_0$. This is Peano's theorem (@exr:ode-peano), and @ex:ode-non-unique shows that uniqueness can then fail.

::: check chk:ode-picard
1. Compute the Picard iterates $\varphi_1, \varphi_2, \varphi_3$ for $y' = 2xy$, $y(0) = 1$. Which function do they approach?
2. Does $f(x, y) = |y|$ satisfy a Lipschitz condition in $y$ on $\mathbb{R}^2$? Does $\sqrt{|y|}$?
3. For $y' = 1 + y^2$, $y(0) = 0$ and $a = b = 1$, find $M$, $L$ and $h$. Compare $h$ with @ex:ode-tan.
:::
