---
title: Vaughan's identity
---

A factor $\Lambda(n)$ is not smooth, so we cannot compare neighboring terms. But $\Lambda(n) = \sum_{d \mid n} \mu(d) \log \frac nd$ (@ex:arf-mangoldt-inversion). For a small divisor $d$ the numbers $m = \frac nd$ fill a long interval, and the sum over $m$ is geometric. For $d$ near $N$ there are only a few $m$, and this method fails. Vaughan's identity replaces the part with large $d$ by a sum with another structure.

## The identity

For an arithmetic function $f$ and a number $U \ge 1$ let $f_{\le U}(n) = f(n)$ for $n \le U$ and 0 for $n > U$, and let $f_{> U} = f - f_{\le U}$.

::: theorem thm:anex-vaughan (Vaughan's identity)
Let $U, V \ge 1$. For every integer $n \ge 1$
$$ \Lambda(n) = \Lambda_{\le U}(n) + \sum_{\substack{d \mid n \\ d \le V}} \mu(d) \log \frac nd - \sum_{\substack{md \mid n \\ m \le U, \ d \le V}} \Lambda(m) \mu(d) + \sum_{\substack{mk = n \\ m > U, \ k > V}} \Lambda(m) \sum_{\substack{d \mid k \\ d > V}} \mu(d) . $$ {#eq:anex-vaughan}
:::

::: proof
Convolution is commutative and associative (@prop:arf-convolution-rules), and $\mu * \mathbf 1 = \delta$, the function with $\delta(1) = 1$ and $\delta(n) = 0$ for $n > 1$. Since $\log = \mathbf 1 * \Lambda_{\le U} + \mathbf 1 * \Lambda_{> U}$, the function $\mu_{\le V} * \log$ is $\mu_{\le V} * \mathbf 1 * \Lambda_{\le U} + \mu_{\le V} * \mathbf 1 * \Lambda_{> U}$. Here $\mu_{\le V} * \mathbf 1 = \delta - \mu_{> V} * \mathbf 1$. So the last term is $\Lambda_{> U} - \mu_{> V} * \mathbf 1 * \Lambda_{> U}$. Solve for $\Lambda_{> U}$ and add $\Lambda_{\le U}$:
$$ \Lambda = \Lambda_{\le U} + \mu_{\le V} * \log - \Lambda_{\le U} * \mu_{\le V} * \mathbf 1 + \Lambda_{> U} * (\mu_{> V} * \mathbf 1) . $$
This is @eq:anex-vaughan. The function $\mu_{> V} * \mathbf 1$ is 0 at every $k \le V$, so in the last sum only $k > V$ occur.
:::

This is **Vaughan's identity**. The numbers $U$ and $V$ are free. For $n > U$ the first term is 0. For $n \le U$ the first term is $\Lambda(n)$, and the other three terms add up to 0. For example, let $U = 3$, $V = 4$ and $n = 25$. The second term is $\log 25$, because the divisor 5 is too large for it. The third is 0, and the fourth is $\Lambda(5) \mu(5) = -\log 5$. The sum is $\log 5 = \Lambda(25)$.

The identity for $\mu$ has a different shape.

::: lemma lem:anex-vaughan-mobius (The identity for the Möbius function)
Let $U, V \ge 1$. For every integer $n \ge 1$
$$ \mu(n) = \mu_{\le U}(n) + \mu_{\le V}(n) - \sum_{\substack{md \mid n \\ m \le U, \ d \le V}} \mu(m) \mu(d) + \sum_{\substack{mk = n \\ m > U, \ k > V}} \mu(m) \sum_{\substack{d \mid k \\ d > V}} \mu(d) . $$ {#eq:anex-vaughan-mobius}
:::

::: proof
Multiply out $(\mu - \mu_{\le U}) * (\mu - \mu_{\le V}) * \mathbf 1$ and use $\mu * \mathbf 1 = \delta$. We get $\mu - \mu_{\le V} - \mu_{\le U} + \mu_{\le U} * \mu_{\le V} * \mathbf 1$. The left side is $\mu_{> U} * (\mu_{> V} * \mathbf 1)$.
:::

There is no logarithm, and for $n > \max(U, V)$ only the last two terms remain.

## Two kinds of sums

Multiply @eq:anex-vaughan by $e(n\alpha)$ and add over $n \le N$. The result is a sum of four sums. The second and the third have the form
$$ \sum_{d \le D} a_d \sum_{m \le N/d} g(m) \, e(dm\alpha) $$ {#eq:anex-type-one}
with $g = \log$ and $D = V$, or with $g = 1$ and $D = UV$. This is a **type I sum**. The fourth sum has the form
$$ \sum_{\substack{mn \le N \\ m > U, \ n > V}} a_m b_n \, e(mn\alpha) $$ {#eq:anex-type-two}
with arbitrary numbers $a_m$ and $b_n$. This is a **type II sum**. Both variables are large. @fig:anex-type-sums shows the two regions.

::: figure fig:anex-type-sums {fig=t3-anex-type-sums width=0.9}
The points under the hyperbola $mn \le N$. Left: in a type I sum the variable $d$ is small, and each row is a long interval in $m$. Right: in a type II sum $m > U$ and $n > V$, and the strips are blocks $M < m \le 2M$.
:::

::: lemma lem:anex-type-one (Type I)
Let $|\alpha - \frac aq| \le \frac{1}{q^2}$ with integers $a$ and $q \ge 1$ and $\gcd(a, q) = 1$. Let $N, D \ge 1$ be integers, and let $a_1, \dots, a_D$ be complex numbers with $|a_d| \le A$. Then
$$ \sum_{d \le D} |a_d| \, \Big|\sum_{m \le N/d} e(dm\alpha) \Big| \le 6A \Big( \frac Nq + D + q \Big) \log 8qD . $$ {#eq:anex-type-one-bound}
With $\log m \; e(dm\alpha)$ in place of $e(dm\alpha)$ the bound gets the factor $2 \log N$.
:::

::: proof
By @lem:anex-geometric the inner sum is at most $\min(\frac Nd, \frac{1}{2 \lVert d\alpha \rVert})$ in absolute value. Use @lem:anex-sum-minima (b) with $X = N$ and $M = D$. For the factor $\log m$ use partial summation. If $|\sum_{m \le y} z_m| \le Z$ for all $y \le Y$, then $|\sum_{m \le Y} z_m \log m| \le 2 Z \log Y$, because $\log m$ grows from 0 to at most $\log Y$.
:::

::: lemma lem:anex-type-two (Type II)
Let $\alpha$, $a$ and $q$ be as in @lem:anex-type-one. Let $M$ and $N$ be integers with $1 \le M \le N$, and let $a_m$ for $M < m \le 2M$ and $b_n$ for $1 \le n \le \frac NM$ be complex numbers. Then
$$ \Big|\sum_{M < m \le 2M} \ \sum_{n \le N/m} a_m b_n \, e(mn\alpha) \Big|^2 \le 3 \sum_m |a_m|^2 \sum_n |b_n|^2 \Big( \frac Nq + M + \frac NM + q \Big) \log 8q . $$ {#eq:anex-type-two-bound}
:::

::: proof
By the Cauchy-Schwarz inequality in $m$ the left side is at most
$$ \sum_m |a_m|^2 \sum_{M < m \le 2M} \Big|\sum_{n \le N/m} b_n \, e(mn\alpha) \Big|^2 = \sum_m |a_m|^2 \sum_{n, n'} b_n \overline{b_{n'}} \sum_{m \in I(n, n')} e(m (n - n') \alpha) . $$
Here $I(n, n')$ is the set of integers with $M < m \le \min(2M, \frac Nn, \frac{N}{n'})$. It is an interval, and this is all that the condition $mn \le N$ does. By @lem:anex-geometric the inner sum is at most $\min(M, \frac{1}{2 \lVert (n - n') \alpha \rVert})$ in absolute value. Now $|b_n b_{n'}| \le \frac12 |b_n|^2 + \frac12 |b_{n'}|^2$, and the bound is symmetric in $n$ and $n'$. So the triple sum is at most
$$ \sum_n |b_n|^2 \cdot \max_n \sum_{n' \le N/M} \min\Big( M, \frac{1}{2 \lVert (n - n') \alpha \rVert} \Big) \le \sum_n |b_n|^2 \Big( \frac{N}{Mq} + 1 \Big) (3M + q \log 8q) $$
by @lem:anex-sum-minima (a). Multiply out and use $\log 8q \ge 1$.
:::

The lemma needs only the mean squares of $a_m$ and $b_n$. But the bound is trivial if $M$ is near 1 or near $N$. This is why we need $m > U$ and $n > V$.

::: pitfall pit:anex-hyperbola-condition
A type II sum is not a product of two sums, because $mn \le N$ connects the variables. In @lem:anex-type-two this only makes an interval shorter. But one cannot drop the condition, or replace it by $n \le \frac NM$ for all $m$ in the block.
:::

The four sums must add up to $\sum_{n \le N} \Lambda(n) e(n\alpha)$, and this is a good test for a program.

::: algorithm alg:anex-vaughan-split (The four parts of a sum over primes)
**Input:** integers $N, U, V \ge 1$ and a real $\alpha$.

1. Compute $\Lambda(n)$ and $\mu(n)$ for $n \le N$ with a sieve.
2. For $d \le V$ add $\mu(d) \log m$ to the second part at $n = dm$, for all $m \le \frac Nd$.
3. For $m \le U$ and $d \le V$ add up $c(r) = \sum_{md = r} \Lambda(m) \mu(d)$. Subtract $c(r)$ from the third part at all multiples of $r$.
4. For $k > V$ let $g(k) = \sum_{d \mid k, \, d > V} \mu(d)$. For $m > U$ add $\Lambda(m) g(k)$ to the fourth part at $n = mk$.
5. The first part is $\Lambda(n)$ for $n \le U$. Multiply each part by $e(n\alpha)$ and add over $n$.

**Output:** four complex numbers with the sum $\sum_{n \le N} \Lambda(n) e(n\alpha)$.
:::

::: check chk:anex-vaughan
1. Find the four terms of @eq:anex-vaughan for $n = 6$ and $U = V = 2$.
2. Which $M$ gives the best bound in @lem:anex-type-two for bounded coefficients?
:::
