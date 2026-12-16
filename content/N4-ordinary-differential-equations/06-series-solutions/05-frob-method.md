---
title: The method of Frobenius
---

The previous section found the exponents and the recurrence for the coefficients. This section proves that the series converge, so that they give solutions, and finds the form of the second solution in the cases where the recurrence fails.

## Convergence

A solution of the form @eq:frob-ansatz, with the coefficients from @eq:frob-frobenius-recurrence and an exponent $r$ that is a root of the indicial equation, is a **Frobenius series**. The method of Frobenius is the computation of such solutions. For $t > 0$ the factor $t^r$ is $e^{r \ln t}$, so the solutions are defined on the right of the singular point. On the left the same method works with $|t|^r$ in place of $t^r$, since $s = -t$ turns @eq:frob-regular into an equation of the same form.

::: theorem thm:frob-frobenius (Theorem of Frobenius)
Let $0$ be a regular singular point of @eq:frob-regular, where the series of $p$ and $q$ converge for $|t| < R$. Let $r_1 \ge r_2$ be the real roots of the indicial equation.

1. With $a_0 = 1$ and the coefficients of @eq:frob-frobenius-recurrence for $r = r_1$, the series $h_1(t) = \sum_k a_k t^k$ converges for $|t| < R$, and $y_1 = t^{r_1} h_1(t)$ solves @eq:frob-regular on $(0, R)$.
2. If $r_1 - r_2$ is not an integer, the same holds for $r_2$, and the two solutions $y_1 = t^{r_1} h_1(t)$ and $y_2 = t^{r_2} h_2(t)$ form a fundamental system on $(0, R)$.
:::

::: proof
Since $F(r) = (r - r_1)(r - r_2)$, we have $F(r_1 + k) = k (k + d)$ and $F(r_2 + k) = k (k - d)$ with $d = r_1 - r_2 \ge 0$. The first is at least $k^2$ for $k \ge 1$. If $d$ is not an integer, the second has no zero for $k \ge 1$, and since $(k - d)/k \to 1$ there is a $\delta \in (0, 1]$ with $|k - d| \ge \delta k$ for all $k \ge 1$. So for $r = r_1$, and for $r = r_2$ in the second case, @eq:frob-frobenius-recurrence determines all $a_k$, and $|F(r + k)| \ge \delta k^2$ with $\delta = 1$ for $r_1$.

Fix $\rho$ with $0 < \rho < R$. As in the proof of @thm:frob-analytic there is an $M$ with $|p_m| \le M \rho^{-m}$ and $|q_m| \le M \rho^{-m}$ for all $m$. For $j < k$,
$$ \big| (r + j) p_{k-j} + q_{k-j} \big| \le M (|r| + j + 1) \rho^{-(k-j)} \le M (|r| + 1) \, k \, \rho^{-(k-j)} . $$
With $K = M(|r| + 1)/\delta$, the recurrence gives
$$ |a_k| \le \frac{K}{k} \sum_{j=0}^{k-1} \rho^{-(k-j)} |a_j| , \qquad k \ge 1 . $$
Let $c_0 = 1$ and define $c_k$ by this relation with equality. By induction $|a_k| \le c_k$. The function $C(t) = (1 - t/\rho)^{-K}$ satisfies
$$ t \, C'(t) = K \frac{t/\rho}{1 - t/\rho} \, C(t) = K \Big( \sum_{m \ge 1} \rho^{-m} t^m \Big) C(t) , $$
and comparing the coefficients of $t^k$ shows that its Taylor coefficients satisfy the same relation as the $c_k$, with the same $c_0$. So $\sum_k c_k t^k$ is the binomial series of $(1 - t/\rho)^{-K}$, which converges for $|t| < \rho$, and $\sum_k a_k t^k$ converges for $|t| < \rho$ as well. Since $\rho < R$ was arbitrary, it converges for $|t| < R$.

Inside the radius of convergence the computation that led to @eq:frob-frobenius-recurrence is valid: $t^r h(t)$ may be differentiated term by term, and the products with $p$ and $q$ are Cauchy products. So the coefficient of each power $t^{r+k}$ in $t^2 y'' + t p y' + q y$ is the left side of @eq:frob-frobenius-recurrence, which is $0$. In the second case $y_1 / y_2 = t^{d} h_1(t) / h_2(t)$, where $h_1(0) = h_2(0) = 1$. Near $0$ this quotient behaves like $t^d$ with $d > 0$, so it is not constant, and the two solutions are linearly independent.
:::

The convergence holds on the whole disc where $p$ and $q$ converge. In particular, if $p$ and $q$ are polynomials, the Frobenius series converge for all $t$. For complex roots $\alpha \pm i \beta$ the same proof applies with complex coefficients, and the real and imaginary parts of $t^{\alpha + i\beta} h(t)$ form a fundamental system.

## The logarithmic case

If $r_1 - r_2 = N$ is an integer, the first part of the theorem still gives $y_1$. Reduction of order gives the second solution and its form.

::: proposition prop:frob-log-case (The second solution when the roots differ by an integer)
In @thm:frob-frobenius let $r_1 - r_2 = N$ with an integer $N \ge 0$. There is a second solution $y_2$, independent of $y_1$, of the following form.

1. If $N = 0$, then $y_2(t) = y_1(t) \ln t + t^{r_1} \sum_{k \ge 1} b_k t^k$.
2. If $N \ge 1$, then $y_2(t) = c \, y_1(t) \ln t + t^{r_2} \sum_{k \ge 0} b_k t^k$ with $b_0 = 1$ and a constant $c$, which may be $0$.

The series converge for $|t| < R$.
:::

::: proof
We show the form for small $t > 0$. Write $y_1 = t^{r_1} h_1(t)$ with $h_1(0) = 1$, and choose $\rho > 0$ such that $h_1$ has no zero on $[0, \rho)$. Divided by $t^2$, @eq:frob-regular is $y'' + \frac{p(t)}{t} y' + \frac{q(t)}{t^2} y = 0$. The function $w$ of @prop:lvar-reduction is, up to a constant factor,
$$ w(t) = \exp\Big( -\int \frac{p(s)}{s} \, ds \Big) = t^{-p_0} \, g(t) , \qquad g(t) = \exp\Big( -\int_0^t \frac{p(s) - p_0}{s} \, ds \Big) , $$
where $(p(s) - p_0)/s$ is a power series, so $g$ is analytic with $g(0) = 1$. The sum of the roots of the indicial equation is $r_1 + r_2 = 1 - p_0$, so $-p_0 - 2 r_1 = r_2 - r_1 - 1 = -N - 1$, and
$$ \frac{w}{y_1^2} = t^{-N-1} \, \frac{g(t)}{h_1(t)^2} = t^{-N-1} \sum_{k \ge 0} h_k t^k , \qquad h_0 = 1 , $$
with a power series that converges for $|t| < \rho$. Integrate term by term. The term $k = N$ gives $h_N \ln t$, and the others give $h_k t^{k-N}/(k - N)$. By @prop:lvar-reduction,
$$ y_2 = y_1 \int \frac{w}{y_1^2} = h_N \, y_1 \ln t + t^{r_1} h_1(t) \sum_{k \ne N} \frac{h_k}{k - N} \, t^{k - N} $$
is a second solution, independent of $y_1$. Since $t^{r_1 - N} = t^{r_2}$, the last term is $t^{r_2}$ times a power series. For $N = 0$ the factor of $\ln t$ is $h_0 = 1$ and the series starts at $k = 1$, which is the first form. For $N \ge 1$ the series starts with $h_0/(0 - N) = -1/N$, and $-N y_2$ has the second form with $c = -N h_N$.

This proves the form on $(0, \rho)$. To reach $R$, put the form into the equation: it gives a recurrence for the $b_k$ with the same factors $F(r_2 + k)$ as before, and the majorant of the proof of @thm:frob-frobenius applies. We omit the details.
:::

In practice one does not use the integral. One puts the form of @prop:frob-log-case into the equation and solves for $c$ and the $b_k$. For $N \ge 1$ the recurrence from $r_2$ runs as in @eq:frob-frobenius-recurrence up to $k = N - 1$. At $k = N$ the factor $F(r_2 + N)$ is $0$. If the rest of the equation at this step is $0$ too, then $b_N$ is free, $c = 0$, and there is no logarithm. Otherwise $c \ne 0$ is fixed by this step.

::: example ex:frob-log-needed (A logarithm for $N = 1$)
The equation $t^2 y'' - t y = 0$ has $p = 0$ and $q = -t$, so $F(r) = r(r - 1)$, with the roots $r_1 = 1$ and $r_2 = 0$. For $r_1$ the recurrence @eq:frob-frobenius-recurrence is $(k + 1) k \, a_k = a_{k-1}$, so
$$ y_1(t) = \sum_{k \ge 0} \frac{t^{k+1}}{k! \, (k + 1)!} = t + \frac{t^2}{2} + \frac{t^3}{12} + \cdots . $$
For $r_2 = 0$ the recurrence is $k(k - 1) b_k = b_{k-1}$, and at $k = 1$ it says $0 = b_0 = 1$. So there is no solution without a logarithm. With $y_2 = c \, y_1 \ln t + \sum_k b_k t^k$, the product rule gives
$$ t^2 (y_1 \ln t)'' - t (y_1 \ln t) = \ln t \, (t^2 y_1'' - t y_1) + 2t y_1' - y_1 = 2t y_1' - y_1 = t + \cdots , $$
and the coefficient of $t$ in the equation for $y_2$ is $c - b_0 = 0$. So $c = 1$.
:::

## Frobenius's derivative in the exponent

For a double root there is a second way to the logarithm, which is the way of [@frobenius1873]. Treat $r$ as a variable. Solve @eq:frob-frobenius-recurrence for $k \ge 1$ with $a_0 = 1$; the $a_k(r)$ are rational functions of $r$, defined near $r_1$. For $Y(t, r) = t^r \sum_k a_k(r) t^k$ all coefficients but the first cancel, so
$$ t^2 Y_{tt} + t p Y_t + q Y = F(r) \, t^r . $$
At a double root, $F(r) = (r - r_1)^2$. Differentiate with respect to $r$: the right side becomes $2(r - r_1) t^r + (r - r_1)^2 t^r \ln t$, which vanishes at $r = r_1$. The derivatives in $t$ and in $r$ commute, so
$$ \frac{\partial Y}{\partial r}(t, r_1) = y_1(t) \ln t + t^{r_1} \sum_{k \ge 1} a_k'(r_1) \, t^k $$
is a solution. This gives the $b_k = a_k'(r_1)$ of @prop:frob-log-case directly. @exr:frob-frobenius-paper follows the paper further.

::: check chk:frob-method
1. Find the first three terms of both Frobenius series of $2 t^2 y'' + t y' - (1 + t) y = 0$ at $0$.
2. Which case of @prop:frob-log-case applies to $t^2 y'' + t y' - (1 + t^2) y = 0$, and what is $N$?
3. Why does the proof of @thm:frob-frobenius fail for $r_2$ when $r_1 - r_2$ is a positive integer?
:::
