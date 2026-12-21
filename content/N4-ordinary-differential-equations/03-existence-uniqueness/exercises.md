---
title: Exercises
---

::: exercise exr:exu-quadratic-t {level=1}
Solve $y' = 2ty^2$ with $y(0) = c$, and find the maximal interval for each $c \in \mathbb{R}$. For which $c$ does the solution exist on all of $\mathbb{R}$?
:::

::: exercise exr:exu-abs-lipschitz {level=1}
Show that $f(t, y) = |y|$ satisfies a Lipschitz condition in $y$ on $\mathbb{R}^2$, although it is not differentiable on the line $y = 0$. Find all solutions of $y' = |y|$ with $y(0) = c$.
:::

::: exercise exr:exu-flow-scalar {level=1}
Find the flow $\varphi_t$ of $x' = x$ on $\mathbb{R}$ and of $x' = -x + 1$ on $\mathbb{R}$. Check @eq:exu-group, and find the orbits and the equilibria of both.
:::

::: exercise exr:exu-tan-interval {level=2}
Find the maximal solution of $y' = 1 + y^2$ with $y(t_0) = y_0$ and its maximal interval. Show that its length is $\pi$ for every initial point, and compare it with the interval of @thm:exu-picard-lindelof for the best box about $(t_0, 0)$.
:::

::: exercise exr:exu-t2-y2 {level=2}
Prove that no solution of $y' = t^2 + y^2$ exists on all of $\mathbb{R}$. Show that the maximal interval of each solution lies in $(-1 - \pi, 1 + \pi)$. Hint: for $|t| \ge 1$ compare with $y' = 1 + y^2$, and consider $\arctan y$.
:::

::: exercise exr:exu-sin-global {level=2}
Show that each solution of $x' = \sin x + t$ exists on all of $\mathbb{R}$, and that two solutions with different values at $t = 0$ never meet. Is the same true for $x' = \sin(x^2) + t^3$?
:::

::: exercise exr:exu-flow-matrix {level=2}
Let $A$ be an $n \times n$ matrix. Show that the flow of $\mathbf{x}' = A\mathbf{x}$ is $\varphi_t(\boldsymbol{\xi}) = e^{tA}\boldsymbol{\xi}$, using @thm:lsys-exp-solution. Then use @thm:exu-flow to prove $e^{(t + s)A} = e^{tA}e^{sA}$ again. Which facts about $e^{tA}$ does this proof use?
:::

::: exercise exr:exu-log-lipschitz {level=2}
Let $f(y) = -y\log|y|$ for $y \ne 0$ and $f(0) = 0$.

1. Show that $|f(y) - f(z)| \le 3|y - z| \log(1/|y - z|)$ for $|y|, |z| \le e^{-2}$ with $y \ne z$. Hint: for $y$ and $z$ of the same sign, write $f(y) - f(z)$ as an integral of $f'$, and use that $|\log s|$ decreases on $(0, 1)$.
2. Deduce from @thm:exu-osgood that $y = 0$ is the only solution of $y' = f(y)$ through a point of the line $y = 0$.
3. Solve $y' = f(y)$ with $y(0) = y_0 > 0$ by the substitution $u = \log y$. Show that the solution exists for all $t$, never reaches $0$, and tends to $1$ as $t \to \infty$.
:::

::: exercise exr:exu-sqrt-nonunique {level=2}
Find all solutions of $y' = \sqrt{|y|}$ with $y(0) = 0$, and all solutions with $y(0) = -1$. Show that the problem with $y(0) = -1$ has exactly one solution on $(-\infty, 2)$, but infinitely many on $\mathbb{R}$.
:::

::: exercise exr:exu-hard-spring {level=2}
Write $x'' = -x - x^3$ as a system, and show that $H = \tfrac12 y^2 + \tfrac12 x^2 + \tfrac14 x^4$ is a first integral. Show that its level sets are compact, and deduce that all solutions exist for all time. Does the right side satisfy the growth condition of @prop:exu-linear-growth?
:::

::: exercise exr:exu-blowup-compute {level=2 compute=true}
Follow the solution of $y' = y^2 - t$ with $y(0) = 1$ by the classical Runge-Kutta method until it blows up, and estimate the blow-up time to four digits. Near the blow-up the step must shrink, or the program must switch to $w = 1/y$: derive the equation for $w$ and use it. Repeat for $y(0) = 0.8$ and $y(0) = 0.75$. What happens to the blow-up time as $y(0)$ approaches $0.7290$, the value of @fig:foe-opening?
:::

::: exercise exr:exu-lean {level=2 lean=true}
In Lean with Mathlib, the theorem `ODE_solution_unique` says that two solutions of $\mathbf{x}' = \mathbf{v}(t, \mathbf{x})$ on $[a, b]$ with the same value at $a$ agree on $[a, b]$, when $\mathbf{v}(t, \cdot)$ is Lipschitz on a set that contains both solutions. Use it to prove that two functions $f, g \colon \mathbb{R} \to \mathbb{R}$ with $f' = f$, $g' = g$ and $f(0) = g(0)$ agree on $[0, b]$ for each $b$. Then deduce that a function with $f' = f$ and $f(0) = 1$ is $\exp$ on $[0, b]$.
:::

::: lean exr:exu-lean
:::

::: exercise exr:exu-comparison {level=3}
Let $f$ be continuous and locally Lipschitz on $\mathbb{R}^2$, and let $y$ be the maximal solution of $y' = f(t, y)$ with $y(t_0) = b$, on $(\omega_-, \omega_+)$.

1. Let $f(t, y) \ge y^2$ for all $t$ and all $y \ge 1$, and let $b \ge 1$. Show that $\omega_+ \le t_0 + 1/b$.
2. Let $|f(t, y)| \le 1 + y^2$ everywhere. Show that $\omega_+ \ge t_0 + \pi/2 - \arctan|b|$.
3. Apply both parts to $y' = y^2 + 1/(1 + t^2)$ with $y(0) = 1$.
:::

::: exercise exr:exu-bounded-global {level=3}
Let $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^n$ be locally Lipschitz, and let $\mathbf{x}$ be a maximal solution of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ on $(\omega_-, \omega_+)$.

1. Show that if $\mathbf{x}$ is bounded on $[0, \omega_+)$, then $\omega_+ = \infty$.
2. Show that if $\omega_+ = \infty$ and $\mathbf{x}(t) \to \mathbf{p}$ as $t \to \infty$, then $\mathbf{f}(\mathbf{p}) = \mathbf{0}$.
3. Give an example of a bounded solution with $\omega_+ = \infty$ that does not converge.
:::

::: exercise exr:exu-periodic {level=3}
Let $\mathbf{x}$ be a maximal solution of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ with $\mathbf{x}(t_1) = \mathbf{x}(t_2)$ for some $t_1 < t_2$, and let $T = t_2 - t_1$. Show that $\mathbf{x}$ is defined on all of $\mathbb{R}$, that $\mathbf{x}(t + T) = \mathbf{x}(t)$ for all $t$, and that the orbit is the closed curve $\mathbf{x}([t_1, t_2])$. Show that if $\mathbf{x}$ is not constant, then there is a smallest $p > 0$ with $\mathbf{x}(t + p) = \mathbf{x}(t)$ for all $t$.
:::

::: exercise exr:exu-sublevel {level=3}
Let $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^n$ be locally Lipschitz.

1. Let $H \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^1$ with $\nabla H \cdot \mathbf{f} \le 0$ everywhere, and let each set $\{ H \le c \}$ be compact. Show that these sets are positively invariant and that each solution exists for all $t \ge 0$.
2. Let $\mathbf{x} \cdot \mathbf{f}(\mathbf{x}) < 0$ for all $\mathbf{x}$ with $\lVert \mathbf{x} \rVert = R$, for the Euclidean norm. Show that the closed ball $\bar B(\mathbf{0}, R)$ is positively invariant.
3. Show that each closed ball about $\mathbf{0}$ is positively invariant for $x' = -x + y^2$, $y' = -y - xy$, and that each solution exists for all $t \ge 0$.
:::

::: exercise exr:exu-osgood-paper {level=4 source=osgood1898}
In his paper of 1898 [@osgood1898], Osgood proved that $dy/dx = f(x, y)$ has a solution for a continuous $f$, without the Lipschitz condition, and gave a weaker condition on $f$ under which the solution is unique. The condition of @def:exu-osgood-condition can not be weakened in the following sense. Let $\omega$ be continuous, increasing and concave on $[0, \infty)$, with $\omega(0) = 0$, $\omega(r) > 0$ for $r > 0$, and $\int_0^1 dr/\omega(r) < \infty$.

1. Show that $|\omega(a) - \omega(b)| \le \omega(|a - b|)$ for $a, b \ge 0$, and that $f(y) = \omega(|y|)$ satisfies $|f(y) - f(z)| \le \omega(|y - z|)$.
2. Show that $y' = \omega(|y|)$, $y(0) = 0$ has a solution that is positive for $t > 0$, besides $y = 0$.
3. Which $\omega(r) = r^\alpha$ satisfy @eq:exu-osgood-integral?
:::

::: exercise exr:exu-lindelof-paper {level=4 source=lindelof1894}
Picard proved that his iterates converge on an interval $|t - t_0| \le h$ with $h$ less than $a$, $b/M$ and $1/L$, where $L$ is the Lipschitz constant. Lindelöf's note [@lindelof1894] removes the bound $1/L$. Prove his result for one equation on the rectangle $|t - t_0| \le a$, $|y - y_0| \le b$, with $h = \min(a, b/M)$. Show by induction that the iterates stay in the rectangle and that
$$ |\varphi_{k+1}(t) - \varphi_k(t)| \le \frac{M L^k |t - t_0|^{k+1}}{(k + 1)!} , $$
and deduce the uniform convergence. Compare with the weighted norm of N3 (@def:cmap-weighted-norm), which reaches the same interval.
:::
