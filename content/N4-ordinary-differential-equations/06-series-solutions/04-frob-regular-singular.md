---
title: Regular singular points
---

At a singular point the solutions need not be analytic. The Euler-Cauchy equation $t^2 y'' + a t y' + b y = 0$ of @prop:lvar-euler-cauchy shows what can happen at $t = 0$: solutions $t^r$ with a real or complex power $r$, and solutions $t^r \ln t$. This section singles out the singular points where the equation is close to an Euler-Cauchy equation, and finds the possible powers.

## Regular and irregular singular points

Multiply @eq:frob-second-order by $t^2$. If $t p(t)$ and $t^2 q(t)$ are analytic at $0$, we may write the equation as
$$ t^2 y'' + t \, \tilde p(t) \, y' + \tilde q(t) \, y = 0 , \qquad \tilde p(t) = \sum_m \tilde p_m t^m , \quad \tilde q(t) = \sum_m \tilde q_m t^m , $$ {#eq:frob-regular-form}
with analytic $\tilde p = t p$ and $\tilde q = t^2 q$. For constant $\tilde p$ and $\tilde q$ this is the Euler-Cauchy equation. In general it is an Euler-Cauchy equation plus terms that are smaller by a factor $t$ near $0$.

::: definition def:frob-regular-singular (Regular and irregular singular points)
A singular point $t_0$ of $y'' + p(t) y' + q(t) y = 0$ is a **regular singular point** if $(t - t_0) p(t)$ and $(t - t_0)^2 q(t)$ are analytic at $t_0$. A singular point that is not regular is an **irregular singular point**.
:::

::: lean def:frob-regular-singular
:::

For a regular singular point at $t_0 \ne 0$ we shift the variable to $s = t - t_0$ and use @eq:frob-regular-form in $s$. In what follows the point is $0$, and we drop the tildes: from now on $p$ and $q$ denote the analytic coefficients of @eq:frob-regular-form,
$$ t^2 y'' + t \, p(t) \, y' + q(t) \, y = 0 . $$ {#eq:frob-regular}

::: example ex:frob-singular-kinds (Three singular points)
1. The equation $t^2 y'' + t y' + (t^2 - \nu^2) y = 0$ has the form @eq:frob-regular with $p = 1$ and $q = t^2 - \nu^2$. So $0$ is a regular singular point.
2. Legendre's equation @eq:frob-legendre at $t_0 = 1$: divided by $1 - t^2$, its coefficients are $-2t/(1 - t^2)$ and $\lambda/(1 - t^2)$. Then $(t - 1) \cdot \frac{-2t}{1 - t^2} = \frac{2t}{1 + t}$ and $(t - 1)^2 \cdot \frac{\lambda}{1 - t^2} = -\frac{\lambda (t - 1)}{1 + t}$ are analytic at $1$, and $1$ is a regular singular point. By symmetry so is $-1$.
3. The equation $t^2 y'' + (3t - 1) y' + y = 0$ has $t p(t) = (3t - 1)/t$, which is not analytic at $0$. The point $0$ is an irregular singular point.
:::

At an irregular singular point a series can fail completely. For the third equation try $y = \sum_k a_k t^k$. The coefficient of $t^k$ is $k(k - 1) a_k + 3k a_k - (k + 1) a_{k+1} + a_k$, so $(k + 1) a_{k+1} = (k + 1)^2 a_k$ and $a_k = k! \, a_0$. The series $\sum_k k! \, t^k$ satisfies the equation term by term, but it converges only at $t = 0$. Such divergent series still carry information about the solutions near the singular point, and N23 treats them as asymptotic expansions.

## The indicial equation

For @eq:frob-regular we try a power times a series,
$$ y = t^r \sum_{k \ge 0} a_k t^k , \qquad a_0 \ne 0 , \quad t > 0 . $$ {#eq:frob-ansatz}
The term $a_k t^{r+k}$ contributes $(r + k)(r + k - 1) a_k t^{r+k}$ to $t^2 y''$ and $(r + k) a_k t^{r+k}$ to $t y'$. Multiply by the series of $p$ and $q$ and collect the coefficient of $t^{r+k}$. With
$$ F(r) = r(r - 1) + p_0 r + q_0 $$ {#eq:frob-indicial}
the result is
$$ F(r + k) \, a_k + \sum_{j=0}^{k-1} \big( (r + j) \, p_{k-j} + q_{k-j} \big) a_j = 0 , \qquad k \ge 0 . $$ {#eq:frob-frobenius-recurrence}
For $k = 0$ the sum is empty, and since $a_0 \ne 0$ we need $F(r) = 0$.

::: definition def:frob-indicial (Indicial equation)
The quadratic equation $F(r) = r(r - 1) + p_0 r + q_0 = 0$ with $p_0 = p(0)$ and $q_0 = q(0)$ is the **indicial equation** of @eq:frob-regular at $0$. Its roots are the exponents at $0$.
:::

::: lean def:frob-indicial
:::

The indicial equation of @eq:frob-regular is the equation @eq:lvar-indicial of the Euler-Cauchy equation $t^2 y'' + p_0 t y' + q_0 y = 0$, in which the coefficients are frozen at their values at $0$. So the exponents give the powers of the Euler-Cauchy equation that @eq:frob-regular resembles near $0$. The sum of the roots is $1 - p_0$, and their product is $q_0$.

For a root $r$ the relation @eq:frob-frobenius-recurrence determines $a_k$ from $a_0, \dots, a_{k-1}$ as long as $F(r + k) \ne 0$. It fails if $r + k$ is the other root for some $k \ge 1$, that is, if the two roots differ by a positive integer. This leads to three cases for the roots $r_1$ and $r_2$, with $r_1 \ge r_2$ when they are real:

1. $r_1 - r_2$ is not an integer. Both roots give a series.
2. $r_1 = r_2$. There is only one root, and the second solution must have another form.
3. $r_1 - r_2 = N$ is a positive integer. The root $r_1$ gives a series. For $r_2$ the step $k = N$ has $F(r_2 + N) = 0$, and the recurrence can be solved for $a_N$ only if the sum in it vanishes.

@fig:frob-indicial shows the three cases for the equation of @ex:frob-singular-kinds, where $F(r) = r^2 - \nu^2$.

::: figure fig:frob-indicial {fig=n4-frob-indicial width=1.0}
The indicial polynomial $F(r) = r^2 - \nu^2$ of $t^2 y'' + t y' + (t^2 - \nu^2) y = 0$, with the roots circled and the points $r_2 + k$, $k = 0, 1, 2, 3$, marked as dots, at which the recurrence from the lower root $r_2 = -\nu$ divides by $F$. Left, $\nu = \frac13$: no point $r_2 + k$ with $k \ge 1$ meets a root. Middle, $\nu = 0$: the two roots coincide. Right, $\nu = 1$: the point $r_2 + 2$ is the upper root, where $F = 0$.
:::

## Complex exponents

The roots of $F$ can be complex, as for the Euler-Cauchy equation $t^2 y'' + t y' + y = 0$ with $F(r) = r^2 + 1$. For $t > 0$ we define $t^r = e^{r \ln t}$, and the computation of @eq:frob-frobenius-recurrence holds with complex $r$ and complex $a_k$. If the coefficients are real, the conjugate of a solution is a solution, so the real and imaginary parts of $t^r \sum a_k t^k$ are real solutions. The two complex roots $\alpha \pm i\beta$ differ by $2i\beta$, which is not an integer, so they are in the first case. In the rest of the chapter the roots are real.

::: check chk:frob-regular-singular
1. Classify the singular points of $t^3 y'' + y = 0$ and of $t^2 (1 - t) y'' + t y' - y = 0$.
2. Find the indicial equation and the exponents of $t^2 y'' + 3 t y' + (1 + t) y = 0$ at $0$.
3. Show that the exponents of an equation at an ordinary point, written in the form @eq:frob-regular, are $0$ and $1$.
:::
