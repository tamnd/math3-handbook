---
title: How near an exceptional zero can come
---

## An effective bound

A zero $\beta$ near $1$ makes $L(1, \chi)$ small, since the function has no room to grow between $\beta$ and $1$. By Section 5.4, $L(1, \chi)$ is not too small. So $\beta$ is not too near to $1$.

::: proposition prop:anzr-effective (Effective bound for a real zero)
There is a constant $c_1 > 0$, which one can compute, such that for every real character $\chi \neq \chi_0$ modulo $q$ each real zero $\beta$ of $L(s, \chi)$ satisfies
$$ \beta \le 1 - \frac{c_1}{\sqrt q \, \log^3 q} . $$ {#eq:anzr-effective}
For $q \ge 8$ one can take $c_1 = \frac{1}{355}$.
:::

::: proof
*The derivative.* We show, for $q \ge 8$ and every character $\chi \neq \chi_0$ modulo $q$,
$$ |L'(\sigma, \chi)| \le 3 \log^2 q \qquad \Big( \sigma \ge 1 - \frac{1}{\log q} \Big) . $$ {#eq:anzr-derivative-l}
We have $-L'(\sigma, \chi) = \sum_n \chi(n) \, n^{-\sigma} \log n$. For $n \le q$, $n^{-\sigma} \le \frac1n n^{1/\log q} \le \frac en$. As in the proof of @eq:anzr-pole, the sum of $\frac{\log n}{n}$ over $n \le q$ is at most $\frac12 \log^2 q + \frac1e$. For $n > q$ the function $n^{-\sigma} \log n$ is decreasing, since $\sigma \log q \ge \log q - 1 > 1$. The sums of $\chi(n)$ over intervals are at most $q$ by @eq:anch-trivial-sum. So by partial summation the terms with $n > q$ add at most $q \cdot q^{-\sigma} \log q \le e \log q$. Together this is at most $e \big( \frac12 \log^2 q + \frac1e + \log q \big)$. Divide by $\log^2 q$. The quotient is largest for $q = 8$, and there it is $2.90$.

*The mean value theorem.* Let $q \ge 8$. If $\beta < 1 - \frac{1}{\log q}$, the claim holds. Otherwise $L(1, \chi) = L(1, \chi) - L(\beta, \chi) = (1 - \beta) L'(\xi, \chi)$ for some $\xi$ between $\beta$ and $1$. By @thm:anpr-lower-bound, $L(1, \chi) \ge \frac{1}{16 e^2 \sqrt q \, \log q}$. So
$$ 1 - \beta \ge \frac{1}{16 e^2 \sqrt q \, \log q} \cdot \frac{1}{3 \log^2 q} > \frac{1}{355 \sqrt q \, \log^3 q} . $$
There are finitely many characters with $q < 8$, and $L(1, \chi) \neq 0$ for each. So a smaller $c_1$ works for all $q$.
:::

For $q = 163$ the bound is $1 - \beta \ge 1.67 \cdot 10^{-6}$. In truth $L(\sigma, \chi_{-163})$ has no zero on $[\frac12, 1]$ at all. For large $q$ the bound is far below the width $\frac{c}{\log 2q}$ of the region. Section 8.4 proves a much better one, $1 - \beta \ge C(\varepsilon) q^{-\varepsilon}$ for every $\varepsilon > 0$, but its constant is not effective: the proof gives no way to compute it.

## A world with an exceptional zero

What would we see if $L(s, \chi_1)$ modulo $q$ had a zero $\beta_1$ very near $1$? Chapter 8 proves a formula for the primes in the class $a$ with $\gcd(a, q) = 1$. Its first two terms are
$$ \frac{x}{\varphi(q)} \Big( 1 - \chi_1(a) \frac{x^{\beta_1 - 1}}{\beta_1} \Big) . $$ {#eq:anzr-two-terms}
As long as $x^{\beta_1 - 1}$ is near $1$, the classes with $\chi_1(a) = 1$ get almost no primes, and the classes with $\chi_1(a) = -1$ get twice their share. For $1 - \beta_1 = 10^{-6}$ and $x = 10^{100}$ the number $x^{\beta_1 - 1}$ is $0.99977$. The primes would become equal only after $x = e^{1/(1 - \beta_1)}$, which has $434\,295$ digits.

Small moduli show a weak form of this. The table counts the primes $p \le x$ by the sign of $\chi_{-163}(p)$.

| $x$ | $100$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|
| $\chi_{-163}(p) = -1$ | $17$ | $96$ | $631$ | $4804$ | $39199$ |
| $\chi_{-163}(p) = 1$ | $8$ | $71$ | $597$ | $4787$ | $39298$ |

All primes below $41$ have the sign $-1$, so the products $\prod_p (1 - \chi(p) p^{-1})^{-1}$ begin with small factors, and $L(1, \chi_{-163}) = 0.2461$ is small. But the effect ends early. For a zero very near $1$, almost all primes in a long range would have the sign $-1$. @exr:anzr-small-l-one looks at this from the other side.

::: check chk:anzr-siegel-zero
1. Let $q = 10^6$. Compare the bound of @prop:anzr-effective with $\frac{1}{\log q}$.
2. Why is $L'(\xi, \chi)$ positive in the last proof?
:::
