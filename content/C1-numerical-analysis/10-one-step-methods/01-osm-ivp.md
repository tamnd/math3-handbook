---
title: Initial value problems
---

N1 studied the [[initial-value-problem|initial value problem]] @eq:ode-ivp for one unknown function. Most problems in practice have several unknowns: the positions and speeds of bodies, the sizes of populations, the concentrations in a reaction. So in this chapter the unknown is a function $y : [t_0, T] \to \mathbb{R}^{n}$, and the problem is
$$ y'(t) = f(t, y(t)), \qquad y(t_0) = y_0 , $$ {#eq:osm-ivp}
with $f : [t_0, T] \times \mathbb{R}^{n} \to \mathbb{R}^{n}$ and $y_0 \in \mathbb{R}^{n}$. We write the variable as $t$, for time, where N1 wrote $x$.

## Existence and the growth of differences

Fix a [[norm]] $\lvert \cdot \rvert$ on $\mathbb{R}^{n}$. The programs use the max norm. The function $f$ satisfies a [[lipschitz-condition|Lipschitz condition]] in $y$ with the constant $L$ if
$$ \lvert f(t, y) - f(t, z) \rvert \le L \, \lvert y - z \rvert \quad \text{for all } t \in [t_0, T] \text{ and } y, z \in \mathbb{R}^{n} . $$ {#eq:osm-lipschitz}
If $f$ has continuous partial derivatives in $y$, and the [[jacobian-matrix|Jacobian matrix]] $\partial f / \partial y$ has an operator norm at most $L$ on a convex set, then @eq:osm-lipschitz holds there. This is the mean value inequality of N2.

The proofs of the theorem of Picard and Lindelöf (@thm:picard-lindelof) and of Grönwall's inequality (@thm:gronwall) use the absolute value only through the triangle inequality, in the form $\lvert \int g \rvert \le \int \lvert g \rvert$. This inequality holds for a vector function $g$ and any norm: it holds for Riemann sums by the triangle inequality, and so for the integral. So both results hold in $\mathbb{R}^{n}$ word for word. If $f$ is continuous and satisfies @eq:osm-lipschitz, then @eq:osm-ivp has exactly one solution on $[t_0, T]$, and two solutions $y$ and $z$ satisfy
$$ \lvert y(t) - z(t) \rvert \le e^{L (t - t_0)} \, \lvert y(t_0) - z(t_0) \rvert . $$ {#eq:osm-growth}
A difference in the start value can grow by the factor $e^{L(t - t_0)}$, and the errors of a numerical method grow in the same way. If the Lipschitz condition holds only on a bounded set, the solution exists until it leaves that set; our examples stay in bounded sets.

## Higher order equations

An equation of order $m$ for one unknown $u$,
$$ u^{(m)} = g(t, u, u', \dots, u^{(m - 1)}) , $$
becomes a first order system in $\mathbb{R}^{m}$ with the unknowns $y_1 = u$, $y_2 = u'$, ..., $y_m = u^{(m - 1)}$:
$$ y_1' = y_2, \quad \dots, \quad y_{m - 1}' = y_m, \quad y_m' = g(t, y_1, \dots, y_m) . $$
The start values are $u(t_0), u'(t_0), \dots, u^{(m - 1)}(t_0)$. In the same way a system of second order equations for $d$ unknowns becomes a first order system in $\mathbb{R}^{2d}$. So every method in this chapter is written for @eq:osm-ivp, and it applies to all these problems.

A non-autonomous system can also be made [autonomous]{.idx}, that is, free of $t$ on the right side: add the component $y_{n + 1} = t$ with $y_{n + 1}' = 1$. We use this in @sec:osm-runge-kutta.

## The test problems

The chapter uses a few problems again and again.

- *Decay and growth.* The scalar equation $y' = \lambda y$ has the solution $e^{\lambda t} y_0$. Every method of this chapter reduces on it to $y_{n + 1} = R(h\lambda) \, y_n$ with a function $R$, and this tells much about the method. With $\lambda = 1$ it is the problem of @fig:osm-opening.
- *The pendulum.* The angle $u$ of a pendulum satisfies $u'' = -\sin u$ in suitable units. As a system, $y_1' = y_2$, $y_2' = -\sin y_1$. The energy $E = \frac{1}{2} y_2^{2} - \cos y_1$ is constant along solutions, since $E' = y_2 y_2' + \sin y_1 \, y_1' = 0$.
- *Predator and prey.* The Lotka-Volterra equations $u' = u (2 - v)$, $v' = v (u - 1)$ describe the numbers $u$ of prey and $v$ of predators. Their solutions are closed curves, and a method should keep them closed.
- *The Kepler problem.* A planet at $q \in \mathbb{R}^{2}$ around a fixed sun satisfies $q'' = -q / \lvert q \rvert_2^{3}$. It is a system in $\mathbb{R}^{4}$, with the energy $\frac{1}{2} \lvert q' \rvert_2^{2} - 1 / \lvert q \rvert_2$ and the angular momentum $q_1 q_2' - q_2 q_1'$ constant. Starting from $q = (1 - e, 0)$ and $q' = (0, \sqrt{(1 + e)/(1 - e)})$, the orbit is an ellipse with the eccentricity $e$ and the period $2\pi$.

The pendulum shows the first difference between methods. Each solution moves on a closed level curve of $E$. @fig:osm-pendulum shows Euler's method and the classical Runge-Kutta method of @sec:osm-runge-kutta, both with the step $0.1$. The Runge-Kutta solution stays on its curve. The Euler solution moves outward, its energy grows by $1.2$ in 200 steps, and it ends on a curve of much larger swing.

::: figure fig:osm-pendulum {fig=c1-osm-pendulum width=0.75}
The pendulum $y_1' = y_2$, $y_2' = -\sin y_1$ from $(1, 0)$ for $0 \le t \le 20$, with the step $h = 0.1$. Grey: level curves of the energy $E = \frac{1}{2} y_2^{2} - \cos y_1$. Accent: the classical Runge-Kutta method, whose energy changes by less than $10^{-4}$. Black: Euler's method, which spirals outward and gains the energy $1.2$.
:::

Euler's method is not wrong here. Its error is of size $h$ at a fixed time, as N1 proved, and with a smaller step the spiral becomes tighter. But the error over a long time interval is large, and it has a direction: it adds energy. @sec:osm-long-time returns to this.

::: check chk:osm-ivp
1. Write $u''' + u u'' = 0$, $u(0) = 0$, $u'(0) = 0$, $u''(0) = 1$ as a first order system with its start value.
2. Find a Lipschitz constant in the max norm for the system of the pendulum.
3. Two solutions of a system with $L = 2$ differ by $10^{-8}$ at $t = 0$. How large can the difference be at $t = 5$?
:::
