---
title: Borel's method
---

## Two forms of the definition

The formula $n! = \int_0^\infty e^{-t} t^n \, dt$ gives $a_n = \int_0^\infty e^{-t} \frac{a_n t^n}{n!} \, dt$. If we could exchange the sum and the integral, the sum of the series would be $\int_0^\infty e^{-t} \sum \frac{a_n t^n}{n!} \, dt$. For a divergent series the exchange is wrong. But the new integral can still converge, because division by $n!$ makes the terms small. Borel used this number as the definition of a sum.

::: definition def:smby-borel (Borel sum) {lean="none: Mathlib has no Borel summation"}
Let $\sum a_n$ be a series such that
$$ a(t) = \sum_{n=0}^{\infty} \frac{a_n t^n}{n!} $$
converges for all $t \ge 0$. The series is *Borel summable* if the limit
$$ s = \lim_{T \to \infty} \int_0^T e^{-t} a(t) \, dt $$ {#eq:smby-borel}
exists. The number $s$ is the **Borel sum** of the series.
:::

A power series that converges for all $t \ge 0$ converges for all complex $t$, so $a(t)$ is an entire function.

There is a second form that works with the partial sums. Let $S(t) = \sum_{n \ge 0} \frac{s_n t^n}{n!}$. This series converges for all $t$ if $a(t)$ does. For then, for each $R > 1$, there is a $C_R$ with $\frac{|a_n|}{n!} \le C_R R^{-n}$, and
$$ \frac{|s_n|}{n!} \le \sum_{j=0}^{n} \frac{j!}{n!} \, C_R R^{-j} \le C_R R^{-n} \sum_{j=0}^{n} \frac{R^{n-j}}{(n - j)!} \le C_R e^R R^{-n} , $$
because $\frac{j!}{n!} \le \frac{1}{(n - j)!}$. The *exponential form* of Borel's method gives $\sum a_n$ the sum $s$ if $e^{-t} S(t) \to s$ as $t \to \infty$. This is a mean of the partial sums. The weights $e^{-t} \frac{t^n}{n!}$ are those of the Poisson distribution, and most of the weight is near $n = t$.

How are the two forms related? The coefficient of $\frac{t^n}{n!}$ in $S' - S$ is $s_{n+1} - s_n = a_{n+1}$, and this is also the coefficient in $a'$. So
$$ \frac{d}{dt} \big( e^{-t} S(t) \big) = e^{-t} \big( S'(t) - S(t) \big) = e^{-t} a'(t) . $$ {#eq:smby-borel-derivative}
We integrate from 0 to $T$, and we integrate the right side by parts. Since $s_0 = a_0$, this gives
$$ e^{-T} S(T) = e^{-T} a(T) + \int_0^T e^{-t} a(t) \, dt . $$ {#eq:smby-borel-forms}
So the two forms differ by $e^{-T} a(T)$. Write $I(T)$ for the integral. Then $I'(T) = e^{-T} a(T)$, and the exponential form is about $E = I + I'$.

- If $E(T) \to s$, then $I(T) \to s$. To see this, solve the equation $I + I' = E$ with $I(0) = 0$. The solution is $I(T) = e^{-T} \int_0^T e^t E(t) \, dt$. The weights $e^{t - T}$ are positive, their integral is $1 - e^{-T} \to 1$, and the weight of each fixed interval $[0, T_0]$ tends to 0. So $I(T)$ has the same limit.
- The converse is false. For $a(t) = e^t \sin(e^t)$, an entire function, $I(T) = \int_0^T \sin(e^t) \, dt = \int_1^{e^T} \frac{\sin u}{u} \, du$ converges. But $e^{-T} a(T) = \sin(e^T)$ has no limit, so $E$ has none.

So the integral form sums more series, and it never contradicts the exponential form. The word "Borel summable" always means the integral form here.

::: theorem thm:smby-borel-regular (Borel's method is regular) {lean="none: Mathlib has no Borel summation"}
Let $\sum a_n$ converge with the sum $s$. Then $a(t)$ converges for all $t$, $e^{-T} S(T) \to s$ as $T \to \infty$, and the series is Borel summable to $s$.
:::

::: proof
The terms $a_n$ are bounded, so $a(t)$ converges for all $t$. Let $T_m \to \infty$ be a sequence of positive numbers. The matrix $a_{mn} = e^{-T_m} \frac{T_m^n}{n!}$ has positive entries and the row sums 1. For fixed $n$ the entries tend to 0 as $m \to \infty$. By @thm:smby-silverman-toeplitz it is regular, so $e^{-T_m} S(T_m) \to s$. This holds for each sequence $(T_m)$, hence $E(T) = e^{-T} S(T) \to s$ as $T \to \infty$. By the first point above, $I(T) \to s$.
:::

::: remark rem:smby-borel-shift (The integral form is not stable)
By @eq:smby-borel-derivative, $e^{-T} S(T) - a_0 = \int_0^T e^{-t} a'(t) \, dt$, and $a'(t) = \sum a_{n+1} \frac{t^n}{n!}$ belongs to the series $a_1 + a_2 + \cdots$. So $\sum a_n$ has the sum $s$ in the exponential form exactly if the series without its first term has the Borel sum $s - a_0$. Therefore we may always put a new term in front of a Borel summable series. But we may not always remove the first term: the series of $e^t \sin(e^t)$ loses its Borel sum if we do.
:::

## The geometric series

::: proposition prop:smby-borel-geometric (The Borel sum of the geometric series) {lean="none: Mathlib has no Borel summation"}
Let $z \in \mathbb{C}$. The series $\sum_{n \ge 0} z^n$ is Borel summable exactly if $\operatorname{Re} z < 1$, and then its Borel sum is $\frac{1}{1 - z}$. The exponential form sums it for the same $z$.
:::

::: proof
Here $a(t) = \sum \frac{(zt)^n}{n!} = e^{zt}$. For $z = 1$ the integral is $I(T) = T$, which has no limit. For $z \ne 1$
$$ I(T) = \int_0^T e^{(z - 1) t} \, dt = \frac{1 - e^{(z - 1) T}}{1 - z} . $$
If $\operatorname{Re} z < 1$, then $e^{(z-1)T} \to 0$, and the limit is $\frac{1}{1 - z}$. If $\operatorname{Re} z > 1$, then $|e^{(z-1)T}| \to \infty$. If $\operatorname{Re} z = 1$ and $z \ne 1$, then $e^{(z-1)T}$ goes around the unit circle with the constant speed $|z - 1| > 0$, and it has no limit.

By @eq:smby-borel-forms the exponential form has $E(T) = I(T) + e^{(z-1)T}$. For $\operatorname{Re} z < 1$ it has the same limit. If $E$ has a limit, then $I$ has one too, so no other $z$ is possible.
:::

The series $1 + z + z^2 + \cdots$ converges only for $|z| < 1$, and Abel's method sums it for $|z| \le 1$, $z \ne 1$. Borel's method sums it in a half-plane. In this half-plane the sum is always the value of the holomorphic continuation $\frac{1}{1 - z}$. @fig:smby-regions shows this set together with the disc of an Euler method from @sec:smby-euler.

::: figure fig:smby-regions {fig=n23-smby-regions width=0.78}
Where methods sum the geometric series $\sum z^n$. Ordinary convergence: the open disc $|z| < 1$ (dark). The means $(E, 2)$ of @sec:smby-euler: the open disc $|z + 2| < 3$ (light). Borel's method: the half-plane $\operatorname{Re} z < 1$ to the left of the vertical line. All three have the point $z = 1$, the pole of the sum, on their border.
:::

::: example ex:smby-borel-powers (The series 1 - 2 + 4 - 8 + ...)
For $z = -2$ the Borel sum is $\frac13$, the only value that a linear and stable rule can give. The integral up to $T$ is $\frac13 (1 - e^{-3T})$. At $T = 2$ it is already $0.33251$, and at $T = 5$ the error is $1.0 \cdot 10^{-7}$. Abel's method does not sum this series, because $\sum (-2)^n x^n$ diverges for $x > \frac12$.
:::

## A series that grows like the factorials

What does the method do with $1 - x + 2! \, x^2 - 3! \, x^3 + \cdots$ for $x > 0$? This series diverges for every $x$. Here
$$ a(t) = \sum_{n=0}^{\infty} (-1)^n (xt)^n = \frac{1}{1 + xt} \qquad \text{only for } 0 \le t < \frac1x . $$
For $t \ge \frac1x$ the series $a(t)$ diverges. So $\sum (-1)^n n! \, x^n$ is *not* Borel summable by @def:smby-borel. But the function $\frac{1}{1 + xt}$ is holomorphic near all of $[0, \infty)$, and it is the only continuation of $a(t)$. If we use it, we get the number
$$ S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt . $$ {#eq:smby-factorial}
For example $S(1) = 0.5963473623$, the number that Euler attached to $1 - 1 + 2 - 6 + 24 - \cdots$. This is Borel's method in a wider sense, with a continuation of $a(t)$ along the positive axis. Chapter 5 studies it. There $S(x)$ is the first example of a function with a divergent asymptotic series, and the wider method finds the function again from its series.

::: pitfall pit:smby-borel-continuation (Say which method you use)
Many texts call the wider method "Borel summation" too. For $\sum (-1)^n n! \, x^n$ the answer to the question "is it Borel summable?" depends on this choice. With @def:smby-borel it is no.
:::

::: check chk:smby-borel
1. Find the Borel sum of $\sum_{n \ge 0} (-1)^n (n + 1)$ from $a(t)$, and compare it with the Abel sum.
2. Is $\sum_{n \ge 0} i^n$ Borel summable? Is $\sum_{n \ge 0} (1 + i)^n$?
3. For $a(t) = e^t \sin(e^t)$ compute $e^{-T} S(T)$ up to a term that tends to a limit, and say why the exponential form gives no sum.
:::
