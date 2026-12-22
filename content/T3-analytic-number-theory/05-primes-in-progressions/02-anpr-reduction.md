---
title: One question about one point
---

Let $\chi$ be the character modulo 5 with $\chi(2) = i$. The four characters modulo 5 are $\chi_0$, $\chi$, $\chi_5 = \chi^2$ and $\bar\chi$. The function
$$ \frac14 \big( \chi_0(n) - i \chi(n) - \chi_5(n) + i \bar\chi(n) \big) $$ {#eq:anpr-detector}
is 1 for $n \equiv 2$ and 0 for all other $n$. For $n \equiv 3$ we have $\chi(3) = -i$ and $\chi_5(3) = -1$, and the sum is $\frac14 (1 - 1 + 1 - 1) = 0$. So the sum of $p^{-s}$ over the primes $p \equiv 2 \pmod 5$ is a combination of four sums $\sum_p \chi(p) p^{-s}$. We now compare such a sum with $\log L(s, \chi)$.

## The logarithm

The values of $L(s, \chi)$ are complex numbers, and a complex number has many logarithms. So we do not take a logarithm of the value. We define one by a series.

::: lemma lem:anpr-log-l (The logarithm of an L-function)
Let $\chi$ be a character modulo $q$ and let $\sigma > 1$. Define
$$ \log L(s, \chi) = \sum_p \sum_{k = 1}^\infty \frac{\chi(p)^k}{k \, p^{ks}} . $$ {#eq:anpr-log-l}

1. The double series converges absolutely, and $e^{\log L(s, \chi)} = L(s, \chi)$.
2. $\log L(s, \chi) = \sum_p \chi(p) p^{-s} + R(s, \chi)$ with $|R(s, \chi)| \le \frac12$.

The bound in part 2 holds for all $q$, all $\chi$ and all $s$ with $\sigma > 1$.
:::

::: proof
The sum of the absolute values is at most $\sum_p \sum_k p^{-k\sigma} \le \sum_{n \ge 2} n^{-\sigma}$, because the numbers $p^k$ are different. This is finite. For one prime let $z = \chi(p) p^{-s}$. Then $|z| < 1$ and $e^{\sum_k z^k / k} = \frac{1}{1 - z}$. The exponential function is continuous, so $e^{\log L(s, \chi)}$ is the limit of the products of $(1 - \chi(p) p^{-s})^{-1}$ over the primes $p \le y$. By @prop:anch-l-basic this limit is $L(s, \chi)$.

For part 2, the terms with $k \ge 2$ have the sum
$$ |R(s, \chi)| \le \sum_p \sum_{k \ge 2} \frac{1}{2 p^k} = \frac12 \sum_p \frac{1}{p (p - 1)} \le \frac12 \sum_{n \ge 2} \frac{1}{n (n - 1)} = \frac12 . $$
:::

The table has the real parts for three characters modulo 5, and @fig:anpr-log-l has the curves. The values for $\bar\chi$ are the conjugates of those for $\chi$.

| $s$ | $\log\frac{1}{s - 1}$ | $\log L(s, \chi_0)$ | $\sum \frac{\chi_0(p)}{p^s}$ | $\operatorname{Re} \log L(s, \chi)$ | $\operatorname{Re} \sum \frac{\chi(p)}{p^s}$ | $\log L(s, \chi_5)$ | $\sum \frac{\chi_5(p)}{p^s}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $1.1$ | $2.303$ | $2.173$ | $1.939$ | $-0.103$ | $0.044$ | $-0.765$ | $-0.901$ |
| $1.01$ | $4.605$ | $4.392$ | $4.106$ | $-0.117$ | $0.054$ | $-0.835$ | $-0.996$ |
| $1.001$ | $6.908$ | $6.686$ | $6.394$ | $-0.118$ | $0.055$ | $-0.842$ | $-1.007$ |

Only the columns of $\chi_0$ grow. They follow $\log \frac{1}{s - 1}$ with a bounded difference.

::: figure fig:anpr-log-l {fig=t3-anpr-log-l width=0.85}
The real part of $\log L(s, \chi)$ for the characters modulo 5 and $1 < s \le 2$. The curve of $\chi_0$ (solid) goes to infinity at $s = 1$. The curves of $\chi$ and $\bar\chi$ (dashed, the same real part) and of $\chi_5$ (dotted) have a finite limit.
:::

## The reduction

::: proposition prop:anpr-reduction (Everything depends on the point 1)
Let $q \ge 1$, and suppose that $L(1, \chi) \ne 0$ for every character $\chi \ne \chi_0$ modulo $q$. Then for $\gcd(a, q) = 1$ and $1 < s \le 2$
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1}{\varphi(q)} \log \frac{1}{s - 1} + O_q(1) . $$ {#eq:anpr-reduction}
So the class $a$ modulo $q$ contains infinitely many primes.
:::

::: proof
By @eq:anch-class-sum with $c_p = p^{-s}$ and by part 2 of @lem:anpr-log-l
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_p \frac{\chi(p)}{p^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \log L(s, \chi) + R , \qquad |R| \le \frac12 . $$

*The principal character.* Here $L(s, \chi_0) = \zeta(s) \prod_{p \mid q} (1 - p^{-s})$ is positive, so its logarithm @eq:anpr-log-l is the real one. The function $(s - 1)\, \zeta(s)$ is continuous and positive on $[1, 2]$, with the value 1 at $s = 1$. The finite product lies between $\frac{\varphi(q)}{q}$ and 1. So $\log L(s, \chi_0) = \log \frac{1}{s - 1} + O_q(1)$, and $\overline{\chi_0(a)} = 1$.

*The other characters.* Let $\chi \ne \chi_0$. By @prop:anch-l-basic, $L(s, \chi)$ is holomorphic for $\sigma > 0$, and it is not zero for $s > 1$. By the hypothesis it is not zero at $s = 1$. So the quotient $\frac{L'(s, \chi)}{L(s, \chi)}$ is continuous on $[1, 2]$ and bounded there. Let
$$ G(s) = \log L(2, \chi) - \int_s^2 \frac{L'(u, \chi)}{L(u, \chi)} \, du \qquad (1 \le s \le 2) . $$
Then $e^{-G(s)} L(s, \chi)$ has the derivative 0, and at $s = 2$ it is 1. So $e^{G(s)} = L(s, \chi)$. For $1 < s \le 2$ the difference $\log L(s, \chi) - G(s)$ is a continuous function with values in $2\pi i\, \mathbb{Z}$, and it is 0 at $s = 2$. So it is 0 everywhere, and $\log L(s, \chi) = G(s)$ is bounded for $1 < s \le 2$. This proves @eq:anpr-reduction.

If the class had only finitely many primes, the left side would stay bounded for $s \to 1$. But the right side tends to infinity.
:::

So Dirichlet's theorem is a question about $\varphi(q) - 1$ numbers. We know from Chapter 4 that $L(1, \chi)$ is a convergent series, and that no factor of the Euler product is 0. But the Euler product does not converge absolutely at $s = 1$, and a product of nonzero factors can tend to 0.

::: check chk:anpr-reduction
1. Write the function that is 1 for $n \equiv 1 \pmod 4$ and 0 for other $n$ with the two characters modulo 4.
2. In @lem:anpr-log-l, why does the bound $\frac12$ not depend on $q$?
3. Where does the proof of @prop:anpr-reduction use that $L(1, \chi)$ is not zero?
:::
