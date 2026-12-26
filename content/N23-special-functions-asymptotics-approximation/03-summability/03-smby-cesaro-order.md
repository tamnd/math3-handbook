---
title: Cesàro means of every order
---

## The definition

The Cesàro means do not sum $1 - 2 + 3 - 4 + \cdots$, but they come closer: they have the limit points $\frac12$ and $0$, and the mean of these is $\frac14$. So we take means again. There are two ways to do this. One is to take the means of the means, and this is the method of Hölder. The other one works with repeated sums and divides only at the end. It gives simpler formulas, and it makes sense for orders that are not integers.

For a real number $k$ and an integer $n \ge 0$ let
$$ A_n^k = \frac{(k + 1)(k + 2) \cdots (k + n)}{n!} = \frac{(k + 1)_n}{n!} , \qquad A_0^k = 1 . $$ {#eq:smby-binomials}
Here $(s)_n = s (s + 1) \cdots (s + n - 1)$. The upper index $k$ is not a power. For an integer $k \ge 0$ this is the binomial coefficient $\binom{n + k}{k}$, so $A_n^0 = 1$ and $A_n^1 = n + 1$. For $k > -1$ all factors are positive, so $A_n^k > 0$. The binomial series (@prop:cps-binomial) says that
$$ \sum_{n=0}^{\infty} A_n^k x^n = (1 - x)^{-k-1} , \qquad |x| < 1 , $$ {#eq:smby-generating}
because $\binom{-k-1}{n} (-1)^n = A_n^k$. We multiply two of these series with @thm:cauchy-product and compare the coefficients:
$$ \sum_{j=0}^{n} A_{n-j}^{a} A_j^{b} = A_n^{a + b + 1} , \qquad a, b \in \mathbb{R} . $$ {#eq:smby-convolution}
For the size of these numbers we use Gauss's limit @eq:gz-gauss at $z = k + 1$. It gives
$$ A_n^k \sim \frac{n^k}{\Gamma(k + 1)} , \qquad n \to \infty , \quad k \ne -1, -2, \dots $$ {#eq:smby-binomial-size}

::: definition def:smby-cesaro-order (Cesàro means of order k) {lean="none: Mathlib has only the Cesàro means of order 1"}
Let $k > -1$ be a real number. The **Cesàro mean of order $k$** of the series $\sum a_n$ is
$$ \sigma_n^k = \frac{1}{A_n^k} \sum_{j=0}^{n} A_{n-j}^k a_j . $$ {#eq:smby-cesaro-order}
The series is *summable $(C, k)$* to $s$ if $\sigma_n^k \to s$ as $n \to \infty$.
:::

The index $k$ in $\sigma_n^k$ is the order and not a power. We write $S_n^k = \sum_{j \le n} A_{n-j}^k a_j$ for the numerator, so $S_n^0 = s_n$ is the partial sum. The generating function shows what the numerators do. If $\sum a_n x^n$ converges for small $|x|$, then
$$ \sum_{n=0}^{\infty} S_n^k x^n = (1 - x)^{-k-1} \sum_{n=0}^{\infty} a_n x^n . $$ {#eq:smby-numerators}
So one more factor $(1 - x)^{-1}$ means one more summation: $S_n^{k+1} = S_0^k + S_1^k + \dots + S_n^k$. This is @eq:smby-convolution with $a = 0$ and $b = k$. With $a = k - 1$ and $b = 0$ it gives the mean as a mean of the partial sums:
$$ \sigma_n^k = \frac{1}{A_n^k} \sum_{j=0}^{n} A_{n-j}^{k-1} s_j . $$ {#eq:smby-cesaro-partial}
For $k = 0$ the mean is $s_n$, so $(C, 0)$ is convergence. For $k = 1$ it is the usual [[cesaro-mean]].

::: example ex:smby-orders (Orders 1 and 2 for 1 - 2 + 3 - 4 + ...)
The partial sums are $1, -1, 2, -2, 3, -3, \dots$ Their sums are $S_n^1 = 1, 0, 2, 0, 3, 0, \dots$ So $S_n^2$ is $1 + 2 + \dots + (m + 1)$ with $m = \lfloor \frac n2 \rfloor$, and
$$ \sigma_n^2 = \frac{(m + 1)(m + 2)}{2} \cdot \frac{2}{(n + 1)(n + 2)} = \frac{(m + 1)(m + 2)}{(n + 1)(n + 2)} \to \frac14 . $$
The series is summable $(C, 2)$ to $\frac14$, the number that we found with Abel's means. With 999 terms ($n = 998$) the mean of order 1 is $\frac{500}{999} = 0.5005$, and the mean of order 2 is $\frac{250500}{999000} = 0.25075$. With 1000 terms the two numbers are $0$ and $\frac{250500}{1001000} = 0.25025$. @fig:smby-orders shows the means of the orders 0 to 3.
:::

::: figure fig:smby-orders {fig=n23-smby-orders width=1}
The means $\sigma_n^k$ of $1 - 2 + 3 - 4 + \cdots$ for $0 \le n \le 30$, with (a) $k = 0$, (b) $k = 1$, (c) $k = 2$ and (d) $k = 3$. The partial sums in (a) grow, and the picture shows those with $|s_n| \le 3$. The means of order 1 have the two limit points $0$ and $\frac12$. The means of orders 2 and 3 tend to $\frac14$ (dashed line).
:::

## A larger order sums more

::: theorem thm:smby-cesaro-inclusion (Inclusion of the orders) {lean="none: Mathlib has only the Cesàro means of order 1"}
Let $-1 < k < l$. If a series is summable $(C, k)$ to $s$, then it is summable $(C, l)$ to $s$.
:::

::: proof
By @eq:smby-convolution with $a = l - k - 1$ and $b = k$ we have $S_n^l = \sum_{j \le n} A_{n-j}^{l-k-1} S_j^k$. This is a comparison of coefficients in $(1 - x)^{-l-1} = (1 - x)^{-(l-k)} (1 - x)^{-k-1}$, and it is true for each sequence $(a_n)$, because $S_n^l$ depends only on $a_0, \dots, a_n$. With $S_j^k = A_j^k \sigma_j^k$ we get
$$ \sigma_n^l = \sum_{j=0}^{n} c_{nj} \, \sigma_j^k , \qquad c_{nj} = \frac{A_{n-j}^{l-k-1} A_j^k}{A_n^l} . $$ {#eq:smby-order-change}
We check the conditions of @thm:smby-silverman-toeplitz for this triangular matrix. Since $l - k - 1 > -1$ and $k > -1$, all $c_{nj}$ are positive. Their sum over $j$ is 1 by @eq:smby-convolution. This is conditions 1 and 3. For fixed $j$ and $n \to \infty$, @eq:smby-binomial-size gives
$$ c_{nj} \sim A_j^k \, \frac{\Gamma(l + 1)}{\Gamma(l - k)} \cdot \frac{(n - j)^{l-k-1}}{n^l} , $$
and this is of the size $n^{-k-1}$. It tends to 0, because $k > -1$, also when $l < 1$ or $k < 0$. So the matrix is regular, and $\sigma_n^l \to s$.
:::

With $k = 0$ the theorem says that $(C, l)$ is regular for each $l > 0$. For $-1 < k < 0$ it goes the other way: a series that is summable $(C, k)$ converges, but not every convergent series is summable $(C, k)$. Indeed the weight of $s_n$ in @eq:smby-cesaro-partial is $\frac{1}{A_n^k}$. It tends to infinity, because $A_n^k \to 0$ for $k < 0$. So condition 1 of @thm:smby-silverman-toeplitz fails.

## Cesàro means and Abel's limit

N8 shows that the usual Cesàro means and Abel's means agree (@prop:fejr-cesaro-abel). The same is true for each order.

::: theorem thm:smby-cesaro-abel (Cesàro of any order implies Abel) {lean="none: Mathlib has only the Cesàro means of order 1"}
Let $k > -1$, and let $\sum a_n$ be summable $(C, k)$ to $s$. Then $\sum a_n x^n$ converges absolutely for $|x| < 1$, and its sum tends to $s$ as $x \to 1-$.
:::

::: proof
*Convergence.* The means $\sigma_n^k$ converge, so they are bounded, and $|S_n^k| \le C A_n^k$ for a constant $C$. By @eq:smby-generating the series $g(x) = \sum S_n^k x^n$ converges absolutely for $|x| < 1$. We multiply it with the series of $(1 - x)^{k+1} = \sum A_n^{-k-2} x^n$, which also converges absolutely. The coefficient of $x^n$ in the product is $\sum_{j \le n} A_{n-j}^{-k-2} S_j^k$. By @eq:smby-convolution this is $\sum_{i \le n} A_{n-i}^{-1} a_i = a_n$, since $A_0^{-1} = 1$ and $A_m^{-1} = 0$ for $m \ge 1$. By @thm:cauchy-product, $\sum a_n x^n$ converges absolutely, and
$$ \sum_{n=0}^{\infty} a_n x^n = (1 - x)^{k+1} \sum_{n=0}^{\infty} S_n^k x^n , \qquad |x| < 1 . $$ {#eq:smby-abel-cesaro}

*The limit.* Let $0 < x < 1$. By @eq:smby-generating, $1 = (1 - x)^{k+1} \sum A_n^k x^n$, with the positive real power. So
$$ \sum_{n=0}^{\infty} a_n x^n - s = \sum_{n=0}^{\infty} w_n(x) (\sigma_n^k - s) , \qquad w_n(x) = (1 - x)^{k+1} A_n^k x^n . $$
The weights $w_n(x)$ are positive with the sum 1. For fixed $n$ they tend to 0 as $x \to 1-$, because $k + 1 > 0$. For each sequence $x_m \to 1$ in $(0, 1)$ the matrix $(w_n(x_m))_{m, n}$ satisfies conditions 1 and 2 of @thm:smby-silverman-toeplitz, and $\sigma_n^k - s$ is a null sequence. So the sum tends to 0.
:::

So Abel's method is stronger than all the methods $(C, k)$ together. It is strictly stronger: @exr:smby-abel-not-cesaro has a series with an Abel sum that is summable $(C, k)$ for no $k$. The next result gives a quick test for such a claim.

::: proposition prop:smby-cesaro-growth (The size of the terms) {lean="none: Mathlib has only the Cesàro means of order 1"}
Let $k \ge 0$ be an integer. If $\sum a_n$ is summable $(C, k)$, then $a_n = o(n^k)$ as $n \to \infty$.
:::

::: proof
Let $s$ be the sum, and write $S_n^k = A_n^k (s + \varepsilon_n)$ with $\varepsilon_n \to 0$. In the last proof we saw that $a_n = \sum_{j=0}^{n} A_j^{-k-2} S_{n-j}^k$. Here $A_j^{-k-2} = (-1)^j \binom{k+1}{j}$, and this is 0 for $j > k + 1$. So for $n \ge k + 1$
$$ a_n = s \sum_{j=0}^{k+1} (-1)^j \binom{k + 1}{j} A_{n-j}^k + \sum_{j=0}^{k+1} (-1)^j \binom{k + 1}{j} A_{n-j}^k \, \varepsilon_{n-j} . $$
The first sum is $\sum_j A_j^{-k-2} A_{n-j}^k = A_n^{-1} = 0$ by @eq:smby-convolution. The second sum has $k + 2$ terms. Each is a constant times $A_{n-j}^k \, \varepsilon_{n-j}$, and $A_{n-j}^k \le A_n^k = O(n^k)$. So each is $o(n^k)$.
:::

For $k = 0$ this is the well-known fact that the terms of a convergent series tend to 0. For $k = 1$ it gives a new proof that $\sum (-1)^n (n + 1)$ is not summable $(C, 1)$, because $n + 1$ is not $o(n)$. In general $\sum (-1)^n (n + 1)^m$ with an integer $m \ge 0$ is not summable $(C, m)$.

::: pitfall pit:smby-growth-converse (Small terms are not enough)
The condition $a_n = o(n^k)$ is necessary and not sufficient. The series $\sum \frac{1}{n + 1}$ has terms that tend to 0, and it is summable $(C, k)$ for no $k$. By @thm:smby-cesaro-abel it would have an Abel sum, but $\sum \frac{x^n}{n + 1} = \frac1x \ln \frac{1}{1 - x} \to \infty$ as $x \to 1-$.
:::

::: check chk:smby-cesaro-order
1. Compute $A_n^{1/2}$ for $n = 0, 1, 2, 3$, and check @eq:smby-convolution for $a = b = -\frac12$ and $n = 2$.
2. A series is summable $(C, \frac12)$. What do @thm:smby-cesaro-inclusion and @prop:smby-cesaro-growth say about its terms?
3. Why do we need $k > -1$ in the proof of @thm:smby-cesaro-abel, and where does it enter?
:::
