---
title: Second order equations
---

Equations of second order $y'' + p(t) y' + q(t) y = 0$ are the most common linear equations with variable coefficients. There is no general method to solve them. This section gives two tools that do work: a second solution from a first one, and the equations of Euler and Cauchy, which a change of the variable turns into equations with constant coefficients.

## Reduction of order

If one solution $y_1$ is known, Abel's formula gives the Wronskian of $y_1$ and any second solution $y_2$ up to a constant. Where $y_1 \ne 0$ this Wronskian is $W = y_1 y_2' - y_1' y_2 = y_1^2 (y_2 / y_1)'$, a first order equation for the quotient $y_2/y_1$.

::: proposition prop:lvar-reduction (Reduction of order)
Let $y_1$ solve $y'' + p y' + q y = 0$ and have no zero on the interval $I \subset J$. Fix $t_0 \in I$ and let $w(t) = \exp\big(-\int_{t_0}^t p\big)$. Then
$$ y_2(t) = y_1(t) \int_{t_0}^t \frac{w(s)}{y_1(s)^2} \, ds $$ {#eq:lvar-reduction}
is a solution on $I$ with $W(y_1, y_2) = w$, so $y_1$, $y_2$ is a fundamental system on $I$.
:::

::: proof
Let $v(t) = \int_{t_0}^t w/y_1^2$, so $y_2 = y_1 v$ and $v' = w/y_1^2$. Since $w' = -pw$,
$$ v'' = -\frac{p w}{y_1^2} - \frac{2 y_1' w}{y_1^3} = -\Big( p + \frac{2 y_1'}{y_1} \Big) v' . $$
From $y_2' = y_1' v + y_1 v'$ and $y_2'' = y_1'' v + 2 y_1' v' + y_1 v''$,
$$ y_2'' + p y_2' + q y_2 = v \, (y_1'' + p y_1' + q y_1) + y_1 v'' + (2 y_1' + p y_1) v' = 0 . $$
The Wronskian is $y_1 y_2' - y_1' y_2 = y_1^2 v' = w$, which has no zero.
:::

We call this way of finding $y_2$ from $y_1$ **reduction of order**. The name comes from another form of the method: the substitution $y = y_1 v$ gives an equation for $v$ without the term $v$, that is, an equation of first order for $v'$. The result is the same.

::: example ex:lvar-legendre-q (The second solution of Legendre's equation)
For $(1 - t^2) y'' - 2t y' + 2y = 0$ on $(0, 1)$ we know $y_1 = t$. Here $p = -2t/(1 - t^2)$, so $\int p = \ln(1 - t^2)$ and $w = 1/(1 - t^2)$ up to a constant factor. Then
$$ v' = \frac{1}{t^2 (1 - t^2)} = \frac{1}{t^2} + \frac{1}{1 - t^2} , \qquad v = -\frac1t + \frac12 \ln \frac{1 + t}{1 - t} , $$
and $y_2 = t v = \frac{t}{2} \ln \frac{1 + t}{1 - t} - 1$. This is $Q_1$ of @ex:lvar-legendre. The formula came from the interval $(0, 1)$, where $y_1 \ne 0$, but $Q_1$ solves the equation on all of $(-1, 1)$.
:::

The integral in @eq:lvar-reduction can often be found in closed form, as here, but not always. In any case the method shows that the second solution has the same type of behaviour as $\int w/y_1^2$. Where $y_1$ decays fast, $y_2$ grows.

## The Euler-Cauchy equation

An equation of the form
$$ t^2 y'' + a t y' + b y = 0 , \qquad t > 0 , $$ {#eq:lvar-euler-cauchy}
with real constants $a$ and $b$ is an **Euler-Cauchy equation**. Each term keeps its form under the scaling $t \mapsto ct$, since $t^k \frac{d^k}{dt^k}$ does not change. This suggests a power $y = t^r$. It gives $t^r \big( r(r - 1) + a r + b \big)$, so $t^r$ is a solution exactly when
$$ r(r - 1) + a r + b = 0 . $$ {#eq:lvar-indicial}

::: proposition prop:lvar-euler-cauchy (Solutions of the Euler-Cauchy equation) {lean="none: the proof needs the solutions for a double root and for complex roots of the characteristic equation, and their linear independence, which this library has not stated yet"}
Let $r_1$, $r_2$ be the roots of @eq:lvar-indicial. A fundamental system of @eq:lvar-euler-cauchy on $(0, \infty)$ is

1. $t^{r_1}$, $t^{r_2}$ if $r_1 \ne r_2$ are real;
2. $t^{r}$, $t^{r} \ln t$ if $r_1 = r_2 = r$;
3. $t^{\alpha} \cos(\beta \ln t)$, $t^{\alpha} \sin(\beta \ln t)$ if $r_{1,2} = \alpha \pm i\beta$ with $\beta \ne 0$.
:::

::: proof
Put $t = e^s$ and $u(s) = y(e^s)$. Then $u'(s) = t y'(t)$ and $u''(s) = t^2 y''(t) + t y'(t)$, so $t^2 y'' = u'' - u'$ and @eq:lvar-euler-cauchy becomes
$$ u'' + (a - 1) u' + b u = 0 . $$
Its characteristic polynomial $\lambda^2 + (a - 1)\lambda + b$ is the polynomial of @eq:lvar-indicial. By @thm:lsys-order-n-basis a fundamental system is $e^{r_1 s}, e^{r_2 s}$, or $e^{rs}, s e^{rs}$, or $e^{\alpha s}\cos \beta s, e^{\alpha s} \sin \beta s$ in the three cases. With $s = \ln t$ these are the functions of the list. The map $u \mapsto y = u \circ \ln$ is a linear bijection between the solution spaces, so independent functions stay independent.
:::

On $(-\infty, 0)$ the same holds with $|t|$ in place of $t$. At $t = 0$ the leading coefficient $t^2$ vanishes, and the solutions show what can happen at such a point. They can be smooth there, as $t$ and $t^2$ for $t^2 y'' - 2ty' + 2y = 0$. They can tend to infinity, as $t^{-1}$. Or they can oscillate infinitely often, as in the third case. Chapter 6 shows that near a regular singular point every equation looks like an Euler-Cauchy equation.

::: example ex:lvar-euler-double (A double root)
For $t^2 y'' - t y' + y = 0$, @eq:lvar-indicial is $r^2 - 2r + 1 = 0$ with the double root $1$. The solutions are $c_1 t + c_2 t \ln t$. Reduction of order from $y_1 = t$ gives the same: $p = -1/t$, $w = t$, $v' = t / t^2 = 1/t$ and $y_2 = t \ln t$.
:::

For $t^2 y'' + t y' + y = 0$ the roots are $\pm i$, and the solutions $\cos(\ln t)$ and $\sin(\ln t)$ oscillate in $\ln t$ with the period $2\pi$. @fig:lvar-euler-cauchy shows them against $t$ and against $\ln t$.

::: figure fig:lvar-euler-cauchy {fig=n4-lvar-euler-cauchy width=0.95}
The solutions $\cos(\ln t)$ (solid) and $\sin(\ln t)$ (dashed) of $t^2 y'' + t y' + y = 0$. Left: against $t \in (0, 1.5]$; the zeros pile up at $t = 0$, at the points $e^{-k\pi}$ and $e^{-k\pi - \pi/2}$. Right: the same functions against $\ln t \in [-12, 0.5]$, where they become $\cos s$ and $\sin s$. In both panels the zeros of the two functions alternate.
:::

## The zeros of two solutions alternate

The figure shows a general fact. Let $y_1$, $y_2$ be a fundamental system of $y'' + p y' + q y = 0$ on $J$. Then between two consecutive zeros of $y_1$ in $J$ there is exactly one zero of $y_2$. We say that the zeros of $y_1$ and $y_2$ interlace. Chapter 8 proves this with Sturm's theorems, which also compare the zeros of solutions of two different equations. For the functions $\cos$ and $\sin$ it is the familiar fact that their zeros alternate. For $\mathrm{Ai}$ and $\mathrm{Bi}$ in @fig:lvar-basis, the zeros on the negative axis alternate in the same way.

::: check chk:lvar-second-order
1. Find a fundamental system of $t^2 y'' + 3t y' + y = 0$ on $(0, \infty)$ from @prop:lvar-euler-cauchy.
2. One solution of $y'' - 2y' + y = 0$ is $e^t$. Find a second one by reduction of order.
3. Which Euler-Cauchy equations have the solutions $t^2$ and $t^3$?
:::
