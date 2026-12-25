---
title: Consistency
---

A one-step method is consistent if its increment function tends to $f$ as $h \to 0$ (@def:osm-consistent). For a multistep method the same idea becomes two conditions on the characteristic polynomials.

## Two conditions on the coefficients

We call the method @eq:lmm-method a [[consistent-method|consistent method]] if
$$ \rho(1) = 0 \qquad \text{and} \qquad \rho'(1) = \sigma(1) . $$ {#eq:lmm-consistent}
The first condition says that the constant solutions of $y' = 0$ satisfy the method with $f = 0$: put $y_{n + j} = c$ into @eq:lmm-method, and the left side is $c \rho(1)$. The second says that the solution $y = t$ of $y' = 1$ satisfies it too: with $y_{n + j} = t_n + jh$ and $f_{n + j} = 1$, the left side is $t_n \rho(1) + h \rho'(1)$ and the right side is $h \sigma(1)$. For $k = 1$ and $\rho(\zeta) = \zeta - 1$, the condition $\sigma(1) = 1$ says $\beta_0 + \beta_1 = 1$, and the increment function of the one-step method $y_{n + 1} = y_n + h (\beta_0 f_n + \beta_1 f_{n + 1})$ tends to $(\beta_0 + \beta_1) f$. So the two notions agree.

::: proposition prop:lmm-consistency (Consistency) {lean="none: this library has only the condition `C_0 = C_1 = 0` for the two polynomials, not the order or the bound of the local error"}
1. The method @eq:lmm-method is consistent if and only if $C_0 = C_1 = 0$, and if and only if it has order at least 1.
2. Let the method be consistent, and let the solution $y$ of @eq:osm-ivp be in $C^{1}[t_0, T]$. Let $\omega(\delta)$ be the largest value of $\lvert y'(s) - y'(t) \rvert$ for $s, t \in [t_0, T]$ with $\lvert s - t \rvert \le \delta$. Then
$$ \lvert \tau_{n + k} \rvert \le c \, h \, \omega(kh) , \qquad c = \sum_{j = 0}^{k} \big( j \lvert \alpha_j \rvert + \lvert \beta_j \rvert \big) , $$ {#eq:lmm-tau-small}
for all $n$ with $t_{n + k} \le T$, and $\omega(kh) \to 0$ as $h \to 0$.
:::

::: proof
By @eq:lmm-constants, $C_0 = \sum_j \alpha_j = \rho(1)$ and $C_1 = \sum_j j \alpha_j - \sum_j \beta_j = \rho'(1) - \sigma(1)$. So part 1 is @thm:lmm-order-conditions with $p = 1$. For part 2, write $t = t_n$ and
$$ y(t + jh) = y(t) + jh \, y'(t) + \int_0^{jh} \big( y'(t + s) - y'(t) \big) \, ds , \qquad y'(t + jh) = y'(t) + r_j , $$
where the integral has the size at most $jh \, \omega(kh)$ and $\lvert r_j \rvert \le \omega(kh)$. Put this into @eq:lmm-operator. The terms with $y(t)$ and $h y'(t)$ have the factors $C_0 = 0$ and $C_1 = 0$, and what is left is at most $\sum_j (j \lvert \alpha_j \rvert h + \lvert \beta_j \rvert h) \, \omega(kh)$. Finally $y'$ is continuous on the closed interval, so it is [[uniform-continuity|uniformly continuous]], and $\omega(\delta) \to 0$ as $\delta \to 0$.
:::

Part 2 asks only for $y \in C^{1}$, and this holds whenever $f$ is continuous. It is the form we use in the proof of convergence: the local errors are $o(h)$, so their sum over $(T - t_0)/h$ steps tends to 0.

## A method that solves the wrong equation

A method with $\rho(1) = 0$ but $\rho'(1) \ne \sigma(1)$ can converge, but to the wrong function. Take
$$ y_{n + 2} - y_n = h f_{n + 1} , \qquad \rho(\zeta) = \zeta^{2} - 1 , \quad \sigma(\zeta) = \zeta . $$
Here $\rho'(1) = 2$ and $\sigma(1) = 1$. Divide by 2: $y_{n + 2} - y_n = 2h \cdot \frac{1}{2} f_{n + 1}$. This is the explicit midpoint rule for the equation $y' = \frac{1}{2} f(t, y)$. The midpoint rule converges, so on $y' = y$, $y(0) = 1$ this method gives values close to $e^{t/2}$, not $e^{t}$. In @sec:lmm-equivalence we show in general that a convergent method must satisfy $\rho'(1) = \sigma(1)$.

## Consistency is not enough

The method of @fig:lmm-opening has order 3, so it is consistent, and yet it fails. Its first characteristic polynomial $\rho(\zeta) = (\zeta - 1)(\zeta + 5)$ has the root 1, as consistency demands, and a second root $-5$. @fig:lmm-roots shows the roots of $\rho$ for four methods with two steps. The other three methods converge, and their second root lies in the closed unit disc.

::: figure fig:lmm-roots {fig=c1-lmm-roots width=0.85}
The roots of the first characteristic polynomial $\rho$ with the unit circle, for four consistent 2-step methods. (a) AB2, roots $0$ and $1$; (b) BDF2, roots $\frac{1}{3}$ and $1$; (c) Milne-Simpson, roots $-1$ and $1$, both on the circle; (d) the method of @fig:lmm-opening, roots $1$ and $-5$ (accent), far outside.
:::

The root 1 belongs to the solution: it carries the approximation of $y$. The other roots belong to the recursion only, and they are called [parasitic roots]{.idx}. The next section shows how a root of $\rho$ turns into a solution of the method, and why a root outside the disc is fatal.

::: check chk:lmm-consistency
1. Check the conditions @eq:lmm-consistent for AB3, BDF2 and the Milne-Simpson method.
2. Is $y_{n + 2} - y_{n + 1} = h (2 f_{n + 1} - f_n)$ consistent? What is its order?
3. Find $\beta_0$ so that $y_{n + 2} - y_n = h (f_{n + 2} + \beta_0 f_n)$ is consistent.
:::
