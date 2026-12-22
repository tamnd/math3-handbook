---
title: A plucked string
---

## The equation

A string lies along the $x$-axis under the tension $\tau$ and has the mass $\rho$ per unit length. Let $u(x, t)$ be its displacement across the axis. The part to the right of $x$ pulls with the force $\tau$ in the direction of the string. For small slopes its component across the axis is nearly $\tau u_x$. A piece $[x, x + \ell]$ has the mass $\rho\ell$, and Newton's law gives
$$ \rho \ell \, u_{tt} \approx \tau u_x(x + \ell, t) - \tau u_x(x, t) . $$
Divide by $\ell$ and let $\ell \to 0$. The result is the wave equation in one dimension, as in @eq:pcl-wave:
$$ u_{tt} = c^2 u_{xx} , \qquad c = \sqrt{\tau / \rho} . $$ {#eq:pwv-string}
A force is an amount of $\mathrm{kg \, m / s^2}$, so $\tau/\rho$ has the unit $\mathrm{m^2/s^2}$, and $c$ is a speed.

The equation has two derivatives in $t$. So we give two functions at the start, the shape $g$ and the speed $h$:
$$ u(x, 0) = g(x) , \qquad u_t(x, 0) = h(x) . $$ {#eq:pwv-data}
A plucked string has $h = 0$. The hammer of a piano gives $g = 0$ and a speed $h$ near one point.

## Two factors

Let $u$ be of class $C^2$. The mixed derivatives $u_{xt}$ and $u_{tx}$ are equal, and so
$$ (\partial_t - c \, \partial_x)(\partial_t + c \, \partial_x) u = u_{tt} - c^2 u_{xx} . $$ {#eq:pwv-factors}
Each factor is a transport operator. The equation $v_t - cv_x = 0$ says that $v$ is constant on the lines $x + ct = \text{const}$, and $w_t + cw_x = 0$ says that $w$ is constant on the lines $x - ct = \text{const}$. Hence for all $F$ and $G$ of class $C^2$ on $\mathbb{R}$ the function
$$ u(x, t) = F(x + ct) + G(x - ct) $$ {#eq:pwv-two-waves}
solves @eq:pwv-string. The first wave runs to the left with the speed $c$ and the second one to the right, and neither changes its shape.

::: example ex:pwv-standing (A standing wave)
Two equal waves that run against each other can look as if nothing moved along the string. By the addition formula
$$ \sin k(x + ct) + \sin k(x - ct) = 2 \sin kx \cos kct . $$
The points with $\sin kx = 0$ stay at rest. All other points swing with the period $\frac{2\pi}{kc}$. For $k = \frac{\pi}{L}$ the points $0$ and $L$ stay at rest, and this is a motion of a string of length $L$ with fixed ends. Its period is $\frac{2L}{c}$.

The lowest tone of the A string of a guitar has the frequency $110 \, \mathrm{Hz}$, and the string is $0.65 \, \mathrm{m}$ long. So $c = 2 \cdot 0.65 \cdot 110 = 143$ meters per second.
:::

## The speed one

In $n$ dimensions the wave equation is $u_{tt} = c^2 \Delta u$. We can choose the unit of time so that $c = 1$. Put $s = ct$ and $v(x, s) = u\big( x, \frac sc \big)$. Then $v_s = \frac1c u_t$ and $v_{ss} = \frac{1}{c^2} u_{tt}$, so
$$ v_{ss} = \Delta v , \qquad v(x, 0) = g(x) , \qquad v_s(x, 0) = \tfrac1c h(x) . $$ {#eq:pwv-scale}
Conversely, each solution $v$ of @eq:pwv-scale gives the solution $u(x, t) = v(x, ct)$ of the equation with the speed $c$. So a formula for the speed $1$ gives the formula for the speed $c$: replace $t$ by $ct$ and $h$ by $\frac hc$. In dimension $1$ we keep $c$. In the proofs for $\mathbb{R}^2$ and $\mathbb{R}^3$ we take $c = 1$.

::: check chk:pwv-opening
1. The tension of a string is made four times as large. What happens to the speed $c$, and what to the period of the standing wave in @ex:pwv-standing?
2. Which of the functions $(x - ct)^3$, $x^2 + c^2t^2$, $\sin x \sin t$ solve @eq:pwv-string for every $c > 0$?
3. In $\mathbb{R}^3$ the function $v = s$ solves $v_{ss} = \Delta v$ with $v = 0$ and $v_s = 1$ at $s = 0$. Which solution of the equation with the speed $c$ does it give, and what is $h$?
:::
