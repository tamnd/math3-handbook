---
title: Exercises
---

::: exercise exr:foe-classify {level=1}
Say which of the classes separable, linear, exact, homogeneous, Bernoulli and Riccati each equation belongs to. Some belong to more than one class.

1. $y' = t^2 + y^2$.
2. $x' = 1 - \dfrac{4x}{100 + t}$, the tank of @sec:foe-models with the outflow $4$ litres a minute.
3. $y' = t y + t y^3$.
4. $(y + 2t) + (t + 1) y' = 0$.
5. $y' = \dfrac{t + y}{t - y}$.

Then solve equation 2 with $x(0) = 0$, and find the limit of the concentration $x/(100 + t)$.
:::

::: exercise exr:foe-isoclines-linear {level=1}
Draw the isoclines of slope $-1$, $0$, $1$ and $2$ of $y' = t - y$, with short segments on them. One isocline is a solution. Which one, and why do all other solutions approach it? Check the answer with the formula @eq:foe-linear-solution.
:::

::: exercise exr:foe-sine {level=1}
Draw the phase line of $y' = \sin y$ on $[-2\pi, 2\pi]$. Classify each equilibrium with @prop:foe-sign-test, and sketch the solutions with $y(0) = 1$, $3$ and $-4$. What is the limit of each as $t \to \infty$?
:::

::: exercise exr:foe-cooling {level=1}
A body is found at midnight with the temperature $30^\circ$ in a room at $20^\circ$. One hour later its temperature is $28^\circ$. Taking $37^\circ$ for the temperature at death and Newton's law of cooling @eq:foe-cooling, estimate the time of death.
:::

::: exercise exr:foe-solve-exact {level=2}
Show that the equation
$$ \big( y e^{ty} + 2t \big) + \big( t e^{ty} + 2y \big) y' = 0 $$
is exact on the plane, find a potential with @eq:foe-rectangle-potential, and find the solution with $y(0) = 1$ in implicit form. On which interval of $t$ is it a function?
:::

::: exercise exr:foe-mu-t {level=2}
Find an integrating factor $\mu(t)$ for $(t^2 + y^2 + t) + t y \, y' = 0$ with @prop:foe-integrating-factor, find a potential, and solve the equation with $y(1) = 1$.
:::

::: exercise exr:foe-bernoulli-solve {level=2}
Solve the Bernoulli equation $y' + y/t = t y^2$ for $t > 0$. For which initial values $y(1) = y_0 > 0$ does the solution exist on all of $[1, \infty)$?
:::

::: exercise exr:foe-homogeneous {level=2}
Solve the homogeneous equation $y' = (y^2 + 2ty)/t^2$ for $t > 0$ with @prop:foe-homogeneous. Which solutions are rays $y = ct$? Show that the solution with $y(1) = 1$ goes to infinity at a finite $t$, and find it.
:::

::: exercise exr:foe-riccati-t {level=2}
Show that $y = t$ solves the Riccati equation $y' = y^2 - t^2 + 1$. Use @thm:foe-riccati-linear to find the linear equation for $v$, and write its solutions with an integral. Which solution has $y(0) = 0$, and which has $y(0) = 1$? For the second, show that $y$ goes to infinity at a point $t^* \in (0, \infty)$, and bound $t^*$ from below and from above.
:::

::: exercise exr:foe-transcritical {level=2}
For $y' = ry - y^2$, find the equilibria and their types for each $r$, and draw the bifurcation diagram. Show that $r = 0$ is a bifurcation value, and explain why @prop:foe-saddle-node does not apply. Then add a constant: show that $y' = ry - y^2 + \varepsilon$ with $\varepsilon > 0$ has no bifurcation, and that with $\varepsilon < 0$ it has two saddle-node bifurcations.
:::

::: exercise exr:foe-exact-test-proof {level=3}
Let $M$ and $N$ be of class $C^1$ on an open rectangle $R$ that contains $(t_0, y_0)$, with $M_y = N_t$ on $R$. Show that the function $F$ of @eq:foe-rectangle-potential satisfies $F_t = M$ and $F_y = N$ on $R$. You may differentiate under the integral sign. This proves @thm:foe-exact-test on a rectangle without the Poincaré lemma.
:::

::: exercise exr:foe-continuous-f {level=3}
Consider $y' = -2\sqrt{|y|}$ with $y(0) = 1$.

1. Show that $y(t) = (1 - t)^2$ for $0 \le t \le 1$ and $y(t) = 0$ for $t \ge 1$ is a solution on $[0, \infty)$.
2. The solution reaches the equilibrium $0$ at $t = 1$. Which hypothesis of @thm:foe-phase-line fails, and where in its proof is that hypothesis used?
3. Show that the problem $y' = -2\sqrt{|y|}$, $y(1) = 0$ has more than one solution on $[0, 2]$.
:::

::: exercise exr:foe-monotone {level=3}
Let $f$ be continuous on an open interval, and let $y$ be a solution of $y' = f(y)$ on an interval $J$. No Lipschitz condition is assumed, so solutions need not be unique. Show that $y$ is monotone on $J$. Hint: if $y(t_1) = y(t_2)$ with $t_1 < t_2$ and $y$ is not constant on $[t_1, t_2]$, look at the largest and the smallest value of $y$ there, and at the sign of $f$ at a value between them.
:::

::: exercise exr:foe-normal-form {level=3}
Consider $y' = r - y - e^{-y}$.

1. Show with @prop:foe-saddle-node that it has a saddle-node bifurcation at $(r, y) = (1, 0)$, and say on which side of $r = 1$ there are two equilibria.
2. Expand $f$ to second order at $(1, 0)$, and show that the equilibria for $r$ a little above $1$ are $y \approx \pm\sqrt{2(r - 1)}$.
3. Find the equilibria for $r = 1.02$ by a few steps of Newton's method, and compare them with part 2.
:::

::: exercise exr:foe-bernoulli-history {level=4 source=bernoulli1695}
In December 1695 Jacob Bernoulli asked in the Acta Eruditorum for the solution of $a \, dy = y p \, dx + b y^n q \, dx$, with $p$ and $q$ functions of $x$. Leibniz answered that he could reduce it to a linear equation. Show how: find the power of $y$ that satisfies a linear equation, write that equation, and solve it with an integrating factor. Then compare with the substitution $y = uv$ of Johann Bernoulli, in which $v$ solves the equation without the term $y^n$, and show that $u$ is found from a separable equation.
:::

::: exercise exr:foe-riccati-history {level=4 source=riccati1724}
Riccati studied equations of the form $y' = a y^2 + b t^m$ with constants $a$, $b$ and $m$.

1. For $m = -2$, show that $y = v/t$ gives a separable equation for $v$ in the variable $\ln t$, and solve $y' = y^2 - 2/t^2$.
2. For $m = 0$, solve the equation.
3. With @thm:foe-riccati-linear, write the linear equation of second order for $y' = a y^2 + b t^m$. For $m = 1$ and $a = 1$, $b = -1$, which equation of this chapter is it?
:::

::: exercise exr:foe-pitchfork-compute {level=2 compute=true}
Write a program that draws the bifurcation diagram of $y' = ry - y^3$ for $-1 \le r \le 1$ in two ways.

1. For each $r$ on a grid, find the zeros of $f(r, \cdot)$ on $[-2, 2]$ by bisection on a grid of $y$, mark each zero, and draw it full or dashed by the sign of $f_y$.
2. For each $r$, solve the equation with the Runge-Kutta method from $40$ initial values in $[-2, 2]$ up to $t = 50$, and plot the end values against $r$.

Explain why the second method finds only the sinks, and why it is slow near $r = 0$. Then repeat both for the subcritical form $y' = ry + y^3 - y^5$, and find the interval of $r$ in which two sinks and the sink $0$ coexist.
:::

::: exercise exr:foe-lean {level=2 lean=true}
State these facts in Lean 4 with Mathlib, where `HasDerivAt g a t` says that $g$ has the derivative $a$ at $t$, and prove them.

1. The function $t \mapsto e^{2t}$ solves $y' = 2y$: its derivative at each $t$ is $2 e^{2t}$.
2. It has the value $1$ at $t = 0$.
3. For each constant $c$, the function $t \mapsto c \, e^{2t}$ solves $y' = 2y$.
4. The product $e^{-t} \cdot e^{t}$ has the derivative $0$ at each $t$, the computation behind the integrating factor $e^{-t}$ in @prop:foe-integrating-factor.
:::

::: lean exr:foe-lean
:::
