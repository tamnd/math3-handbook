---
title: Viscosity
---

In @sec:pcs-entropy we took the entropy inequalities from the equation with a small viscosity, under the assumption that its solutions converge. For Burgers' equation we can prove the convergence, because
$$ u_t + uu_x = \varepsilon u_{xx} \quad (t > 0) , \qquad u(x, 0) = g(x) $$ {#eq:pcs-viscous-burgers}
has an explicit solution for each $\varepsilon > 0$.

## A shock with a width

First we look for a wave with a fixed shape and the speed $s$ that goes from $1$ on the left to $0$ on the right: $u(x, t) = w(x - st)$. The equation is $-sw' + ww' = \varepsilon w''$. We integrate it once: $\varepsilon w' = \frac12 w^2 - sw$, where the constant is $0$ because $w$ and $w'$ tend to $0$ on the right. On the left $w \to 1$ and $w' \to 0$, so $s = \frac12$, the speed of the shock. The equation $w' = -\frac{1}{2\varepsilon} w(1 - w)$ has the solution $w(\xi) = \frac{1}{1 + e^{\xi/(2\varepsilon)}}$, up to a shift of $\xi$. So
$$ u(x, t) = \tfrac12 \Big( 1 - \tanh \frac{x - t/2}{4\varepsilon} \Big) . $$ {#eq:pcs-traveling}
The transition has a width proportional to $\varepsilon$ (@fig:pcs-viscous). As $\varepsilon \to 0$ the wave tends to the shock at each point $x \ne \frac t2$. A wave that goes up from $0$ to $1$ does not exist: the same calculation with $w(-\infty) = 0$ and $w(\infty) = 1$ gives $\varepsilon w' = -\frac12 w(1 - w) < 0$, a contradiction. The viscosity knows the entropy condition.

::: figure fig:pcs-viscous {fig=n9-pcs-viscous width=0.8}
The traveling wave @eq:pcs-traveling at the time $t = 0$ for $\varepsilon = 0.2$, $0.1$ and $0.03$, and the shock (thin). From the value $0.9$ to the value $0.1$ the wave needs the length $4\varepsilon \log 9 = 8.8\varepsilon$.
:::

## The Cole-Hopf transformation

We integrate the equation as in the last sections. If $U_x = u$ and $U_t + \frac12 (U_x)^2 = \varepsilon U_{xx}$, then $u$ solves @eq:pcs-viscous-burgers. Now let $\phi = e^{-U/(2\varepsilon)}$. Then
$$ \phi_t = -\frac{\phi}{2\varepsilon} U_t , \qquad \varepsilon\phi_{xx} = -\frac{\phi}{2\varepsilon} \big( \varepsilon U_{xx} - \tfrac12 (U_x)^2 \big) , $$
so the equation for $U$ becomes $\phi_t = \varepsilon\phi_{xx}$, a heat equation. The nonlinear term has disappeared. In terms of $u$ the substitution is
$$ u = -2\varepsilon \frac{\phi_x}{\phi} . $$ {#eq:pcs-cole-hopf}
This is the **Cole-Hopf transformation**, found by Hopf [@hopf1950] and Cole [@cole1951]. The heat equation has a solution formula, and we go back.

::: proposition prop:pcs-cole-hopf (Burgers' equation with viscosity)
Let $\varepsilon > 0$, let $g$ be measurable with $|g| \le B$, and let $G(x) = \int_0^x g(y) \, dy$. Let $A(y; x, t) = \frac{(x - y)^2}{2t} + G(y)$ and
$$ u^\varepsilon(x, t) = \frac{\int_{-\infty}^\infty \frac{x - y}{t} \, e^{-A(y; x, t)/(2\varepsilon)} \, dy}{\int_{-\infty}^\infty e^{-A(y; x, t)/(2\varepsilon)} \, dy} \qquad (t > 0) . $$ {#eq:pcs-cole-hopf-solution}
Then $u^\varepsilon$ has continuous derivatives of all orders for $t > 0$, solves @eq:pcs-viscous-burgers there, and satisfies $|u^\varepsilon| \le B$. If $g$ is continuous at $x_0$, then $u^\varepsilon(x, t) \to g(x_0)$ as $(x, t) \to (x_0, 0)$.
:::

For the proof one takes the solution $\phi$ of the heat equation with the data $e^{-G/(2\varepsilon)}$. These data are at most $e^{B|x|/(2\varepsilon)}$, so @thm:pht-cauchy applies for all times, after a change of the unit of time. @exr:pcs-cole-hopf-proof contains the steps.

## The limit

The function $A$ in the exponent is the function @eq:pcs-action of the Lax-Oleinik formula, since $L(q) = \frac12 q^2$. This is the reason for the next theorem. The number $u^\varepsilon(x, t)$ is the mean of $\frac{x - y}{t}$ with a weight that is largest where $A$ is smallest. For small $\varepsilon$ all weight is near the minimum point.

::: theorem thm:pcs-vanishing (Small viscosity)
Let $g$ be bounded and measurable, let $u^\varepsilon$ be the function @eq:pcs-cole-hopf-solution, and let $u$ be the entropy solution of Burgers' equation @eq:pcs-burgers with the data $g$, given by @eq:pcs-lax-oleinik. Then
$$ u^\varepsilon(x, t) \to u(x, t) \qquad \text{as } \varepsilon \to 0 $$ {#eq:pcs-vanishing}
at each point $(x, t)$ with $t > 0$ and $x \notin N_t$, that is, where $A(\cdot; x, t)$ has exactly one minimum point. For each $t$ these are all $x$ except countably many, so they are almost all points. Also $\int_{-R}^R |u^\varepsilon(x, t) - u(x, t)| \, dx \to 0$ for all $t > 0$ and $R > 0$.
:::

::: proof
Fix $t > 0$ and $x \notin N_t$. Let $y_0 = y(x, t)$ be the minimum point and $A_0 = A(y_0; x, t)$. Let $r > 0$. The plan: we show that the part of the weight with $|y - y_0| \ge r$ becomes negligible as $\varepsilon \to 0$.

The quotient $\frac{A(y; x, t) - A_0}{(y - y_0)^2}$ is continuous and positive for $|y - y_0| \ge r$. It tends to $\frac{1}{2t}$ as $|y| \to \infty$, because $|G(y)| \le B|y|$. So it has a lower bound $\kappa > 0$, and
$$ A(y; x, t) - A_0 \ge \kappa(y - y_0)^2 \qquad \text{for } |y - y_0| \ge r . $$ {#eq:pcs-laplace-lower}
Since $A$ is continuous, there is an $r' > 0$ with $A(y; x, t) - A_0 \le \frac12 \kappa r^2$ for $|y - y_0| \le r'$.

We divide numerator and denominator of @eq:pcs-cole-hopf-solution by $e^{-A_0/(2\varepsilon)}$. The weight is then $\rho(y) = e^{-(A(y; x, t) - A_0)/(2\varepsilon)}$, and by @eq:pcs-lax-oleinik $u(x, t) = \frac{x - y_0}{t}$. So
$$ |u^\varepsilon(x, t) - u(x, t)| \le \frac1t \cdot \frac{\int |y - y_0| \, \rho(y) \, dy}{\int \rho(y) \, dy} \le \frac1t \Big( r + \frac{\int_{|y - y_0| \ge r} |y - y_0| \, \rho(y) \, dy}{\int \rho(y) \, dy} \Big) . $$
By @eq:pcs-laplace-lower the last numerator is at most $2\int_r^\infty ze^{-\kappa z^2/(2\varepsilon)} \, dz = \frac{2\varepsilon}{\kappa} e^{-\kappa r^2/(2\varepsilon)}$. The denominator is at least $2r'e^{-\kappa r^2/(4\varepsilon)}$, by the choice of $r'$. So the quotient is at most $\frac{\varepsilon}{\kappa r'} e^{-\kappa r^2/(4\varepsilon)}$, which tends to $0$ as $\varepsilon \to 0$. Hence the upper limit of $|u^\varepsilon - u|$ is at most $\frac rt$. This holds for each $r > 0$, so it is $0$.

The set $N_t$ is countable by @thm:pcs-lax-oleinik. Since $|u^\varepsilon - u| \le 2B$, the last claim follows by dominated convergence.
:::

At a point of a shock there are two minimum points or more, and the limit is some mean value. For the traveling wave it is $\frac12$ at the center.

So three ways lead to the same function: the inequalities of Kruzkov, the minimum of Lax and Oleinik, and the limit of small viscosity. The order matters. We first fix $\varepsilon > 0$, where @eq:pcs-viscous-burgers is a smooth problem, and let $\varepsilon \to 0$ at the end. The equation with $\varepsilon = 0$ does not know which of its integral solutions is meant.

::: check chk:pcs-burgers
1. Find the traveling wave from $u_- = 2$ to $u_+ = -2$. What is its speed?
2. Compute $u^\varepsilon$ from @eq:pcs-cole-hopf for the solution $\phi = 1 + e^{(t/4 - x/2)/\varepsilon}$ of $\phi_t = \varepsilon\phi_{xx}$.
3. Let $x_0$ be a point where $A(\cdot; x_0, t)$ has two minimum points. Why does the proof fail there?
:::
