---
title: Linear equations of first order
---

An equation of the form
$$ y' + p(x)\, y = q(x) , $$ {#eq:ode-linear}
with functions $p$ and $q$ on an interval $I$, is a **linear differential equation** of first order. It is linear because $y$ and $y'$ appear only to the first power and are not multiplied together. If $q = 0$, the equation is homogeneous. The equations $y' = ky$ and $y' = y - x$ are linear; $y' = y^2$ is not.

The proof of @thm:exp-ode-unique multiplied $y' - ky$ by $e^{-kx}$ and found a derivative. The same works here. Let $P$ be an antiderivative of $p$. By the product rule and the chain rule,
$$ \big( e^{P(x)} y \big)' = e^{P(x)} \big( y' + p(x) y \big) . $$
So after multiplication by $e^{P(x)}$, the left side of @eq:ode-linear is the derivative of $e^{P} y$. The factor $e^{P(x)}$ is an **integrating factor**.

::: theorem thm:linear-first-order (Linear equations of first order)
Let $p$ and $q$ be continuous on an interval $I$, let $x_0 \in I$ and $y_0 \in \mathbb{R}$, and let $P(x) = \int_{x_0}^x p(t)\,dt$. The problem $y' + p(x)y = q(x)$, $y(x_0) = y_0$ has exactly one solution on $I$, namely
$$ y(x) = e^{-P(x)} \left( y_0 + \int_{x_0}^x e^{P(t)} q(t)\,dt \right) . $$ {#eq:ode-linear-solution}
:::

::: proof
By @thm:ftc-first, $P$ is differentiable with $P' = p$, and the function $Q(x) = \int_{x_0}^x e^{P(t)} q(t)\,dt$ is differentiable with $Q' = e^{P} q$, since $e^{P} q$ is continuous. So $y = e^{-P}(y_0 + Q)$ is differentiable, and
$$ y' = -p\, e^{-P} (y_0 + Q) + e^{-P} e^{P} q = -p\,y + q . $$
Also $y(x_0) = e^0 (y_0 + 0) = y_0$. Now let $z$ be any solution on $I$. Then $(e^{P} z)' = e^{P}(z' + pz) = e^{P} q = Q'$, so $e^{P} z - Q$ is constant on $I$ by @prop:zero-derivative-constant. At $x_0$ its value is $y_0$. So $e^{P} z = y_0 + Q$, and $z = y$.
:::

::: lean thm:linear-first-order
:::

Unlike the solution of $y' = y^2$ in @ex:ode-separable-blowup, the solution of a linear equation exists on the whole interval where $p$ and $q$ are continuous. The formula @eq:ode-linear-solution also shows the structure of all solutions. With any constant $C$ in place of $y_0$ it gives one particular solution plus $Ce^{-P}$, and the functions $Ce^{-P}$ are the solutions of the homogeneous equation. The difference of two solutions of @eq:ode-linear solves the homogeneous equation, as for a linear system of equations in algebra.

::: example ex:ode-linear-direction (The equation of the direction field)
The equation $y' = y - x$ of @fig:ode-direction-field is $y' - y = -x$, with $p = -1$ and $q = -x$. An integrating factor is $e^{-x}$, and $(e^{-x} y)' = -x e^{-x}$. Integration by parts gives $\int -x e^{-x}\,dx = (x + 1) e^{-x} + C$, so $e^{-x} y = (x + 1)e^{-x} + C$ and
$$ y = x + 1 + Ce^x . $$
These are the curves of @fig:ode-direction-field, and $C = 0$ gives the line $y = x + 1$.
:::

::: example ex:ode-forced (A forced equation)
Solve $y' + y = \sin x$. Here $P = x$, and we look first for one solution of the form $a \sin x + b \cos x$. Its derivative is $a \cos x - b \sin x$, so $y' + y = (a - b)\sin x + (a + b)\cos x$. This is $\sin x$ for $a - b = 1$ and $a + b = 0$, so $a = \tfrac12$ and $b = -\tfrac12$. All solutions are
$$ y(x) = \tfrac12 (\sin x - \cos x) + Ce^{-x}, \qquad C = y(0) + \tfrac12 . $$
The term $Ce^{-x}$ remembers the initial value, and it fades. After a few units of $x$ every solution follows the periodic solution $\tfrac12(\sin x - \cos x)$, as @fig:ode-integrating-factor shows. At $x = 5$ the memory term is less than $e^{-5}|C| = 0.0067\,|C|$.
:::

::: figure fig:ode-integrating-factor {fig=n1-integrating-factor width=0.8}
Solutions of $y' + y = \sin x$ on $[0, 12]$ with $y(0) = -2, -1, 0, 1, 2$, and the periodic solution $\tfrac12(\sin x - \cos x)$ (in colour). The difference between a solution and the periodic one is $Ce^{-x}$, so all the curves close in on the coloured one.
:::

One model of this kind is a room heated by the sun, whose temperature $y$ follows the outside temperature with a delay. Another is Newton's law of cooling $T' = -k(T - A)$ for a body in a room at the temperature $A$ (@exr:ode-cooling).

::: check chk:ode-linear
1. Solve $y' + 2y = 4$, $y(0) = 0$.
2. Solve $y' - y/x = x$ on $(0, \infty)$. Use the integrating factor $1/x$.
3. Explain with @ex:ode-forced why each solution of $y' + y = \sin x$ satisfies $\left| y(x) - \tfrac12 (\sin x - \cos x) \right| = \left| y(0) + \tfrac12 \right| e^{-x}$.
:::
