---
title: Differential equations and direction fields
---

The simplest equation for an unknown function $y$ with its derivative is $y' = g(x)$ for a given function $g$. Its solutions are the antiderivatives of $g$. Other equations contain $y$ itself on the right: $y' = y$, $y' = y - x$ or $y' = y^2$. The equation $y'' = -y$ contains the second derivative. This chapter studies the equations of the first kind, where the derivative is a given function of $x$ and $y$.

::: definition def:ode-first-order (Differential equation of first order)
Let $D \subseteq \mathbb{R}^2$ and let $f : D \to \mathbb{R}$. The equation $y' = f(x, y)$ is a **differential equation** of first order. A solution of it on an interval $I$ with more than one point is a differentiable function $y : I \to \mathbb{R}$ with $(x, y(x)) \in D$ and $y'(x) = f(x, y(x))$ for all $x \in I$.
:::

::: lean def:ode-first-order
:::

The order of an equation is the order of the highest derivative in it, so $y'' = -y$ has order 2. In $y' = f(x, y)$ the letter $y$ has two jobs: on the left it is the unknown function, and on the right it is the second variable of $f$. A solution $y$ turns the equation into an identity in $x$.

An equation has many solutions, as an integral has many antiderivatives. One value of the solution picks one of them.

::: definition def:solution-ivp (Initial value problem)
Let $f : D \to \mathbb{R}$ and $(x_0, y_0) \in D$. The **initial value problem**
$$ y' = f(x, y), \qquad y(x_0) = y_0 $$ {#eq:ode-ivp}
asks for a solution $y$ of $y' = f(x, y)$ on an interval $I$ that contains $x_0$, with $y(x_0) = y_0$. The condition $y(x_0) = y_0$ is the initial condition.
:::

::: lean def:solution-ivp
:::

::: example ex:ode-antiderivative (An equation without y on the right)
Let $g$ be continuous on an interval $I$ and $x_0 \in I$. The problem $y' = g(x)$, $y(x_0) = y_0$ has the solution $y(x) = y_0 + \int_{x_0}^x g(t)\,dt$ on $I$, by @thm:ftc-first. It has no other solution on $I$: if $z$ is a second one, then $(y - z)' = 0$, so $y - z$ is constant by @prop:zero-derivative-constant, and the constant is $y(x_0) - z(x_0) = 0$. So a differential equation is a wider form of an integral, and its theory must contain the theory of the integral.
:::

## Direction fields

The equation $y' = f(x, y)$ gives, at each point $(x, y)$ of $D$, the slope $f(x, y)$ that a solution through this point must have. Draw at many points a short segment with this slope. The picture is the **direction field** of the equation. A solution is a curve that is tangent, at each of its points, to the segment of the field there. In @fig:ode-direction-field the equation is $y' = y - x$. On the line $y = x + c$ the slope is $c$ everywhere, so the segments along each such line are parallel. Curves of equal slope like these are called isoclines, and they make a field quick to draw by hand.

The field of @fig:ode-direction-field shows more than the solutions $x + 1 + Ce^x$ that we will find in @sec:ode-linear. On the line $y = x + 1$ the slope is 1, the slope of the line itself, so this line is a solution. Above it the slopes are steeper than 1, so a solution that starts above the line moves away from it upward, and one that starts below moves away downward. A small change in the initial value grows: at $x = 3$ the solutions with $C = \pm 0.1$ are $0.1 e^3 = 2.0$ away from the line.

::: example ex:ode-tan (A solution on a bounded interval)
Let $y = \tan x$ on $(-\pi/2, \pi/2)$. By @eq:elem-tan-derivative, $y' = 1 + \tan^2 x = 1 + y^2$, and $y(0) = 0$. So $\tan$ solves the problem $y' = 1 + y^2$, $y(0) = 0$. The right side $1 + y^2$ is defined and smooth on all of $\mathbb{R}^2$, and yet this solution exists only on an interval of length $\pi$: it tends to $\pm \infty$ at the ends. The slope $1 + y^2$ grows so fast with $y$ that the solution reaches infinity in finite time. A theorem of existence can therefore give a solution only on an interval that depends on the equation.
:::

::: check chk:ode-intro
1. Show that $y = Ce^{x^2}$ solves $y' = 2xy$ for each real $C$, and find the solution with $y(0) = 3$.
2. Which slope does the direction field of $y' = x^2 + y^2$ have at $(1, 2)$? At which points is the slope 0?
3. Solve $y' = \cos x$, $y(0) = 2$.
:::
