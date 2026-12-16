---
title: Variation of constants
---

Chapter 2 solved $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ with a constant matrix by the formula of variation of constants (@thm:lsys-variation-constants). The proof there used $e^{tA}$, but only through the fact that it is a fundamental matrix. With the principal matrix solution in place of the exponential, the same idea works for a variable matrix.

## The general formula

::: theorem thm:lvar-variation (Variation of constants)
Let $\Phi$ be the principal matrix solution of @eq:lvar-homogeneous. The solution of @eq:lvar-system with $\mathbf{x}(t_0) = \boldsymbol{\xi}$ is
$$ \mathbf{x}(t) = \Phi(t, t_0) \boldsymbol{\xi} + \int_{t_0}^t \Phi(t, s) \mathbf{b}(s) \, ds , \qquad t \in J . $$ {#eq:lvar-variation}
:::

::: proof
Let $X$ be a fundamental matrix, and look for a solution of the form $\mathbf{x}(t) = X(t) \mathbf{c}(t)$ with a differentiable $\mathbf{c}$. The product rule gives
$$ \mathbf{x}' = X' \mathbf{c} + X \mathbf{c}' = A(t) \mathbf{x} + X(t) \mathbf{c}'(t) , $$
so $\mathbf{x}$ solves @eq:lvar-system exactly when $X(t) \mathbf{c}'(t) = \mathbf{b}(t)$, that is, $\mathbf{c}' = X^{-1} \mathbf{b}$. The value $\mathbf{x}(t_0) = \boldsymbol{\xi}$ means $\mathbf{c}(t_0) = X(t_0)^{-1} \boldsymbol{\xi}$. The function $X^{-1}\mathbf{b}$ is continuous, since the entries of $X^{-1}$ are quotients of polynomials in the entries of $X$ by $\det X \ne 0$. So
$$ \mathbf{c}(t) = X(t_0)^{-1} \boldsymbol{\xi} + \int_{t_0}^t X(s)^{-1} \mathbf{b}(s) \, ds , $$
and $\mathbf{x}(t) = X(t) X(t_0)^{-1} \boldsymbol{\xi} + \int_{t_0}^t X(t) X(s)^{-1} \mathbf{b}(s) \, ds$ is a solution with $\mathbf{x}(t_0) = \boldsymbol{\xi}$. By @prop:lvar-principal, $X(t) X(s)^{-1} = \Phi(t, s)$, which gives @eq:lvar-variation. By @thm:lvar-global it is the only solution.
:::

The formula has two parts. The first, $\Phi(t, t_0) \boldsymbol{\xi}$, is the solution of the homogeneous system with the same initial value. The second is the solution with the initial value $\mathbf{0}$, and it is linear in $\mathbf{b}$. So the solutions of @eq:lvar-system are the solutions of the homogeneous system plus one particular solution, as for linear equations of every kind.

The integral has a physical reading. Over a short time $[s, s + \Delta s]$ the forcing $\mathbf{b}$ adds about $\mathbf{b}(s) \Delta s$ to the state, as an impulse. After that the homogeneous system carries this addition to $\Phi(t, s) \mathbf{b}(s) \Delta s$ at the time $t$. The solution is the sum of the responses to all these impulses. @fig:lvar-variation shows this sum for $y'' + y = 1$.

::: figure fig:lvar-variation {fig=n4-lvar-variation width=0.75}
The forcing $g = 1$ of $y'' + y = g$ on $[0, 3]$, cut into six impulses of size $0.5$ at the times $s = 0.25, 0.75, \dots, 2.75$. Each thin curve is the response $0.5 \sin(t - s)$ for $t \ge s$, which is $G(t, s)$ times the impulse. Their sum (dashed) is close to the solution $1 - \cos t$ with $y(0) = y'(0) = 0$ (solid). At $t = 3$ the sum is $2.011$ and the solution $1.990$.
:::

## Equations of second order

For the equation
$$ y'' + p(t) y' + q(t) y = g(t) $$ {#eq:lvar-second-forced}
with continuous $p$, $q$, $g$ on $J$, let $y_1$, $y_2$ be a fundamental system of the homogeneous equation, with the Wronskian $W = y_1 y_2' - y_1' y_2$. The fundamental matrix of the companion system and its inverse are
$$ X = \begin{bmatrix} y_1 & y_2 \\ y_1' & y_2' \end{bmatrix} , \qquad X^{-1} = \frac{1}{W} \begin{bmatrix} y_2' & -y_2 \\ -y_1' & y_1 \end{bmatrix} , $$
and with $\mathbf{b} = (0, g)$ the equation $\mathbf{c}' = X^{-1}\mathbf{b}$ reads
$$ c_1' = -\frac{y_2 \, g}{W} , \qquad c_2' = \frac{y_1 \, g}{W} . $$ {#eq:lvar-c-prime}
The first coordinate of $\mathbf{x} = X\mathbf{c}$ is $y = c_1 y_1 + c_2 y_2$: we replace the constants of the general solution $c_1 y_1 + c_2 y_2$ by functions, which explains the name. With $\mathbf{c}(t_0) = \mathbf{0}$ we get the solution with $y(t_0) = y'(t_0) = 0$:
$$ y_p(t) = \int_{t_0}^t G(t, s) \, g(s) \, ds , \qquad G(t, s) = \frac{y_1(s) y_2(t) - y_1(t) y_2(s)}{W(s)} . $$ {#eq:lvar-green}
For fixed $s$, the function $t \mapsto G(t, s)$ solves the homogeneous equation, with $G(s, s) = 0$ and $\partial_t G(s, s) = 1$. It is the response to a unit impulse at the time $s$. It does not depend on the choice of $y_1$, $y_2$, since it is the first entry of $\Phi(t, s)\mathbf{e}_2$. For $y'' + y = g$ with $y_1 = \cos$, $y_2 = \sin$ and $W = 1$ it is $G(t, s) = \sin(t - s)$, the kernel of @fig:lvar-variation.

::: example ex:lvar-variation-euler (A forced equation with variable coefficients)
On $J = (0, \infty)$ consider
$$ y'' - \frac{2}{t} y' + \frac{2}{t^2} y = t . $$
The functions $y_1 = t$ and $y_2 = t^2$ solve the homogeneous equation: for $t^2$ we get $2 - 4 + 2 = 0$. Their Wronskian is $t \cdot 2t - 1 \cdot t^2 = t^2$, in agreement with Abel's formula, since $\exp(-\int -2/t) = t^2$. So
$$ G(t, s) = \frac{s t^2 - t s^2}{s^2} = \frac{t^2}{s} - t , $$
and the solution with $y(1) = y'(1) = 0$ is
$$ y(t) = \int_1^t \Big( \frac{t^2}{s} - t \Big) s \, ds = t^2 (t - 1) - \frac{t (t^2 - 1)}{2} = \frac{t^3}{2} - t^2 + \frac{t}{2} . $$
A check: $y'' - \frac2t y' + \frac{2}{t^2} y = (3t - 2) - (3t - 4 + \frac1t) + (t - 2 + \frac1t) = t$.
:::

For an equation of order $n$ the same computation works with the last column of the inverse of the matrix in @eq:lvar-wronskian-scalar. By Cramer's rule its entries are quotients of Wronskians of $n - 1$ of the functions by $W$.

::: check chk:lvar-variation
1. Use @eq:lvar-green to solve $y'' = g(t)$ with $y(0) = y'(0) = 0$, and compare with integrating twice.
2. Show that $G(t, s)$ in @eq:lvar-green does not change if $y_1$, $y_2$ are replaced by $y_1 + y_2$, $y_2$.
3. Find the solution of $y'' - y = g$ with $y(0) = y'(0) = 0$ as an integral.
:::
