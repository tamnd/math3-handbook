---
title: Exercises
---

::: exercise exr:lvar-check-fundamental {level=1}
Show that $X(t) = \begin{bmatrix} t & t^2 \\ 1 & 2t \end{bmatrix}$ is a fundamental matrix of $\mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -2/t^2 & 2/t \end{bmatrix} \mathbf{x}$ on $(0, \infty)$. Find $\Phi(t, 1)$, and check Abel's formula for $\det X$.
:::

::: exercise exr:lvar-wronskian-exp {level=1}
Compute the Wronskian $W(e^t, e^{2t})$. Find an equation $y'' + p y' + q y = 0$ with constant coefficients that has these two solutions, and check @eq:lvar-abel-two for it.
:::

::: exercise exr:lvar-euler-cauchy-solve {level=1}
Find a fundamental system of $t^2 y'' - 3t y' + 13 y = 0$ on $(0, \infty)$, and the solution with $y(1) = 0$ and $y'(1) = 3$. How many zeros does this solution have in $(0, 1]$?
:::

::: exercise exr:lvar-intervals {level=1}
On which intervals does @thm:lvar-global give solutions on the whole interval?

1. $(1 - t^2) y'' - 2t y' + 6 y = 0$. Show that $y = 3t^2 - 1$ is a solution on all of $\mathbb{R}$.
2. $x' = (\tan t) \, x$. Find all solutions, and show that no solution except $0$ extends past $t = \pi/2$.
:::

::: exercise exr:lvar-reduction {level=2}
The function $y_1 = t^2$ solves $t^2 y'' - 2y = 0$ on $(0, \infty)$. Find a second solution by @prop:lvar-reduction, and compare with @prop:lvar-euler-cauchy. Then solve $t^2 y'' - 2y = t^3$ with $y(1) = y'(1) = 0$ by @eq:lvar-green.
:::

::: exercise exr:lvar-sec {level=2}
Solve $y'' + y = \sec t$ on $(-\pi/2, \pi/2)$ with $y(0) = y'(0) = 0$ by variation of constants. What happens to $y$ and $y'$ as $t \to \pi/2$?
:::

::: exercise exr:lvar-constant-multipliers {level=2}
1. A constant matrix $A$ has every period $T > 0$. Find its monodromy matrix and its multipliers for the period $T$.
2. Let $a \colon \mathbb{R} \to \mathbb{R}$ be continuous with the period $T$, and let $\bar a = \frac1T \int_0^T a$. Find the multiplier of $x' = a(t) x$, and the factors $P(t)$ and $B$ of @thm:lvar-floquet.
:::

::: exercise exr:lvar-step-hill {level=2}
Let $Q(t) = \omega_1^2$ for $0 \le t < T/2$ and $Q(t) = \omega_2^2$ for $T/2 \le t < T$, extended with the period $T$, where $\omega_1, \omega_2 > 0$. This $Q$ is not continuous, but the function $y$ of class $C^1$ that solves $y'' + Q y = 0$ on each piece behaves as in @sec:lvar-hill. Show that
$$ \Delta = 2 \cos\theta_1 \cos\theta_2 - \Big( \frac{\omega_1}{\omega_2} + \frac{\omega_2}{\omega_1} \Big) \sin\theta_1 \sin\theta_2 , \qquad \theta_j = \frac{\omega_j T}{2} . $$
Take $\omega_1 = 1$, $\omega_2 = 3$ and $T = \pi$. Show that there are unbounded solutions, although $Q \ge 1$ everywhere.
:::

::: exercise exr:lvar-scalar-multiple {level=2}
Let $A(t) A(s) = A(s) A(t)$ for all $s, t \in J$, and let $B(t) = \int_s^t A(r) \, dr$ for a fixed $s$.

1. Show that $B(t)$ commutes with $A(t)$, and that $\frac{d}{dt} e^{B(t)} = A(t) e^{B(t)}$. Conclude that $\Phi(t, s) = e^{B(t)}$.
2. Apply this to $A(t) = a(t) C$ with a continuous function $a$ and a constant matrix $C$.
:::

::: exercise exr:lvar-adjoint {level=2}
Show that $\partial_s \Phi(t, s) = -\Phi(t, s) A(s)$. Show that if $X$ is a fundamental matrix of @eq:lvar-homogeneous, then $(X^{-1})^{\mathsf T}$ is a fundamental matrix of the adjoint system $\mathbf{y}' = -A(t)^{\mathsf T} \mathbf{y}$, and that $\mathbf{y}(t) \cdot \mathbf{x}(t)$ is constant for solutions $\mathbf{x}$ and $\mathbf{y}$ of the two systems.
:::

::: exercise exr:lvar-mathieu-compute {level=2 compute=true}
Compute $\Delta$ for the Mathieu equation with $a = 1$ and $q = 0.05, 0.1, 0.2, 0.3, 0.5$, with `HillTrace` or any Runge-Kutta solver. Find the larger multiplier $\rho$ and the real part $\frac1\pi \ln |\rho|$ of its exponent, and compare it with $q/2$. Then find the two values of $a$ near $1$ with $\Delta = -2$ for $q = 0.1$ by bisection.
:::

::: exercise exr:lvar-lean {level=2 lean=true}
Prove in Lean that $\det \begin{bmatrix} e^t & e^{2t} \\ e^t & 2e^{2t} \end{bmatrix} = e^{3t}$ for all real $t$, the Wronskian of @exr:lvar-wronskian-exp.
:::

::: lean exr:lvar-lean
:::

::: exercise exr:lvar-normal-form {level=3}
Let $p$ be of class $C^1$. Show that the substitution $y = u \exp\big(-\frac12 \int p\big)$ turns $y'' + p y' + q y = 0$ into
$$ u'' + \Big( q - \frac{p'}{2} - \frac{p^2}{4} \Big) u = 0 . $$
Apply it to Bessel's equation $t^2 y'' + t y' + (t^2 - \nu^2) y = 0$ on $(0, \infty)$, and find all solutions for $\nu = \frac12$.
:::

::: exercise exr:lvar-abel-direct {level=3}
1. Let $y_1$, $y_2$ solve $y'' + p y' + q y = 0$. Show by differentiation that $W = y_1 y_2' - y_1' y_2$ satisfies $W' = -pW$, and derive @eq:lvar-abel-two without matrices.
2. Let $y_1, \dots, y_n$ solve @eq:lvar-order-n with $g = 0$. Differentiate the Wronskian row by row, and show that $W' = -p_{n-1} W$.
:::

::: exercise exr:lvar-lyapunov-change {level=3}
Let $\Phi(t) = P(t) e^{tB}$ as in @thm:lvar-floquet.

1. Show that $\mathbf{y} = P(t)^{-1}\mathbf{x}$ turns @eq:lvar-homogeneous into $\mathbf{y}' = B\mathbf{y}$, and that $P' = AP - PB$.
2. Conversely, let $Q$ be of class $C^1$ with the period $T$ and invertible at each $t$, and let $\mathbf{x} = Q(t)\mathbf{y}$ turn @eq:lvar-homogeneous into $\mathbf{y}' = C\mathbf{y}$ with a constant matrix $C$. Show that $e^{TC}$ is similar to $M$.
:::

::: exercise exr:lvar-multiplier-product {level=3}
Let $p$ and $q$ be continuous with the period $T$.

1. Show that the multipliers of $y'' + p y' + q y = 0$ have the product $\exp\big(-\int_0^T p\big)$. Conclude that if $\int_0^T p < 0$, then the equation has an unbounded solution.
2. Show that $y = e^{-\gamma t} u$ turns the damped Mathieu equation $y'' + 2\gamma y' + (a - 2q \cos 2t) y = 0$ into the Mathieu equation for $u$ with $a - \gamma^2$ in place of $a$. Express the multipliers of the damped equation through those of the Mathieu equation, and find the condition for all solutions to tend to $0$.
:::

::: exercise exr:lvar-floquet-paper {level=4 source=floquet1883}
Floquet treated a single equation of order $n$ whose coefficients have the period $T$, and the linear substitution that one period applies to a fundamental system of solutions.

1. Show that for each root $\rho$ of $\det(M - \rho I) = 0$ there is a solution with $y(t + T) = \rho \, y(t)$, and that if the $n$ roots are distinct, every solution is a sum of $n$ such solutions.
2. Let $\rho = e^{\mu T}$ be a double root with only one eigenvector. Show that there are solutions $y_1$, $y_2$ with $y_1(t + T) = \rho y_1(t)$ and $y_2(t + T) = \rho y_2(t) + y_1(t)$, and that $y_1 = e^{\mu t} p_1(t)$ and $y_2 = e^{\mu t} \big( p_2(t) + \frac{t}{\rho T} p_1(t) \big)$ with functions $p_1$, $p_2$ of period $T$.
:::

::: exercise exr:lvar-hill-paper {level=4 source=hill1886}
Hill wrote the coefficient of $y'' + Q y = 0$ as a Fourier series $Q(t) = \sum_k \theta_k e^{2kit}$ with $\theta_{-k} = \theta_k$, and he looked for a solution $y = \sum_j b_j e^{i(c + 2j)t}$.

1. Show that a formal solution must satisfy $(c + 2j)^2 b_j = \sum_k \theta_{j-k} b_k$ for all integers $j$. This infinite system of linear equations has a nonzero solution only when an infinite determinant vanishes.
2. For the Mathieu equation, $\theta_0 = a$, $\theta_{\pm 1} = -q$ and all other $\theta_k = 0$. Take $c = 1$, keep only the unknowns $b_{-1}$ and $b_0$, and show that the truncated system has a nonzero solution exactly when $a = 1 \pm q$. Compare with the values of @exr:lvar-mathieu-compute, and explain why $c = 1$ belongs to the boundary of the unstable tongue.
:::
