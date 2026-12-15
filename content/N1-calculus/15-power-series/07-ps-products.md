---
title: Products of power series
---

Chapter 4 squared the geometric series and found $\sum (n + 1) x^n = 1/(1 - x)^2$ (@ex:ser-cauchy-geometric), the same series as the derivative in @sec:ps-termwise. The rule behind it is the Cauchy product, and for power series it works inside both radii.

::: proposition prop:ps-product (Product of power series)
Let $f(x) = \sum a_n x^n$ have the radius $R_1$ and $g(x) = \sum b_n x^n$ the radius $R_2$, and put
$$ d_n = \sum_{k=0}^n a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0 . $$
Then $\sum d_n x^n$ converges for $|x| < \min(R_1, R_2)$, with the sum $f(x) g(x)$. Its radius is at least $\min(R_1, R_2)$.
:::

::: proof
Let $|x| < \min(R_1, R_2)$. By @prop:ps-radius both series converge absolutely at $x$. Their Cauchy product (@def:cauchy-product) has the terms
$$ \sum_{k=0}^n a_k x^k \, b_{n-k} x^{n-k} = d_n x^n , $$
and by @thm:cauchy-product it converges, with the sum $f(x) g(x)$. Since it converges at every $x$ with $|x| < \min(R_1, R_2)$, the radius is at least this minimum.
:::

::: lean prop:ps-product
:::

::: example ex:ps-product-examples (Products)
1. With $a_n = 1$ and $b_n = (-1)^n$: $d_n = \sum_{k=0}^n (-1)^{n-k}$, which is 1 for even $n$ and 0 for odd $n$. So $\frac{1}{1 - x} \cdot \frac{1}{1 + x} = \sum x^{2n}$, which is the geometric series for $\frac{1}{1 - x^2}$, as it must be.
2. The product of $\sum x^n$ and $\sum_{n \ge 1} x^n/n$ has $d_n = 1 + \frac12 + \dots + \frac1n$, the harmonic sum $H_n$, for $n \ge 1$. So $\sum H_n x^n = \frac{1}{1 - x} \sum_{n \ge 1} \frac{x^n}{n}$ for $|x| < 1$. The second factor is $-L(-x) = -\ln(1 - x)$ by @eq:ps-log-series and Chapter 16.
:::

At an end point the rule can fail: the square of $\sum (-1)^n x^n/\sqrt{n + 1}$ diverges at $x = 1$ (@ex:ser-cauchy-fails).

The product also gives the series of a quotient. Suppose $g(x) = \sum b_n x^n$ has $b_0 \ne 0$, and that $1/g$ has a series $\sum e_n x^n$ near 0. Then the product is the series $1$, so $b_0 e_0 = 1$ and $\sum_{k=0}^n b_k e_{n-k} = 0$ for $n \ge 1$. This gives the coefficients one at a time:
$$ e_0 = \frac{1}{b_0} , \qquad e_n = -\frac{1}{b_0} \sum_{k=1}^n b_k e_{n-k} \quad (n \ge 1) . $$ {#eq:ps-reciprocal}

::: example ex:ps-fibonacci (A series with Fibonacci coefficients)
Find a power series for $1/(1 - x - x^2)$.

Here $b_0 = 1$, $b_1 = b_2 = -1$ and $b_n = 0$ for $n \ge 3$. By @eq:ps-reciprocal, $e_0 = 1$, $e_1 = e_0 = 1$, and $e_n = e_{n-1} + e_{n-2}$ for $n \ge 2$. These are the Fibonacci numbers: $e_n = F_{n+1}$, with $1, 1, 2, 3, 5, 8, 13, \dots$.

We assumed that the series exists, so we must check. By induction $F_{n+1} \le 2^n$, so $\sum F_{n+1} x^n$ converges for $|x| < \frac12$ by comparison with $\sum (2|x|)^n$. The polynomial $1 - x - x^2$ has the radius $\infty$, so by @prop:ps-product, for $|x| < \frac12$,
$$ (1 - x - x^2) \sum_{n=0}^\infty F_{n+1} x^n = \sum_{n=0}^\infty (F_{n+1} - F_n - F_{n-1}) x^n = 1 , $$
with $F_0 = F_{-1} = 0$, by the recursion. So $\sum F_{n+1} x^n = 1/(1 - x - x^2)$ for $|x| < \frac12$. @exr:ps-fibonacci shows that the radius is $(\sqrt 5 - 1)/2 \approx 0.618$, the zero of $1 - x - x^2$ nearest to 0.
:::

::: remark rem:ps-reciprocal
If $g$ is the sum of a power series with $g(0) \ne 0$, then $1/g$ is the sum of the series of @eq:ps-reciprocal near 0. The proof of a positive radius bounds the $e_n$ as in @ex:ps-fibonacci, and it is easier with complex numbers (N5). So sums, products, quotients and compositions of analytic functions are analytic where they are defined.
:::

::: pitfall pit:ps-product-not-termwise
The product of two power series is not $\sum a_n b_n x^n$. For $\sum x^n$ times itself, that series is again $\sum x^n = \frac{1}{1 - x}$, not $\frac{1}{(1 - x)^2}$. Each coefficient $d_n$ of the product collects all the pairs $a_k b_{n-k}$ whose powers add to $n$.
:::

::: check chk:ps-product
1. Find the first four coefficients of the product of $\sum x^n$ and $\sum x^{2n}$.
2. Use @eq:ps-reciprocal to find the first four coefficients of the series of $1/(1 - x + x^2)$.
3. Let $\sum a_n x^n$ and $\sum b_n x^n$ have the radii 2 and 3. What can you say about the radius of their product?
:::
