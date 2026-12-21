---
title: Sturm-Liouville problems
---

A string under the tension $T$ with the density $\rho(t)$ per unit length moves by the wave equation $\rho \, u_{\tau\tau} = T u_{tt}$, where $\tau$ is the time and $t$ the position. A mode is a motion $u = y(t) \cos(\omega \tau)$ that keeps its shape. It gives $-T y'' = \omega^2 \rho \, y$, so $y$ solves $-y'' = \lambda w y$ with $w = \rho / T$ and $\lambda = \omega^2$. A rod with the conductivity $k(t)$ and the heat capacity $c(t)$ per unit length gives in the same way $-(k y')' = \lambda c \, y$ for the modes of its temperature. Both are cases of one equation.

## The equation and the conditions

::: definition def:strm-problem (Sturm-Liouville problem)
Let $p$, $q$ and $w$ be real functions on $[a, b]$. A **Sturm-Liouville problem** is the eigenvalue problem
$$ -(p y')' + q y = \lambda w y \quad \text{on } [a, b] , $$ {#eq:strm-equation}
$$ \cos\alpha \; y(a) - \sin\alpha \; p(a) y'(a) = 0 , \qquad \cos\beta \; y(b) - \sin\beta \; p(b) y'(b) = 0 , $$ {#eq:strm-conditions}
with $0 \le \alpha < \pi$ and $0 < \beta \le \pi$. A number $\lambda$ is an eigenvalue when the problem has a solution $y \ne 0$, an eigenfunction for $\lambda$.
:::

::: lean def:strm-problem
:::

We write $L y = -(p y')' + q y$, so the equation is $L y = \lambda w y$. The function $p$ is the stiffness, $q$ a restoring force and $w$ the weight, the density of the string. For $p = w = 1$, $q = 0$ and $L y = -y''$ this is the problem of @def:bvp-eigenvalue. The conditions @eq:strm-conditions are the separated conditions @eq:bvp-separated with $\gamma_a = \gamma_b = 0$, written with one angle at each end. The vector of the coefficients of a separated condition is not zero, so it is a multiple of $(\cos\alpha, -\sin\alpha)$ for exactly one $\alpha$ in $[0, \pi)$. For the end $b$ we take the angle $\beta$ in $(0, \pi]$, for a reason that @sec:strm-oscillation explains. The Dirichlet condition $y(a) = 0$ is $\alpha = 0$, and $y(b) = 0$ is $\beta = \pi$. The Neumann conditions $y'(a) = 0$ and $y'(b) = 0$ are $\alpha = \beta = \frac{\pi}{2}$. The condition $p(b) y'(b) + c \, y(b) = 0$ with $c > 0$ has $\cot\beta = -c$, so $\beta$ lies in $(\frac{\pi}{2}, \pi)$.

::: definition def:strm-regular (Regular problem)
A Sturm-Liouville problem is a **regular Sturm-Liouville problem** when $[a, b]$ is a bounded closed interval, $p$ is of class $C^1$ with $p > 0$ on $[a, b]$, and $q$ and $w$ are continuous with $w > 0$ on $[a, b]$. Otherwise it is singular.
:::

::: lean def:strm-regular
:::

A regular problem has no singular points. In the form $y'' + \frac{p'}{p} y' + \frac{\lambda w - q}{p} y = 0$ the coefficients are continuous on $[a, b]$, so by @thm:lvar-global each initial value problem has exactly one solution on all of $[a, b]$, of class $C^2$. In the rest of the chapter every problem is regular, unless it is called singular.

## Every equation has this form

The equation $y'' + P_1 y' + P_0 y + \lambda R y = 0$ with continuous coefficients takes the form @eq:strm-equation after multiplication by $p = \exp \int P_1 \, dt$. Since $p' = P_1 p$,
$$ p y'' + P_1 p \, y' = (p y')' , $$
and the equation becomes $(p y')' + p P_0 \, y + \lambda p R \, y = 0$. So $q = -p P_0$ and $w = p R$. The factor $p$ is the integrating factor of Chapter 7 that brought an equation into the self-adjoint form @eq:bvp-self-adjoint. The problem is regular when $R > 0$ on $[a, b]$.

Two equations of Chapter 6 show singular problems. Bessel's equation $x^2 y'' + x y' + (\lambda x^2 - \nu^2) y = 0$, divided by $x$, is
$$ (x y')' - \frac{\nu^2}{x} y + \lambda x y = 0 , $$
with $p = x$, $q = \nu^2 / x$ and $w = x$. On an interval $[c, d]$ with $0 < c$ it is regular. On $[0, 1]$ it is singular, since $p(0) = 0$ and $q$ is not bounded. Legendre's equation $\big( (1 - x^2) y' \big)' + \lambda y = 0$ on $[-1, 1]$ has $p = 1 - x^2$, which vanishes at both ends. Such problems need conditions of another kind. @sec:frob-legendre found that only the Legendre polynomials stay bounded at both ends, so the bounded eigenfunctions are $P_n$ with the eigenvalues $\lambda = n(n + 1)$. @exr:strm-forms brings three more equations of this kind into the form @eq:strm-equation.

## A string with variable density

::: example ex:strm-euler (A string heavier at one end)
Let $w(t) = 1/(1 + t)^2$ on $[0, 1]$, with $y(0) = y(1) = 0$. The equation $-y'' = \lambda w y$ is $(1 + t)^2 y'' + \lambda y = 0$, an Euler equation in $s = 1 + t$, as in Chapter 5. The trial $y = s^r$ gives $r(r - 1) + \lambda = 0$, so $r = \frac12 \pm \sqrt{\frac14 - \lambda}$.

For $\lambda < \frac14$ the solutions are $c_1 s^{r_1} + c_2 s^{r_2}$ with two real exponents $r_1 \ne r_2$. The conditions at $s = 1$ and $s = 2$ give $c_1 + c_2 = 0$ and $c_1 (2^{r_1} - 2^{r_2}) = 0$, so $y = 0$. For $\lambda = \frac14$ the solutions are $\sqrt{s} \, (c_1 + c_2 \ln s)$, and again only $y = 0$ meets both conditions. For $\lambda > \frac14$ let $\mu = \sqrt{\lambda - \frac14}$. The solutions are $\sqrt{s} \, \big( c_1 \cos(\mu \ln s) + c_2 \sin(\mu \ln s) \big)$, and $y(0) = 0$ gives $c_1 = 0$. Then $y(1) = c_2 \sqrt{2} \sin(\mu \ln 2) = 0$ needs $\mu \ln 2 = k\pi$. So the eigenvalues and eigenfunctions are
$$ \lambda_k = \frac14 + \Big( \frac{k\pi}{\ln 2} \Big)^2 , \qquad y_k(t) = \sqrt{1 + t} \, \sin\Big( \frac{k\pi \ln(1 + t)}{\ln 2} \Big) , \qquad k \ge 1 . $$ {#eq:strm-euler}
The first four eigenvalues are $20.79$, $82.42$, $185.13$ and $328.93$. The zeros of $y_k$ inside $(0, 1)$ are the points with $\ln(1 + t) = \frac{j}{k} \ln 2$, that is $t = 2^{j/k} - 1$ for $j = 1, \dots, k - 1$.
:::

@fig:strm-opening shows the four modes. The density falls from $1$ at the left end to $\frac14$ at the right end, and the modes have their zeros to the left of the zeros $\frac{j}{k}$ of $\sin k\pi t$. The eigenvalues lie between those of the uniform strings with the densities $1$ and $\frac14$: $k^2 \pi^2 < \lambda_k < 4 k^2 \pi^2$. @sec:strm-rayleigh explains why bounds of this kind hold for every density between $\frac14$ and $1$.

The example has three features that the chapter proves in general. The eigenvalues are real and form an increasing sequence that tends to infinity. The $k$-th eigenfunction has $k - 1$ zeros inside the interval. And $\lambda_k$ grows like $k^2$: here $\lambda_k / k^2 \to \pi^2 / (\ln 2)^2$, where $\ln 2 = \int_0^1 \sqrt{w / p} \, dt$.

::: check chk:strm-problems
1. Write $y'' + 2 y' + \lambda y = 0$ in Sturm-Liouville form.
2. Find the angles $\alpha$ and $\beta$ for the conditions $y'(a) = 0$ and $y(b) = 0$.
3. Is the problem $-(t y')' = \lambda y$ on $[0, 1]$ regular? On $[1, 2]$?
:::
