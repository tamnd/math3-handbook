---
title: Periodic orbits and limit cycles
---

In this chapter $W$ is an open set in $\mathbb{R}^2$, $\mathbf{f} \colon W \to \mathbb{R}^2$ is of class $C^1$, and we study the autonomous system
$$ \mathbf{x}' = \mathbf{f}(\mathbf{x}) $$ {#eq:pbt-system}
with its flow $\varphi$ (@def:exu-flow). Chapter 11 found closed orbits in families, around the centers of conservative systems and of the Lotka-Volterra system. This section meets closed orbits of another kind, which attract the orbits near them.

## Periodic orbits

::: definition def:pbt-periodic-orbit (Periodic orbit)
A solution $\mathbf{x}$ of @eq:pbt-system is periodic if it is defined on $\mathbb{R}$, it is not constant, and there is a $T > 0$ with $\mathbf{x}(t + T) = \mathbf{x}(t)$ for all $t$. The smallest such $T$ is its period, and its orbit is a **periodic orbit**, or closed orbit.
:::

::: lean def:pbt-periodic-orbit
:::

By @exr:exu-periodic, a nonconstant solution that passes the same point at two times $t_1 < t_2$ is periodic, and a smallest period exists. In the notation of the flow, $\boldsymbol{\xi}$ lies on a periodic orbit of period $T$ when $\varphi_T(\boldsymbol{\xi}) = \boldsymbol{\xi}$, $\varphi_t(\boldsymbol{\xi}) \ne \boldsymbol{\xi}$ for $0 < t < T$. In Mathlib this is `Function.IsPeriodicPt` for the map $\varphi_T$. A periodic orbit $\Gamma$ is the image of $[0, T]$, a simple closed curve of class $C^1$ whose tangent $\mathbf{f}$ never vanishes. By @thm:phpl-orbit-encloses its inside contains an equilibrium when $\mathbf{f}$ is of class $C^2$ and the inside lies in $W$.

The closed orbits of Chapter 11 come in families. For the pendulum and the Lotka-Volterra system each closed orbit is a level curve of a first integral, and the nearby level curves are closed orbits too. The same holds for a linear center. In fact a linear system $\mathbf{x}' = A\mathbf{x}$ can never have an isolated closed orbit: if $\mathbf{x}(t)$ is periodic, so is $c\,\mathbf{x}(t)$ for every $c > 0$.

::: definition def:pbt-limit-cycle (Limit cycle)
A periodic orbit $\Gamma$ is a **limit cycle** if some neighbourhood of $\Gamma$ contains no other periodic orbit. It is *attracting* if it has a neighbourhood $U$ such that $\operatorname{dist}(\varphi_t(\boldsymbol{\xi}), \Gamma) \to 0$ as $t \to \infty$ for each $\boldsymbol{\xi} \in U$, and *repelling* if the same holds as $t \to -\infty$.
:::

::: lean def:pbt-limit-cycle
:::

## A limit cycle in polar form

The simplest limit cycles come from systems that are easy to write in polar coordinates $x = r \cos \theta$, $y = r \sin \theta$. Differentiating $r^2 = x^2 + y^2$ and $\tan \theta = y / x$ along a solution with $r > 0$ gives
$$ r r' = x x' + y y' , \qquad r^2 \theta' = x y' - y x' . $$ {#eq:pbt-polar-rules}

::: example ex:pbt-polar (A circle that attracts)
Consider
$$ x' = x (1 - x^2 - y^2) - y , \qquad y' = y (1 - x^2 - y^2) + x . $$ {#eq:pbt-polar}
By @eq:pbt-polar-rules, $r r' = r^2 (1 - r^2)$ and $r^2 \theta' = r^2$, so for $r > 0$
$$ r' = r (1 - r^2) , \qquad \theta' = 1 . $$
The two equations are uncoupled. The angle turns at the speed $1$, and $r$ solves a logistic equation in $u = r^2$: $u' = 2u(1 - u)$, with the solution
$$ r(t) = \big( 1 + (r_0^{-2} - 1) e^{-2t} \big)^{-1/2} , \qquad r(0) = r_0 > 0 . $$ {#eq:pbt-polar-solution}
For $r_0 = 1$ this is the periodic solution $(\cos(t + \theta_0), \sin(t + \theta_0))$ on the unit circle $\Gamma$, with the period $2\pi$. For $0 < r_0 < 1$ the radius increases to $1$, and for $r_0 > 1$ it decreases to $1$. So every orbit other than the equilibrium $\mathbf{0}$ spirals towards $\Gamma$, as @fig:pbt-polar shows. The only periodic orbit is $\Gamma$, since a periodic orbit has a periodic radius, and the radius is monotone on each orbit other than $\Gamma$. So $\Gamma$ is an attracting limit cycle.
:::

::: figure fig:pbt-polar {fig=n4-pbt-polar panels=2 width=1.0}
The system @eq:pbt-polar. (a) Two orbits spiral to the unit circle (accent), one from near the origin and one from outside. (b) The radius $r(t)$ of @eq:pbt-polar-solution for several initial radii: it increases or decreases to $1$.
:::

The same argument works for $r' = r\,h(r)$, $\theta' = 1$ with any function $h$ of class $C^1$. Each zero $\rho > 0$ of $h$ gives a periodic orbit, the circle $r = \rho$. It attracts when $h$ changes sign from $+$ to $-$ at $\rho$, and it repels when $h$ changes sign from $-$ to $+$. When $h$ keeps its sign, it attracts from one side and repels from the other. For example $r' = r(1 - r)(2 - r)$ has a repelling circle at $r = 1$ and an attracting circle at $r = 2$.

Chapter 10 met the limit cycle of $x_1' = x_2$, $x_2' = -x_1 + x_2(1 - x_1^2 - x_2^2)$ through LaSalle's principle (@ex:lyap-lasalle-circle), and Chapter 9 found small limit cycles that are born when a focus loses its stability (@thm:lzn-hopf). In all these examples the cycle is a circle, or close to one, and it is known in advance. For the van der Pol equation it is not.

## The van der Pol oscillator

Let $\mu > 0$. The **van der Pol equation** $x'' - \mu (1 - x^2) x' + x = 0$ is the system
$$ x' = y , \qquad y' = -x + \mu (1 - x^2) y , $$ {#eq:pbt-van-der-pol}
which Chapter 11 met as @eq:phpl-van-der-pol. Its only equilibrium is $\mathbf{0}$, where the Jacobian matrix $\begin{pmatrix} 0 & 1 \\ -1 & \mu \end{pmatrix}$ has the trace $\mu > 0$ and the determinant $1$. Both eigenvalues have positive real part, so $\mathbf{0}$ repels (@prop:lzn-repelling): an unstable focus for $\mu < 2$ and an unstable node for $\mu \ge 2$.

The energy $E = \frac12 (x^2 + y^2)$ of the undamped oscillator explains the rest. Along solutions
$$ \frac{d E}{dt} = x y + y \big( -x + \mu (1 - x^2) y \big) = \mu (1 - x^2) y^2 . $$
In the strip $|x| < 1$ the friction feeds energy in, and outside it the friction takes energy out. A small orbit stays in the strip most of the time and grows; a large orbit spends most of its time outside the strip and shrinks. Between them we expect a closed orbit on which the gain and the loss balance over one turn. @fig:pbt-opening shows it for $\mu = 1$. @sec:pbt-trapping proves that it exists for every $\mu > 0$ (@prop:pbt-van-der-pol), and @sec:pbt-poincare-map states that it is unique and attracts all other orbits except $\mathbf{0}$.

For small $\mu$ the cycle is close to the circle of radius $2$, and its period is close to $2\pi$. A simple balance shows why. On the circle $x = R \cos t$, $y = -R \sin t$ the energy gained in one turn is
$$ \int_0^{2\pi} \mu (1 - R^2 \cos^2 t) R^2 \sin^2 t \, dt = \mu \pi R^2 \Big( 1 - \frac{R^2}{4} \Big) , $$
which vanishes for $R = 2$. The numbers bear this out: the cycle reaches $|x| = 2.0001$ for $\mu = 0.1$ and $|x| = 2.009$ for $\mu = 1$. For large $\mu$ the cycle changes shape, as @sec:pbt-poincare-map shows.

::: check chk:pbt-cycles
1. Find the periodic orbits of $r' = r (r^2 - 1)(4 - r^2)$, $\theta' = 1$, and say which attract.
2. Why can a linear system $\mathbf{x}' = A\mathbf{x}$ have no limit cycle?
3. Along the van der Pol system with $\mu = 1$, does the energy $E$ increase or decrease at the point $(2, 1)$?
:::
