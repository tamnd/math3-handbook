---
title: Exercises
---

::: exercise exr:pcl-six-equations {level=1}
Find the order of each equation, and say if it is linear, semilinear, quasilinear or fully nonlinear. Take the smallest class.

1. $u_t + x u_x = u$
2. $u_{xx} + u_{yy} = \sin u$
3. $u_t + u_{xxx} = 0$
4. $(1 + u_y^2) u_{xx} - 2 u_x u_y u_{xy} + (1 + u_x^2) u_{yy} = 0$
5. $u_{xx} u_{yy} - u_{xy}^2 = 1$
6. $u_x^2 + u_y^2 = u$
:::

::: exercise exr:pcl-type-constant {level=1}
Find the type and the characteristics of $u_{xx} + 4u_{xy} + u_{yy} = 0$. Then write all its solutions of class $C^2$ on the plane with two free functions.
:::

::: exercise exr:pcl-mixed-derivative {level=1}
Find all functions $u \in C^2(\mathbb{R}^2)$ with $u_{xy} = 0$. Then find the solution with $u(x, 0) = f(x)$ and $u(0, y) = g(y)$, for $f$ and $g$ of class $C^2$ with $f(0) = g(0)$.
:::

::: exercise exr:pcl-heat-solution {level=1}
Show that $u(x, t) = e^{-t} \sin x$ solves the heat equation $u_t = u_{xx}$. For which real $a$ and $b$ does $e^{at} \cos bx$ solve it?
:::

::: exercise exr:pcl-parabolic-form {level=2}
1. Find the canonical form of $u_{xx} - 2u_{xy} + u_{yy} = u_x$, with $\eta = x$.
2. Put $v = e^{\eta/2 - \xi/4} w$ in the result, and show that $w$ solves the heat equation $w_\xi = w_{\eta\eta}$.
:::

::: exercise exr:pcl-hyperbolic-form {level=2}
Find the characteristics and the canonical form of $u_{xx} - x^2 u_{yy} = 0$ for $x > 0$. Write the coefficients of the lower terms as functions of $\xi$ and $\eta$.
:::

::: exercise exr:pcl-invariant {level=2}
1. Prove the formula $B^2 - AC = (\xi_x \eta_y - \xi_y \eta_x)^2 (b^2 - ac)$ of @prop:pcl-invariant without matrices: expand the left side with @eq:pcl-new-coefficients and collect the terms with $a^2$, $ab$, $ac$, $b^2$, $bc$ and $c^2$.
2. Show that @eq:pcl-second-order is elliptic at a point if and only if the only real solution of $Q(p, q) = 0$ is $(0, 0)$. Deduce again that a change of variables keeps an elliptic equation elliptic.
:::

::: exercise exr:pcl-variable-conduction {level=2}
In a rod the coefficient $\lambda$ of Fourier's law depends on the place: $\lambda = \lambda(x) > 0$ is of class $C^1$.

1. Derive the equation $\kappa u_t = (\lambda u_x)_x$ from the balance law. What is its type?
2. Find the solution on $[0, 1]$ that does not depend on $t$ and has $u(0) = 0$, $u(1) = 1$. Compute it for $\lambda(x) = 1 + x$.
:::

::: exercise exr:pcl-backward-heat {level=2}
Let $T > 0$. Consider $u_t = u_{xx}$ for $x \in \mathbb{R}$ and $0 < t < T$, with the temperature $u(x, T) = g(x)$ given at the end.

1. Find a solution $u_n$ for $g_n(x) = \frac1n \sin nx$, and the size of $u_n(\cdot, 0)$ for $T = 1$ and $n = 10$.
2. Prove that the problem is not well posed for the sup norms of the data and of the solution.
3. Find data $g_n$ for which all derivatives tend to $0$ uniformly, with the same conclusion.
:::

::: exercise exr:pcl-cauchy-data {level=3}
Prove @prop:pcl-cauchy-data for a curved surface $S = \{ \varphi = 0 \}$ with $\varphi \in C^2$ and $\nabla \varphi \ne 0$.

1. For part 1 let $z = u - w$ and let $H$ be the matrix of second derivatives of $z$ at $P$. Show that $H\tau = 0$ for each vector $\tau$ tangent to $S$ at $P$, and that $H = \mu \nu \nu^{\mathsf T}$ for a number $\mu$.
2. For part 2 use $z = \varphi^2$.
:::

::: exercise exr:pcl-light-cone {level=3}
Consider the wave equation $u_{tt} = c^2 \Delta u$ in $\mathbb{R}^n \times \mathbb{R}$.

1. Let $c = 1$. Show that a surface is characteristic if and only if at each of its points the tangent plane makes an angle of $45$ degrees with the $t$-axis. What is the angle for general $c$?
2. Show that a surface $t = \psi(x)$ is characteristic if and only if $|\nabla \psi| = \frac1c$. Find the solutions $\psi$ that depend only on $|x|$, for $x \ne 0$.
:::

::: exercise exr:pcl-shift-series {level=3}
Let $u_0$ be holomorphic and bounded for $|x| < R$ in $\mathbb{C}$, and consider $u_t = u_x$, $u(0, x) = u_0(x)$.

1. Write the series @eq:pcl-exponential-series, and find its sum and the values of $t$ for which it must converge.
2. For $u_0(x) = \frac{1}{1 - x}$ find all $t \in \mathbb{C}$ for which the series converges at $x$.
3. Compare with the number $T$ of @thm:pcl-kovalevskaya. Which step of the proof loses the factor $e$, and how can one avoid the loss for this equation?
:::

::: exercise exr:pcl-heat-diverges {level=3}
Prove @prop:pcl-heat-diverges at every real $x$.

1. Show that $\frac{1}{1 + x^2} = \operatorname{Im} \frac{1}{x - i}$, and deduce with $x + i = \rho e^{i\theta}$, $0 < \theta < \pi$, that
$$ u_0^{(2k)}(x) = (2k)! \, \rho^{-2k - 1} \sin \big( (2k + 1) \theta \big) . $$
2. Show that $\sin((2k + 1)\theta)$ does not tend to $0$ as $k \to \infty$.
3. Conclude that the terms of @eq:pcl-heat-series are unbounded for each $t \ne 0$.
:::

::: exercise exr:pcl-ultrahyperbolic {level=3}
Consider $u_{x_1 x_1} + u_{x_2 x_2} - u_{y_1 y_1} - u_{y_2 y_2} = 0$ in $\mathbb{R}^4$.

1. Which case of @def:pcl-types-n applies? Find a characteristic plane and a plane that is not characteristic.
2. Show that the Cauchy problem with data $u$ and $u_{y_2}$ on the plane $y_2 = 0$ is not well posed in the sense of @prop:pcl-hadamard.
3. Which results of this chapter apply to the equation, and which question about it does the chapter leave open?
:::

::: exercise exr:pcl-majorants {level=4 source=kovalevskaya1875}
Kovalevskaya proved her theorem with majorant series. For power series write $\sum c_{jk} t^j x^k \ll \sum C_{jk} t^j x^k$ if $|c_{jk}| \le C_{jk}$ for all $j$ and $k$. Consider $u_t = a(x) u_x + b(x) u$, $u(0, x) = u_0(x)$ with $a$, $b$, $u_0$ holomorphic for $|x| < \rho_0$, and let $0 < \rho < \rho_0$.

1. Show that there is an $M$ with $a, b, u_0 \ll \frac{M}{1 - x/\rho}$.
2. Show that there is exactly one formal power series $u = \sum c_{jk} t^j x^k$ that solves the problem, and that each $c_{jk}$ is a polynomial with nonnegative coefficients in the coefficients of $a$, $b$ and $u_0$. Deduce that $u \ll V$, if $V$ solves $V_t = \frac{M}{1 - x/\rho} (V_x + V)$, $V(0, x) = \frac{M}{1 - x/\rho}$.
3. Put $V = e^{-x} W$ and $s = x - \frac{x^2}{2\rho} + Mt$. Find $V$ as an explicit function of $x$ and $s$, and show that it is holomorphic near $(0, 0)$. Conclude that the series of $u$ converges near $(0, 0)$.
:::

::: exercise exr:pcl-hadamard-lectures {level=4 source=hadamard1923}
Hadamard explains in his lectures that the problem @eq:pcl-hadamard-problem has no solution for most data. Let $D^+ = \{ (x, y) : x^2 + y^2 < r^2, \ y > 0 \}$ and $I = (-r, r)$. Let $u$ be harmonic in $D^+$. Suppose that its derivatives of order at most $2$ extend continuously to $D^+ \cup I$, and that $u(x, 0) = 0$ and $u_y(x, 0) = g(x)$ on $I$.

1. Show that $h = u_y + i u_x$ is a holomorphic function of $z = x + iy$ in $D^+$.
2. Use the reflection principle (@thm:harm-schwarz-reflection) to show that $g$ is real analytic on $I$.
3. Conclude that there is no solution for $g(x) = |x|^3$, on either side of the line. Why does this not contradict the existence of solutions for polynomials close to $g$?
:::

::: exercise exr:pcl-mach {level=2 compute=true}
A steady flow of a gas with the Mach number $M \ge 0$, disturbed a little, has a potential with $(1 - M^2) u_{xx} + u_{yy} = 0$. Use @alg:pcl-type on the grid $M = 0, 0.2, \dots, 2$ to find the type. Where the equation is hyperbolic, find the slopes $\pm m$ of the characteristics and their angle with the $x$-axis. What happens to the angle as $M \to 1$ from above and as $M \to \infty$?
:::

::: exercise exr:pcl-lean-heat {level=2 lean=true}
In Lean with Mathlib, prove that $u(x, t) = e^{-t} \sin x$ satisfies $u_t = u_{xx}$. State it with `HasDerivAt`: at each point, one number is the derivative of $u$ in $t$ and also the derivative in $x$ of $e^{-t} \cos x$, and $e^{-t} \cos x$ is the derivative of $u$ in $x$.
:::

## Talk about it

- The heat equation needs one function at $t = 0$, and the wave equation needs two. Discuss how the characteristic surfaces explain this. Which data would you ask for the equation $u_{ttt} = \Delta u$?
- Hadamard thought that problems that are not well posed have no physical meaning. Find a problem from medicine, geology or the police that is not well posed and still must be solved. What extra information do people use?
- Teach the three types to someone who knows only conic sections and the second derivative. Use @fig:pcl-conics and one example of each type.
- Project: write a program that solves @eq:pcl-hadamard-problem by steps in $y$ on a grid, with the data $g = 0$ and a rounding error of $10^{-16}$ at one point. Plot the largest value of the solution at $y = 1$ against the step $h$, and compare with Section 1.8.
