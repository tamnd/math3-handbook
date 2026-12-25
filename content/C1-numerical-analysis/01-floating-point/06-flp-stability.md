---
title: Forward and backward error
---

The integrals
$$ I_n = \int_0^1 x^{n} e^{x - 1} \, dx , \qquad n = 0, 1, 2, \ldots $$ {#eq:flp-integrals}
satisfy $I_0 = 1 - 1/e$ and $I_n = 1 - n I_{n - 1}$. Run this exact recurrence in double precision, and it gives $I_{20} = -30.19$, although every $I_n$ is positive and $I_{20} < 1/21$. Each step has a relative error near $u$. To find the cause we need two ways to measure an error.

## Two measures of error

Let an algorithm compute $\hat{y}$ as an approximation of $y = f(x)$, with $x \ne 0$ and $y \ne 0$.

::: definition def:flp-forward-backward (Forward and backward error)
The relative **forward error** of $\hat{y}$ is $\lvert \hat{y} - y \rvert / \lvert y \rvert$. The relative **backward error** of $\hat{y}$ is
$$ \eta(\hat{y}) = \inf \Bigl\{ \frac{\lvert \Delta x \rvert}{\lvert x \rvert} : f(x + \Delta x) = \hat{y} \Bigr\} , $$ {#eq:flp-backward-error}
the smallest relative change of the data for which $\hat{y}$ is the exact result. It is $+\infty$ if no such change exists. For data and results in $\mathbb{R}^n$ and $\mathbb{R}^m$ the absolute values become norms.
:::

::: lean def:flp-forward-backward
:::

The forward error asks how wrong the answer is; the backward error asks for which problem it is right. An algorithm with a backward error of at most a modest multiple of $u$ for all data has the [[backward-stability|backward stability]] of A2 (@def:nla-backward-stable).

::: example ex:flp-backward-sum (The backward error of a sum)
By @thm:flp-recursive-sum the computed sum is the exact sum of the data $x_i (1 + \theta_i)$ with $\lvert \theta_i \rvert \le \gamma_{n - 1}$. In the norm $\max_i \lvert \Delta x_i \rvert / \lvert x_i \rvert$ the backward error is at most $\gamma_{n - 1}$, so recursive summation is backward stable. One operation has a backward error of at most $u$ (@exr:flp-backward-subtraction).
:::

A non-example: the value $0.77$ of $(1 - \cos x)/x^2$ in @sec:flp-cancellation has an infinite backward error, since $1 - \cos t \le t^2/2$ for every real $t$. That formula is not backward stable. @fig:flp-error-model shows the two errors in one picture.

::: figure fig:flp-error-model {fig=c1-flp-error-model width=0.9}
The data $x$ in the space of data (left) and the result $f(x)$ in the space of results (right). The algorithm returns $\hat{y}$ in place of $f(x)$ (dashed arrow $\hat{f}$). The forward error is the distance from $f(x)$ to $\hat{y}$. The backward error is the distance from $x$ to the data $\hat{x}$ with $f(\hat{x}) = \hat{y}$. The condition number of $f$ bounds how far the right side moves when the left side moves.
:::

## The rule of thumb

The picture suggests that the forward error is at most the condition number times the backward error. This holds to first order.

::: theorem thm:flp-forward-backward (Forward error from backward error)
Let $f$ be twice continuously differentiable on an interval around $x \ne 0$, with $f(x) \ne 0$, and let $\hat{y} = f(x + \Delta x)$ with $\lvert \Delta x \rvert \le \eta \lvert x \rvert$. Then there is a constant $C$, depending on $f$ and $x$, such that for all small enough $\eta$
$$ \frac{\lvert \hat{y} - y \rvert}{\lvert y \rvert} \le \kappa_f(x) \, \eta + C \eta^2 . $$ {#eq:flp-rule}
:::

::: proof
Let $\lvert f'' \rvert \le M$ on $[x - \eta_0 \lvert x \rvert, x + \eta_0 \lvert x \rvert]$ inside the interval, and let $\eta \le \eta_0$. By Taylor's theorem with the remainder of Lagrange,
$$ f(x + \Delta x) - f(x) = f'(x) \Delta x + \tfrac{1}{2} f''(\xi) \Delta x^2 $$
for some $\xi$ between $x$ and $x + \Delta x$. Divide by $\lvert f(x) \rvert$ and use $\lvert \Delta x \rvert \le \eta \lvert x \rvert$:
$$ \frac{\lvert \hat{y} - y \rvert}{\lvert y \rvert} \le \Bigl\lvert \frac{x f'(x)}{f(x)} \Bigr\rvert \eta + \frac{M x^2}{2 \lvert f(x) \rvert} \eta^2 . $$
The first factor is $\kappa_f(x)$ by @prop:flp-kappa-derivative, and $C = M x^2 / (2 \lvert f(x) \rvert)$.
:::

::: lean thm:flp-forward-backward
:::

So a backward stable algorithm gives a forward error of about $\kappa_f(x) \, u$, and no algorithm can promise less, since the data are rounded anyway. A large forward error comes from an ill conditioned problem or from a large backward error, and the theorem separates the two. For a sum it gives back @eq:flp-sum-forward (@exr:flp-condition-examples). This is A2's rule @eq:nla-rule in one variable.

## An unstable recurrence

Return to the integrals @eq:flp-integrals. The Go function runs the recurrence forwards.

```go file=examples/C1/floating/cancel.go region=recurrence
in := make([]float64, n+1)
in[0] = 1 - math.Exp(-1)
for k := 1; k <= n; k++ {
    in[k] = 1 - float64(float64(k)*in[k-1]) // multiplies the error by k
}
return in
```

::: proposition prop:flp-recurrence-unstable (The recurrence forwards and backwards)
The integrals @eq:flp-integrals satisfy $I_n = 1 - n I_{n - 1}$ and $1/(n + 2) < I_n < 1/(n + 1)$ for $n \ge 1$. If the recurrence is run in exact arithmetic from $I_0 + \varepsilon$, it gives $I_n + (-1)^{n} n! \, \varepsilon$. If the recurrence $I_{k - 1} = (1 - I_k)/k$ is run from $I_m + \varepsilon$ down to $n < m$, it gives $I_n + (-1)^{m - n} \varepsilon \, n!/m!$.
:::

::: proof
Integration by parts gives
$$ I_n = \Bigl[ x^{n} e^{x - 1} \Bigr]_0^1 - n \int_0^1 x^{n - 1} e^{x - 1} \, dx = 1 - n I_{n - 1} , $$
and $I_0 = 1 - e^{-1}$. For $0 < x < 1$ we have $x < e^{x - 1} < 1$; multiply by $x^{n}$ and integrate to get the bound. The errors $\varepsilon_n$ of the forward recurrence satisfy $\varepsilon_n = -n \varepsilon_{n - 1}$, so $\varepsilon_n = (-1)^{n} n! \, \varepsilon_0$. Backwards they satisfy $\varepsilon_{k - 1} = -\varepsilon_k / k$, so $\varepsilon_n = (-1)^{m - n} \varepsilon_m \, n!/m!$.
:::

::: lean prop:flp-recurrence-unstable
:::

The stored $I_0$ is too small by $1.24 \cdot 10^{-17}$, and $20!$ times this is $30.24$, the error of the computed $I_{20}$ to four digits. The forward recurrence is unstable: the map $I_0 \mapsto I_{20}$ has a condition number above $10^{19}$. Backwards the factor is $n!/m!$, so even the guess $I_m = 0$ works:

```go file=examples/C1/floating/cancel.go region=backward
in := make([]float64, m+1)
in[m] = 0 // wrong by less than 1/(m+1)
for k := m; k >= 1; k-- {
    in[k-1] = (1 - in[k]) / float64(k)
}
return in[:n+1]
```

With $m = 60$ the error at $n = 25$ is at most $25!/(61 \cdot 60!) \approx 2 \cdot 10^{-59}$. The Go example prints the forward and backward values, and @fig:flp-recurrence plots them:

```text
 0    6.321206e-01  0.6321205588285577
 5    1.455329e-01  0.1455329405730786
10    8.387707e-02  0.0838770701033942
15    5.903379e-02  0.0590175408792978
17    5.719187e-02  0.0527711191689948
18   -2.945367e-02  0.0501198549580943
19    1.559620e+00  0.0477227557962091
20   -3.019239e+01  0.0455448840758181
25    1.927850e+08  0.0370862144237392
```

::: figure fig:flp-recurrence {fig=c1-flp-recurrence width=0.9}
The values $\lvert I_n \rvert$ for $n = 0, \dots, 25$, computed forwards from $I_0$ (dots) and backwards from the guess $I_{60} = 0$ (accent), both in double precision. The backward values are right to $2u$. The forward values follow them up to about $n = 10$ and then the dashed line $1.24 \cdot 10^{-17} \, n!$, the error of the stored $I_0$ times $n!$.
:::

This pattern returns in the whole volume: a recurrence, an iteration or a method for differential equations is stable when it damps earlier errors. Chapter 11 makes this a theorem for multistep methods.

::: pitfall pit:flp-small-residual
Do not read a small backward error as a small forward error. For an ill conditioned problem, an answer that is right for nearby data can be far from the true one (@thm:flp-forward-backward).
:::

::: check chk:flp-stability
1. Show that the computed product $\operatorname{fl}(xy)$ has a backward error of at most $u$, with only $x$ changed.
2. The computed sum of $1$ and $-1 + 2^{-52}$ in double precision is exact. What are its forward and backward errors?
3. With $m = 30$, how small is the error of the backward recurrence at $n = 10$?
:::
