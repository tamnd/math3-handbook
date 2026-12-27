---
title: Products of series
---

Two finite sums multiply by the rule "each term with each term". For two series we must also decide the order in which to add the infinitely many products. Polynomials suggest an order. Multiply $1 + x + x^2 + \cdots$ by itself and collect the powers of $x$:
$$ (1 + x + x^2 + \cdots)(1 + x + x^2 + \cdots) = 1 + 2x + 3x^2 + 4x^3 + \cdots , $$
because $x^n$ arises as $x^k \cdot x^{n-k}$ for $k = 0, 1, \dots, n$, which is $n + 1$ ways. For $|x| < 1$ the left side is $1/(1 - x)^2$ by @prop:ser-geometric. If the product of the series is the series of collected products, then
$$ \sum_{n=0}^\infty (n + 1) x^n = \frac{1}{(1 - x)^2} \quad\text{for } |x| < 1 . $$
For $x = \tfrac12$ this says $1 + \tfrac22 + \tfrac34 + \tfrac48 + \cdots = 4$, and the partial sums $1, 2, 2.75, 3.25, 3.5625, \dots$ do come close to 4. This section proves that the rule is right when both series converge absolutely.

::: definition def:cauchy-product (Cauchy product)
The **Cauchy product** of the series $\sum_{n=0}^\infty a_n$ and $\sum_{n=0}^\infty b_n$ is the series $\sum_{n=0}^\infty c_n$ with
$$ c_n = \sum_{k=0}^{n} a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0 . $$
:::

::: lean def:cauchy-product
:::

The series start at $n = 0$ here, as for power series. @fig:ser-cauchy-grid shows the products $a_i b_j$ as points of a grid. The term $c_n$ collects the points on the diagonal $i + j = n$, and the partial sum $c_0 + \dots + c_N$ collects the triangle $i + j \le N$.

::: figure fig:ser-cauchy-grid {fig=n1-cauchy-product-grid width=0.5}
The point $(i, j)$ stands for the product $a_i b_j$. The term $c_n$ of the Cauchy product is the sum along the diagonal $i + j = n$, which holds $n + 1$ points; the diagonals $c_0, \dots, c_4$ are drawn.
:::

::: theorem thm:cauchy-product (Cauchy product of absolutely convergent series)
Let $\sum_{n=0}^\infty a_n = A$ and $\sum_{n=0}^\infty b_n = B$ converge absolutely. Then their Cauchy product $\sum c_n$ converges absolutely, and $\sum_{n=0}^\infty c_n = AB$.
:::

::: proof
Let $A_N$, $B_N$ and $C_N$ be the partial sums up to the index $N$, and let $\bar A = \sum |a_n|$ and $\bar B = \sum |b_n|$. The product $A_N B_N$ is the sum of $a_i b_j$ over the square $0 \le i, j \le N$, and $C_N$ is the sum over the triangle $i + j \le N$. So $A_N B_N - C_N$ is the sum over the points of the square with $i + j > N$. At each such point, $i > N/2$ or $j > N/2$. So
$$ |A_N B_N - C_N| \le \Bigl(\sum_{i > N/2} |a_i|\Bigr) \bar B + \bar A \Bigl(\sum_{j > N/2} |b_j|\Bigr) . $$
The two tails tend to 0 as $N \to \infty$ by @prop:ser-tail. Since $A_N B_N \to AB$ by @thm:limit-algebra, also $C_N \to AB$.

For absolute convergence, $|c_n| \le \sum_{k=0}^n |a_k| |b_{n-k}|$, so $\sum_{n=0}^N |c_n|$ is at most the sum of $|a_i||b_j|$ over the triangle, which is at most $\bar A \bar B$. By @prop:ser-nonneg-bounded the series $\sum |c_n|$ converges.
:::

::: lean thm:cauchy-product
:::

::: example ex:ser-cauchy-geometric (Two geometric series)
For $|x| < 1$ and $|y| < 1$, the Cauchy product of $\sum x^n$ and $\sum y^n$ has the terms $c_n = \sum_{k=0}^n x^k y^{n-k}$. Both series converge absolutely, so $\sum c_n = \frac{1}{(1 - x)(1 - y)}$. With $y = x$ this is the series $\sum (n + 1)x^n$ of the opening, now proved.
:::

::: example ex:ser-cauchy-exp (The exponential series)
Let $E(x) = \sum_{n=0}^\infty \frac{x^n}{n!}$, which converges absolutely for every real $x$ by the ratio test. The Cauchy product of $E(x)$ and $E(y)$ has the terms
$$ c_n = \sum_{k=0}^n \frac{x^k}{k!} \frac{y^{n-k}}{(n - k)!} = \frac{1}{n!} \sum_{k=0}^n \binom{n}{k} x^k y^{n-k} = \frac{(x + y)^n}{n!} $$
by the binomial theorem. So $E(x)E(y) = E(x + y)$. In Chapter 16 the function $E$ is the exponential function, $E(x) = e^x$, and this identity is the rule $e^x e^y = e^{x+y}$.
:::

::: example ex:ser-cauchy-fails (A product that diverges)
Let $a_n = b_n = \frac{(-1)^n}{\sqrt{n + 1}}$. The series $\sum a_n$ converges by @thm:alternating-series-test, but only conditionally. Its Cauchy product with itself has the terms
$$ c_n = (-1)^n \sum_{k=0}^n \frac{1}{\sqrt{(k + 1)(n - k + 1)}} . $$
The two factors $k + 1$ and $n - k + 1$ have the sum $n + 2$, so their product is at most $\bigl(\frac{n + 2}{2}\bigr)^2$. So each of the $n + 1$ fractions is at least $\frac{2}{n + 2}$, and $|c_n| \ge \frac{2(n + 1)}{n + 2} \ge 1$. The terms do not tend to 0, and the product diverges. Absolute convergence cannot be dropped from both series.
:::

::: remark rem:ser-mertens
Franz Mertens proved in 1875 that it is enough for one of the two series to converge absolutely and the other to converge: then the Cauchy product converges to $AB$ [@mertens1875]. The product may then converge only conditionally. @exr:ser-mertens-check asks for a check of a case.
:::

::: pitfall pit:ser-product-termwise
The product of two series is not the series of the products $a_n b_n$. For $\sum \frac{1}{2^n} = 2$ (from $n = 0$), the series $\sum \frac{1}{2^n}\cdot\frac{1}{2^n} = \sum \frac{1}{4^n}$ has the sum $\tfrac43$, not $4$. The product of two sums must contain all the products $a_i b_j$, not only those with $i = j$.
:::

::: check chk:ser-cauchy-product
1. Write $c_0, c_1, c_2, c_3$ for the Cauchy product of $\sum a_n$ and $\sum b_n$.
2. Find the Cauchy product of $\sum_{n=0}^\infty x^n$ and $\sum_{n=0}^\infty (-x)^n$ for $|x| < 1$, and check it against $\frac{1}{1 - x^2}$.
3. Which products $a_i b_j$ lie in the square $i, j \le 4$ but not in the triangle $i + j \le 4$? How many are there?
:::
