---
title: Exercises
---

::: exercise exr:ode-verify {level=1}
Check that each function solves the equation, on the given interval.

1. $y = x e^x$ solves $y' = y + e^x$ on $\mathbb{R}$.
2. $y = 1/(1 + x^2)$ solves $y' = -2x y^2$ on $\mathbb{R}$.
3. $y = \sqrt{x}$ solves $2 x y' = y$ on $(0, \infty)$.
4. $y = 3 \cos x - \sin x$ solves $y'' + y = 0$ with $y(0) = 3$, $y'(0) = -1$.
:::

::: exercise exr:ode-separable-practice {level=1}
Solve, and give the largest interval around 0 on which the solution exists.

1. $y' = x^2/y$, $y(0) = 1$.
2. $y' = 1 + y^2$, $y(0) = 1$.
3. $y' = y \cos x$, $y(0) = 2$.
:::

::: exercise exr:ode-linear-practice {level=1}
Solve with an integrating factor.

1. $y' + 3y = 6$, $y(0) = 0$.
2. $y' - 2xy = x$, $y(0) = 0$.
3. $x y' + y = x^2$ on $(0, \infty)$, $y(1) = 1$.
:::

::: exercise exr:ode-euler-hand {level=1}
Make four steps of Euler's method with $h = 0.25$ for $y' = -2xy$, $y(0) = 1$. Compare $y_4$ with the solution $e^{-x^2}$ at $x = 1$.
:::

::: exercise exr:ode-cooling {level=2}
By Newton's law of cooling, the temperature $T$ of a body in a room at the constant temperature $A$ satisfies $T' = -k(T - A)$ with a constant $k > 0$.

1. Solve the equation with $T(0) = T_0$.
2. A cup of tea has $90\,^\circ\mathrm{C}$ in a room at $20\,^\circ\mathrm{C}$, and $80\,^\circ\mathrm{C}$ five minutes later. Find $k$.
3. When does the tea reach $50\,^\circ\mathrm{C}$?
:::

::: exercise exr:ode-logistic-solve {level=2}
1. Check by differentiation that @eq:ode-logistic-solution solves the logistic equation for each $y_0 > 0$.
2. Prove that for $0 < y_0 < K/2$ the solution crosses $K/2$ at $t^* = \ln(K/y_0 - 1)/r$, and that its graph is symmetric about the point $(t^*, K/2)$: $y(t^* + s) + y(t^* - s) = K$.
3. What happens for $y_0 < 0$? Is this of interest for a population?
:::

::: exercise exr:ode-oscillator {level=2}
Let $\omega > 0$.

1. Let $y'' + \omega^2 y = 0$ on $\mathbb{R}$, and let $z(x) = y(x/\omega)$. Show that $z'' + z = 0$, and conclude with @thm:sin-cos-ode that $y = a \cos \omega x + b \sin \omega x$.
2. A mass of 0.5 kg hangs on a spring with $\kappa = 50$ newtons per metre. Find its period.
:::

::: exercise exr:ode-blow-up {level=2}
1. Solve $y' = y^3$, $y(0) = 1$. Where does the solution tend to infinity?
2. Solve $y' = y^3$, $y(0) = c$ for $c > 0$, and show that the solution exists on $(-\infty, 1/(2c^2))$.
3. Explain with @thm:linear-first-order why no linear equation with continuous $p$ and $q$ on $\mathbb{R}$ has a solution of this kind.
:::

::: exercise exr:ode-picard-practice {level=2}
1. Compute the Picard iterates $\varphi_1, \varphi_2, \varphi_3$ for $y' = x + y$, $y(0) = 0$.
2. Guess $\varphi_n$, and find the limit.
3. Solve the equation as a linear equation, and compare.
:::

::: exercise exr:ode-bernoulli {level=2}
An equation $y' + p(x) y = q(x) y^m$ with a real $m \ne 0, 1$ is a Bernoulli equation.

1. Show that for a positive solution $y$ the function $v = y^{1 - m}$ satisfies the linear equation $v' + (1 - m) p\, v = (1 - m) q$.
2. Write the logistic equation in this form, solve it for $v = 1/y$, and obtain @eq:ode-logistic-solution again.
:::

::: exercise exr:ode-continuous-dependence {level=3}
Let $f$ satisfy the conditions of @thm:picard-lindelof, and let $y$ and $z$ be solutions on $[x_0, x_0 + h]$ with $y(x_0) = y_0$ and $z(x_0) = z_0$.

1. Prove that $|y(x) - z(x)| \le |y_0 - z_0|\, e^{L(x - x_0)}$.
2. Show for $y' = y$ that the bound cannot be improved.
3. For $y' = y - x$ the solutions through $(0, 1)$ and $(0, 1.001)$ are known from @ex:ode-linear-direction. How far apart are they at $x = 10$?
:::

::: exercise exr:ode-lipschitz {level=3}
Let $R = [-1, 1] \times [-1, 1]$.

1. Which of the functions $\sin(xy)$, $xy^2$, $\sqrt{|y|}$ and $x|y|$ satisfy a Lipschitz condition in $y$ on $R$? Give a constant, or prove that none exists.
2. Find two solutions of $y' = \sqrt{|y|}$, $y(0) = 0$.
:::

::: exercise exr:ode-euler-stability {level=3}
Let $\lambda > 0$ and consider $y' = -\lambda y$, $y(0) = 1$.

1. Show that Euler's method gives $y_k = (1 - \lambda h)^k$, and that $y_k \to 0$ as $k \to \infty$ if and only if $h < 2/\lambda$.
2. Show that Heun's method gives $y_k = (1 - \lambda h + \tfrac12 \lambda^2 h^2)^k$. For which $h$ does it tend to 0?
3. The backward Euler method uses $y_{k+1} = y_k + h f(x_{k+1}, y_{k+1})$. Show that for this equation it gives $y_k = (1 + \lambda h)^{-k}$, which tends to 0 for all $h > 0$.
:::

::: exercise exr:ode-heun-order {level=3 compute=true}
1. Use the Go code of `examples/N1/euler` or your own program to compute the errors of Euler's and Heun's methods at $x = 2$ for $y' = -2xy$, $y(0) = 1$, with $h = 0.1 \cdot 2^{-j}$ for $j = 0, \dots, 6$. Check that the ratios tend to 2 and 4.
2. Show that one step of Heun's method for $y' = y$ has the local error $e^h - (1 + h + h^2/2)$, and that this is between $h^3/6$ and $h^3 e^h/6$.
3. Write a program for the classical Runge-Kutta method, with the four slopes $s_1 = f(x_k, y_k)$, $s_2 = f(x_k + h/2, y_k + h s_1/2)$, $s_3 = f(x_k + h/2, y_k + h s_2/2)$, $s_4 = f(x_k + h, y_k + h s_3)$ and $y_{k+1} = y_k + h(s_1 + 2s_2 + 2s_3 + s_4)/6$. Which ratio do you find?
:::

::: exercise exr:ode-peano {level=4 source=peano1890}
Prove Peano's theorem: if $f$ is continuous on the rectangle $R$ of @thm:picard-lindelof with $|f| \le M$, then the initial value problem has at least one solution on $J = [x_0, x_0 + h]$. Use the Euler polygons $\psi_n$ with the step $h/n$.

1. Show that each $\psi_n$ stays in $R$ and that $|\psi_n(s) - \psi_n(t)| \le M|s - t|$.
2. With @thm:bolzano-weierstrass and a diagonal argument, find a subsequence that converges at each rational point of $J$, and then uniformly on $J$.
3. Use the uniform continuity of $f$ on $R$ to show that the limit satisfies @eq:ode-integral-equation.
:::

## Talk about it

- The equation $y' = 3y^{2/3}$ has many solutions from $y(0) = 0$. Discuss with a partner whether this is a fault of the model or a fact about nature. What would a ball on the curve $y = x^3$ do?
- Explain to a friend, with @fig:ode-direction-field, why a small error in the initial value of $y' = y - x$ becomes a large error at $x = 10$, and why no numerical method can avoid this.
- A small project: solve $y' = x^2 + y^2$, $y(0) = 0$ with Euler's and Heun's methods for smaller and smaller steps. The solution tends to infinity near $x = 2.0$. Find this point to three digits, and discuss how you know that your digits are right.
