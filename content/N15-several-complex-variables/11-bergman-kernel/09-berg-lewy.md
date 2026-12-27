---
title: An equation without solution
---

Let $L = \frac{\partial}{\partial \bar z} - i z \frac{\partial}{\partial t}$ on $\mathbb{C} \times \mathbb{R}$. This is the field @eq:berg-heisenberg of the hypersurface $\operatorname{Im} w = \lvert z \rvert^2$, with $t$ for $\operatorname{Re} w$. The equation $L u = f$ is linear, its coefficients are polynomials, and $L$ is nowhere 0. For the simpler equation $\partial u / \partial \bar z = f$ there is a local solution for each smooth $f$. We try the right side $f = t$. One finds
$$ u = \bar z t + \tfrac i2 z \bar z^2 , \qquad L u = t + i z \bar z - i z \bar z = t . $$ {#eq:berg-lewy-example}
In 1957 Hans Lewy found that for many smooth functions $f(t)$ there is no solution at all [@lewy1957].

::: theorem thm:berg-lewy (Lewy) {lean="none: not in Mathlib"}
Let $\psi$ be a real function of class $C^1$ on an interval around $0$. Suppose that there is a function $u$ of class $C^1$ on a neighborhood of $0$ in $\mathbb{C} \times \mathbb{R}$ with
$$ \frac{\partial u}{\partial \bar z} - i z \, \frac{\partial u}{\partial t} = \psi'(t) . $$ {#eq:berg-lewy}
Then $\psi$ is real analytic near $0$.
:::

::: proof
Let $u$ satisfy @eq:berg-lewy for $\lvert z \rvert^2 \le S$ and $\lvert t \rvert < \tau$. We integrate over circles. For $0 \le s \le S$ and $\lvert t \rvert < \tau$ let
$$ U(s, t) = \oint_{\lvert z \rvert = \sqrt s} u(z, t) \, dz = i \sqrt s \int_0^{2\pi} u(\sqrt s \, e^{i\theta}, t) \, e^{i\theta} \, d\theta . $$ {#eq:berg-circle-integral}
Then $U$ and $\partial U / \partial t$ are continuous, and $U(0, t) = 0$. By @prop:cint-green and the equation
$$ U(s, t) = 2i \int_{\lvert z \rvert^2 < s} \frac{\partial u}{\partial \bar z} \, d\lambda = - 2 \int_{\lvert z \rvert^2 < s} z \, \frac{\partial u}{\partial t} \, d\lambda + 2 \pi i s \, \psi'(t) . $$
In the last integral put $z = \sqrt\sigma \, e^{i\theta}$, so $d\lambda = \frac12 \, d\sigma \, d\theta$. The integral over $\theta$ is $-i \, \frac{\partial U}{\partial t}(\sigma, t)$ by the $t$-derivative of @eq:berg-circle-integral. So
$$ U(s, t) = i \int_0^s \frac{\partial U}{\partial t}(\sigma, t) \, d\sigma + 2 \pi i s \, \psi'(t) , \qquad \frac{\partial U}{\partial s} = i \, \frac{\partial U}{\partial t} + 2 \pi i \, \psi'(t) . $$ {#eq:berg-lewy-ode}
Now let $V(s, t) = U(s, t) + 2 \pi \psi(t)$. This is a function of class $C^1$ with $\frac{\partial V}{\partial s} = i \frac{\partial V}{\partial t}$. For the complex variable $\omega = t + i s$ this is the equation
$$ \frac{\partial V}{\partial \bar\omega} = \frac12 \Bigl( \frac{\partial V}{\partial t} + i \, \frac{\partial V}{\partial s} \Bigr) = 0 . $$
So $V$ is holomorphic in $\omega$ on the rectangle $0 < s < S$, $\lvert t \rvert < \tau$. It is continuous up to the side $s = 0$, and there it has the real values $2 \pi \psi(t)$. By part 2 of @thm:harm-schwarz-reflection it extends to a holomorphic function near $0$. Hence $\psi$ is real analytic.
:::

@fig:berg-circles shows the two variables of the proof. In the example @eq:berg-lewy-example we have $\psi = \frac12 t^2$, and the proof gives $V = \pi (t + is)^2$.

::: figure fig:berg-circles {fig=n15-berg-circles width=0.95 panels=2}
Left: the circles $\lvert z \rvert^2 = s$ over which $u(\cdot, t)$ is integrated. Right: the plane of $\omega = t + is$. The function $V$ is holomorphic on the gray rectangle, and it is real on the side $s = 0$.
:::

So the equation $L u = f$ has no $C^1$ solution near $0$ if $f = \psi'$ for a real $C^\infty$ function $\psi$ that is not real analytic near $0$. An example is
$$ \psi(t) = e^{-1/t^2} , \qquad f(t) = \frac{2}{t^3} \, e^{-1/t^2} , \qquad \psi(0) = f(0) = 0 . $$ {#eq:berg-no-solution}
All derivatives of $\psi$ at $0$ are 0, but $\psi \ne 0$. If $f$ is real analytic, the Cauchy-Kovalevskaya theorem (@thm:pcl-kovalevskaya) gives a local solution, since, with $z = x + iy$, $L$ has a nonzero coefficient for $\partial / \partial x$. So smooth and real analytic right sides behave in different ways. The cause is the commutator $[L, \bar L] = 2i \, \partial / \partial t$, that is, the Levi form. For the flat hypersurface $\operatorname{Im} w = 0$ the field is $\partial / \partial\bar z$, and there each smooth right side has a solution.

## The complex of the boundary

Kohn and Rossi [@kohnrossi1965] made the tangential equations into a complex of operators $\bar\partial_b$ on the boundary, parallel to the complex of $\bar\partial$. On functions, $\bar\partial_b f = 0$ says that $f$ is a CR function. For the ball in $\mathbb{C}^2$ the equation $\bar\partial_b u = \alpha$ is one equation $L u = f$ with the field @eq:berg-sphere-field, and by @thm:berg-lewy it is not always solvable.

Inside the domain the situation is better. Kohn's theorem for the $\bar\partial$-Neumann problem [@kohn1963; @kohn1964] says the following. Let $\Omega$ be a strongly pseudoconvex domain with a $C^\infty$ boundary, and let $\alpha$ be a $(0, 1)$-form with coefficients in $C^\infty(\overline\Omega)$ and $\bar\partial\alpha = 0$. Then the solution $u$ of $\bar\partial u = \alpha$ with the least norm in $L^2(\Omega)$ lies in $C^\infty(\overline\Omega)$. With $\alpha = \bar\partial f$ this solution is $f - P_\Omega f$. So the projection $P_\Omega$ maps $C^\infty(\overline\Omega)$ into itself, as we used in Section 11.5.

::: check chk:berg-lewy
1. Find a solution of $L u = 1$.
2. Where does the proof use that $\psi$ is real?
3. Let $\psi(t) = \lvert t \rvert^3$. Does @eq:berg-lewy have a $C^1$ solution near the point $(0, 1)$, and near $(0, 0)$?
:::
