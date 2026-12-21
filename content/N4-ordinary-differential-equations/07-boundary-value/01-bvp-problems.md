---
title: Two-point problems
---

An initial value problem fixes the value and the slope of a solution at one point. Many problems from physics fix one condition at each of two points instead. This section gives the definitions and three examples, and it shows that the answers differ from those for initial value problems.

## The steady temperature in a rod

A thin rod lies along $[0, 1]$. Its sides are insulated, its two ends are held at the temperature $0$, and a source adds heat at the rate $f(t)$ per unit length. After a long time the temperature $u(t)$ no longer changes. Then the heat that flows out of a short piece $[t, t + \Delta t]$ through its ends equals the heat that the source adds in it. With Fourier's law the flow of heat is $-u'$, in units where the conductivity is $1$, and the balance is $-u'(t + \Delta t) + u'(t) = \int_t^{t + \Delta t} f$. Divide by $\Delta t$ and let $\Delta t \to 0$:
$$ -u'' = f \quad \text{on } [0, 1] , \qquad u(0) = 0 , \qquad u(1) = 0 . $$ {#eq:bvp-rod}
The equation is of second order, and there is one condition at each end. No condition fixes $u'(0)$: the slope at the end is part of the answer, since it gives the heat that leaves the rod there.

::: example ex:bvp-rod (Two heat sources)
For $f = 1$, two integrations give $u = -\frac12 t^2 + c_1 t + c_2$. The conditions give $c_2 = 0$ and $c_1 = \frac12$, so $u = \frac12 t (1 - t)$, with the largest value $\frac18$ at the middle.

Now let the same total heat $1$ enter only on the middle third: $f = 3$ on $[\frac13, \frac23]$ and $f = 0$ outside. The problem is symmetric about $t = \frac12$, so $u'(\frac12) = 0$. On the middle third $u'' = -3$, so $u'(t) = -3(t - \frac12)$, and $u'(\frac13) = \frac12$. On $[0, \frac13]$ the temperature is linear with $u(0) = 0$ and the slope $\frac12$. Together,
$$ u(t) = \frac{t}{2} \quad \text{on } \big[ 0, \tfrac13 \big] , \qquad u(t) = \frac{t}{2} - \frac32 \Big( t - \frac13 \Big)^2 \quad \text{on } \big[ \tfrac13, \tfrac12 \big] , $$
and $u(1 - t) = u(t)$. The largest value is $u(\frac12) = \frac14 - \frac{1}{24} = \frac{5}{24}$. Here $f$ has two jumps, and $u''$ has the same jumps, while $u$ and $u'$ are continuous.
:::

@fig:bvp-rod shows the two sources and the two temperatures. The same heat in a smaller region gives a higher temperature at the middle, $\frac{5}{24}$ against $\frac{3}{24}$. Near the ends both temperatures have the same slope $\frac12$, since the same heat $\frac12$ leaves through each end.

::: figure fig:bvp-rod {fig=n4-bvp-rod width=1.0}
The steady temperature in a rod with both ends at $0$. (a) Two heat sources with the same total heat $1$: $f = 1$ (solid) and $f = 3$ on the middle third (dashed). (b) The temperatures $u = \frac12 t(1 - t)$ with the largest value $\frac18$ (solid) and the piecewise quadratic of @ex:bvp-rod with the largest value $\frac{5}{24}$ (dashed).
:::

## Definitions

::: definition def:bvp-problem (Two-point boundary value problem)
Let $p$, $q$ and $g$ be continuous on $[a, b]$, with $a < b$. A linear **boundary value problem** on $[a, b]$ is the equation
$$ L y = y'' + p(t) y' + q(t) y = g(t) , \qquad a \le t \le b , $$ {#eq:bvp-linear}
together with two conditions $B_1 y = \gamma_1$ and $B_2 y = \gamma_2$, where $\gamma_1, \gamma_2$ are numbers and each $B_j$ is a linear form in the four values $y(a)$, $y'(a)$, $y(b)$, $y'(b)$, and $B_1$, $B_2$ are linearly independent. A solution is a function $y$ of class $C^2$ on $[a, b]$ that satisfies the equation and both conditions. The problem is homogeneous when $g = 0$ and $\gamma_1 = \gamma_2 = 0$. A nonlinear boundary value problem replaces the equation by $y'' = f(t, y, y')$.
:::

::: lean def:bvp-problem
:::

::: definition def:bvp-separated (Separated boundary conditions)
The conditions of a boundary value problem are **separated boundary conditions** when the first involves only the end $a$ and the second only the end $b$:
$$ \alpha_0 \, y(a) + \alpha_1 \, y'(a) = \gamma_a , \qquad \beta_0 \, y(b) + \beta_1 \, y'(b) = \gamma_b , $$ {#eq:bvp-separated}
with $(\alpha_0, \alpha_1) \ne (0, 0)$ and $(\beta_0, \beta_1) \ne (0, 0)$. They are Dirichlet conditions when $\alpha_1 = \beta_1 = 0$, which fix the values at the ends, and Neumann conditions when $\alpha_0 = \beta_0 = 0$, which fix the slopes.
:::

::: lean def:bvp-separated
:::

The other separated conditions, with both coefficients nonzero, are often called Robin conditions. In the rod, $u'(1) + h u(1) = 0$ with $h > 0$ says that the end gives heat to the air at a rate proportional to its temperature. The periodic conditions $y(a) = y(b)$ and $y'(a) = y'(b)$ are not separated, since each of them involves both ends. They describe a ring, where $a$ and $b$ are the same point.

The rod is the simplest case. Two more problems from mechanics have the same form. A beam that is loaded across its length bends to a curve $y$ with $E I \, y'''' = w(t)$, where $w$ is the load and $E I$ is the stiffness. This equation is of fourth order and needs two conditions at each end: a beam held flat in a wall has $y = y' = 0$ there, and a beam that rests on a support has $y = y'' = 0$. A cable that hangs between two posts has the shape $y$ with $y'' = k \sqrt{1 + y'^2}$, where $k$ is the weight per unit length divided by the horizontal tension. The heights of the two posts are the two conditions. This equation is nonlinear, and @exr:bvp-cable shows that a catenary $y = \frac1k \cosh\big( k(t - t_0) \big) + c$ solves it.

## One solution, none or many

For the equation @eq:bvp-linear with the two values $y(a)$ and $y'(a)$ given, @thm:lvar-global gives exactly one solution on all of $[a, b]$. For a boundary value problem this is not so.

::: example ex:bvp-three-cases (The same equation with different ends)
Let $y'' + y = 0$ on $[0, b]$ with $y(0) = 0$ and $y(b) = \beta$. The solutions of the equation are $y = c_1 \cos t + c_2 \sin t$, and $y(0) = 0$ gives $c_1 = 0$. The second condition is $c_2 \sin b = \beta$.

1. If $b$ is not a multiple of $\pi$, then $c_2 = \beta / \sin b$, and there is exactly one solution.
2. If $b = \pi$ and $\beta \ne 0$, the condition reads $0 = \beta$, and there is no solution.
3. If $b = \pi$ and $\beta = 0$, every $c_2$ works, and there are infinitely many solutions $c_2 \sin t$.
:::

The equation is the same in the three cases, and it has smooth coefficients. What changes is the interval and the data. For $b = \pi$ the homogeneous problem, with $\beta = 0$, has the nonzero solution $\sin t$, and that is what goes wrong. The next section proves that this is the only way a linear problem can fail.

The method of the example works for each linear problem. Let $y_1$, $y_2$ be a fundamental system of $L y = 0$ and let $y_p$ be one solution of $L y = g$. Every solution of $L y = g$ is $y = y_p + c_1 y_1 + c_2 y_2$, and the two conditions are two linear equations for $c_1$ and $c_2$. So a linear boundary value problem is a $2 \times 2$ linear system in disguise, and its solutions are those of the system.

::: check chk:bvp-problems
1. Solve $y'' = 0$ on $[0, 1]$ with $y(0) = 1$ and $y'(1) = 2$.
2. For which $b > 0$ does $y'' + 4y = 0$ with $y(0) = 0$ and $y(b) = 1$ have exactly one solution?
3. Are the conditions $y(0) = y(1)$ and $y'(0) = -y'(1)$ separated? Write them as two linear forms $B_1$, $B_2$.
:::
