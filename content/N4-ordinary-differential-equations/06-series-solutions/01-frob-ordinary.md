---
title: Power series solutions
---

Chapter 5 proved that a linear equation with continuous coefficients has solutions on the whole interval, but it gave no formula for them. When the coefficients are power series, the solutions are power series too, and their coefficients follow from a recurrence. This section finds the recurrence and proves that the series converges as far as the series of the coefficients do.

## The recurrence

Take Airy's equation $y'' = t y$ of @ex:foe-airy and try a [[power-series]] $y = \sum_{k \ge 0} a_k t^k$. Inside the interval of convergence the series may be differentiated term by term, so
$$ y'' = \sum_{k \ge 0} (k + 2)(k + 1) a_{k+2} t^k , \qquad t y = \sum_{k \ge 1} a_{k-1} t^k . $$
The two series are equal exactly when their coefficients are equal: $2 a_2 = 0$ and $(k + 2)(k + 1) a_{k+2} = a_{k-1}$ for $k \ge 1$. The values $a_0 = y(0)$ and $a_1 = y'(0)$ are free, and the recurrence gives all other coefficients from them. With $a_0 = 1$, $a_1 = 0$ and with $a_0 = 0$, $a_1 = 1$ we get two solutions,
$$ y_1(t) = 1 + \frac{t^3}{6} + \frac{t^6}{180} + \frac{t^9}{12960} + \cdots , \qquad y_2(t) = t + \frac{t^4}{12} + \frac{t^7}{504} + \frac{t^{10}}{45360} + \cdots . $$ {#eq:frob-airy-series}
Each coefficient is the one three places before it divided by a product of two numbers near $k$. So $|a_{k+3}| \le |a_k| / (k + 2)^2$, the series converge for all $t$, and the functions are solutions on $\mathbb{R}$. They form a fundamental system, since their Wronskian at $0$ is $1$.

The same computation works for each equation
$$ y'' + p(t) y' + q(t) y = 0 $$ {#eq:frob-second-order}
whose coefficients are power series $p(t) = \sum_{m} p_m t^m$ and $q(t) = \sum_m q_m t^m$. The product of two power series is the Cauchy product, so $p y'$ has the coefficient $\sum_{j \le k} (j + 1) a_{j+1} p_{k-j}$ at $t^k$, and the equation becomes
$$ (k + 2)(k + 1) \, a_{k+2} = -\sum_{j=0}^{k} \big( (j + 1) a_{j+1} p_{k-j} + a_j q_{k-j} \big) , \qquad k \ge 0 . $$ {#eq:frob-recurrence}
The right side contains only $a_0, \dots, a_{k+1}$, so again $a_0$ and $a_1$ decide all coefficients. The question is whether the series converges.

::: definition def:frob-ordinary-point (Ordinary point)
A point $t_0$ is an **ordinary point** of @eq:frob-second-order if $p$ and $q$ are analytic at $t_0$, that is, they are given by power series in $t - t_0$ with a positive radius of convergence. A point that is not ordinary is a singular point.
:::

::: lean def:frob-ordinary-point
:::

For an equation $P(t) y'' + Q(t) y' + R(t) y = 0$ with polynomial coefficients, we divide by $P$. A point with $P(t_0) \ne 0$ is ordinary, since $Q/P$ and $R/P$ are then analytic at $t_0$ ([[analytic-function]]). A zero of $P$ is in general a singular point. For Legendre's equation $(1 - t^2) y'' - 2t y' + 2y = 0$ of @ex:lvar-legendre the points $\pm 1$ are singular and all other points are ordinary.

## Convergence by majorants

The proof works for systems $\mathbf{x}' = A(t) \mathbf{x}$, which contain @eq:frob-second-order as the companion system with $\mathbf{x} = (y, y')$ and
$$ A(t) = \begin{pmatrix} 0 & 1 \\ -q(t) & -p(t) \end{pmatrix} . $$
A matrix function $A(t) = \sum_m A_m t^m$ with matrices $A_m$ is a power series if each entry is. A series $\mathbf{x}(t) = \sum_k \mathbf{x}_k t^k$ solves the system exactly when
$$ (k + 1) \, \mathbf{x}_{k+1} = \sum_{j=0}^{k} A_{k-j} \mathbf{x}_j , \qquad k \ge 0 , $$ {#eq:frob-system-recurrence}
by the same comparison of coefficients.

::: theorem thm:frob-analytic (Solutions at an ordinary point)
Let $A(t) = \sum_{m \ge 0} A_m t^m$ converge for $|t| < R$. For each $\mathbf{x}_0 \in \mathbb{R}^n$ the vectors $\mathbf{x}_k$ of @eq:frob-system-recurrence give a series $\mathbf{x}(t) = \sum_k \mathbf{x}_k t^k$ that converges for $|t| < R$, and $\mathbf{x}$ is the solution of $\mathbf{x}' = A(t) \mathbf{x}$, $\mathbf{x}(0) = \mathbf{x}_0$, on $(-R, R)$. In particular, let $0$ be an ordinary point of @eq:frob-second-order, and let the series of $p$ and $q$ converge for $|t| < R$. Then each solution of @eq:frob-second-order is the sum of its Taylor series on $(-R, R)$, with the coefficients @eq:frob-recurrence.
:::

::: proof
Fix $r$ with $0 < r < R$. The series $\sum_m A_m r^m$ converges, so its terms are bounded: $\lVert A_m \rVert \le M r^{-m}$ for all $m$ and some $M$. Define numbers $c_k$ by $c_0 = \lVert \mathbf{x}_0 \rVert$ and
$$ (k + 1) \, c_{k+1} = M \sum_{j=0}^{k} r^{-(k-j)} c_j . $$
By induction on $k$, $\lVert \mathbf{x}_k \rVert \le c_k$: the step follows from @eq:frob-system-recurrence and the triangle inequality. Now let $C(t) = c_0 (1 - t/r)^{-Mr}$. Its logarithmic derivative is $C'/C = M/(1 - t/r) = M \sum_{m} r^{-m} t^m$, so $C' = M \big( \sum_m r^{-m} t^m \big) C$. Comparing coefficients shows that the Taylor coefficients of $C$ satisfy the recurrence of the $c_k$, with the same $c_0$. So the $c_k$ are the coefficients of the [[binomial-series]] of $c_0 (1 - t/r)^{-Mr}$, which converges for $|t| < r$. Then $\sum_k \mathbf{x}_k t^k$ converges absolutely for $|t| < r$, by comparison.

Inside its [[radius-of-convergence]] the series may be differentiated term by term, and $A(t) \mathbf{x}(t)$ is the Cauchy product of two absolutely convergent series. So @eq:frob-system-recurrence says that $\mathbf{x}' = A \mathbf{x}$ for $|t| < r$. Since $r < R$ was arbitrary, the series converges and solves the system on $(-R, R)$. By the uniqueness of @thm:exu-picard-lindelof it is the solution with $\mathbf{x}(0) = \mathbf{x}_0$. For the companion system the first entry of $\mathbf{x}$ is $y$, whose coefficients satisfy @eq:frob-recurrence.
:::

The numbers $c_k$ are called a majorant of the $\mathbf{x}_k$. The method of majorants replaces the problem by one with larger coefficients that we can solve in closed form. The proof gives more than convergence. It bounds $\lVert \mathbf{x}(t) \rVert$ by $C(|t|)$, and the bound blows up only at $|t| = r$.

::: example ex:frob-radius (The radius can be smaller than the interval)
The equation $y'' + \frac{1}{1 + t^2} \, y = 0$ has a continuous coefficient on $\mathbb{R}$, so all solutions exist on $\mathbb{R}$ by @thm:lvar-global. The series $\frac{1}{1 + t^2} = \sum_m (-1)^m t^{2m}$ has radius $1$, and @thm:frob-analytic gives convergence of the solutions for $|t| < 1$ only. Each point $t_0 \in \mathbb{R}$ is ordinary, so the solutions are analytic on $\mathbb{R}$, but the Taylor series at $0$ need not converge beyond $1$. The obstacle lies at the zeros $\pm i$ of $1 + t^2$, outside the real line. N5 explains this with functions of a complex variable.
:::

## Computing the coefficients

The recurrence @eq:frob-recurrence is a program. It needs about $k$ operations for the coefficient $a_{k+2}$, so $n$ coefficients cost about $n^2$ operations.

::: algorithm alg:frob-recurrence (Coefficients of a series solution)
1. input: the coefficients $p_0, p_1, \dots$ and $q_0, q_1, \dots$, the values $a_0 = y(0)$ and $a_1 = y'(0)$, the number $n$ of coefficients
2. for $k = 0, 1, \dots, n - 3$: set $s = \sum_{j=0}^{k} \big( (j + 1) a_{j+1} p_{k-j} + a_j q_{k-j} \big)$ and $a_{k+2} = -s / \big( (k + 2)(k + 1) \big)$
3. return $a_0, \dots, a_{n-1}$
:::

The function `Recurrence` of the package `series`, in `examples/N4/series/series.go`, implements the loop:

```go file=examples/N4/series/series.go region=recurrence
for k := 0; k+2 < n; k++ {
    s := 0.0
    for j := 0; j <= k; j++ {
        s += float64(j+1)*a[j+1]*coef(p, k-j) + a[j]*coef(q, k-j)
    }
    a[k+2] = -s / float64((k+2)*(k+1))
}
```

For Airy's equation $p = 0$ and $q = -t$. With $60$ coefficients and the initial values of $\mathrm{Ai}$ from @ex:foe-airy, the tests of the package find $\mathrm{Ai}(1) = 0.135292416312881$ and $\mathrm{Ai}(-2) = 0.227407428201686$, with all digits correct. A series that converges for all $t$ still needs more terms for larger $|t|$. @fig:frob-partial-sums shows partial sums against the solution from the Runge-Kutta method.

::: figure fig:frob-partial-sums {fig=n4-frob-partial-sums width=0.9}
The partial sums of the series of $\mathrm{Ai}$ up to the degrees $6$, $12$ and $24$ (thin, dotted, dashed), against $\mathrm{Ai}$ from the Runge-Kutta method (solid), for $-8 \le t \le 3$. Each partial sum is close to $\mathrm{Ai}$ near $0$ and leaves it at a distance that grows with the degree. The partial sums of degree $6$, $12$ and $24$ stay within $0.02$ of $\mathrm{Ai}$ down to about $t = -1.7$, $-2.8$ and $-4.5$.
:::

For large $|t|$ the terms of the series first grow and then decay, and they have alternating signs for $t < 0$. A sum of large terms with a small result loses digits in floating point. So the series is good near $0$, and other methods take over far away: the integration of the equation, or the asymptotic forms of @sec:frob-hermite-airy.

::: check chk:frob-ordinary
1. Find the singular points of $t(1 - t) y'' + (1 - 2t) y' + y = 0$.
2. Use @eq:frob-recurrence to find $a_2$, $a_3$ and $a_4$ for $y'' + t y' + y = 0$, and compare with $e^{-t^2/2}$.
3. What radius does @thm:frob-analytic guarantee for the solutions of $(4 - t^2) y'' + y = 0$ at $0$?
:::
