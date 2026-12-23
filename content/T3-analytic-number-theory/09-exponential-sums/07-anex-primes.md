---
title: Exponential sums over the primes
---

Vinogradov proved the first bound of this kind in 1937, with a complicated sieve. With Vaughan's identity the proof is short.

## The bound

::: theorem thm:anex-vinogradov (Vinogradov's bound, in Vaughan's form)
Let $N \ge 2$ be an integer, and let $|\alpha - \frac aq| \le \frac{1}{q^2}$ with integers $a$ and $q \ge 1$ and $\gcd(a, q) = 1$. Then
$$ \sum_{n \le N} \Lambda(n) \, e(n\alpha) = O\Big( \Big( \frac{N}{\sqrt q} + N^{4/5} + \sqrt{Nq} \Big) \log^4 N \Big) . $$ {#eq:anex-vinogradov}
The same bound holds for $\sum_{p \le N} \log p \; e(p\alpha)$. The constant is absolute.
:::

::: proof
The two sums differ by at most $\sum_{p^j \le N, \, j \ge 2} \log p \le \pi(\sqrt N) \log N = O(\sqrt N)$, by @thm:cheb-bounds. We also use $\sum_{n \le x} \Lambda(n) \le \pi(x) \log x \le 4x$ for $x \ge 2$ from there. If $q > N$, then $\sqrt{Nq} > N$, and this trivial bound is enough. Let $q \le N$. Write $\ell = \log 8N$, so $\ell = O(\log N)$.

Take $U = V = \lfloor N^{2/5} \rfloor$ in @thm:anex-vaughan and let $S_1, S_2, S_3, S_4$ be the four sums.

*Step 1: the short sum.* $|S_1| \le \sum_{n \le U} \Lambda(n) = O(N^{2/5})$.

*Step 2: type I.* In $S_2$ we have $a_d = \mu(d)$, $D = V$ and the weight $\log m$. In $S_3$ write $r = md$. Then $a_r = - \sum \Lambda(m) \mu(d)$ over the pairs with $md = r$, $m \le U$ and $d \le V$. So $|a_r| \le \sum_{m \mid r} \Lambda(m) = \log r$, and $D = UV \le N^{4/5}$. By @lem:anex-type-one
$$ |S_2| + |S_3| = O\Big( \Big( \frac Nq + N^{4/5} + q \Big) \ell^2 \Big) . $$
Since $1 \le q \le N$, we have $\frac Nq \le \frac{N}{\sqrt q}$ and $q \le \sqrt{Nq}$.

*Step 3: the coefficients of type II.* In $S_4$ we have $a_m = \Lambda(m)$ for $m > U$ and $b_k = \sum_{d \mid k, \, d > V} \mu(d)$, which is 0 for $k \le V$. Then $\sum_{M < m \le 2M} \Lambda(m)^2 \le \log(2M) \sum_{m \le 2M} \Lambda(m) = O(M \log 2M)$. Moreover $|b_k| \le \tau(k)$. Let $\tau_4(k)$ be the number of ways to write $k$ as a product of four factors in order. For $k = p^j$ it is $\frac{(j + 1)(j + 2)(j + 3)}{6} \ge (j + 1)^2$ for $j \ge 1$, because $(j + 2)(j + 3) - 6(j + 1) = j(j - 1)$. Both functions are multiplicative, so $\tau(k)^2 \le \tau_4(k)$. For $x \ge 1$
$$ \sum_{k \le x} \tau(k)^2 \le \sum_{k \le x} \tau_4(k) \le \sum_{k_1, k_2, k_3 \le x} \frac{x}{k_1 k_2 k_3} \le x (1 + \log x)^3 . $$

*Step 4: type II.* In $S_4$ we have $U < m \le \frac NV$. Cut this into $O(\log N)$ blocks $M < m \le 2M$ with $M = 2^i U$ and $M < \frac NV$. In the last block put $a_m = 0$ for $m > \frac NV$. By @lem:anex-type-two and Step 3 the square of a block is
$$ O\Big( M \ell \cdot \frac NM \, \ell^3 \cdot \Big( \frac Nq + M + \frac NM + q \Big) \ell \Big) . $$
Here $M$ and $\frac NM$ are $O(N^{3/5})$, since $M \ge U$ and $M < \frac NV$. So the block is
$$ O\Big( \sqrt N \Big( \sqrt{\frac Nq} + N^{3/10} + \sqrt q \Big) \ell^{5/2} \Big) = O\Big( \Big( \frac{N}{\sqrt q} + N^{4/5} + \sqrt{Nq} \Big) \ell^{5/2} \Big) . $$
The sum of the blocks is $O(\log N)$ times as large. So $S_4$ has the factor $\ell^{7/2}$, and this is at most $\ell^4$.
:::

The exponent $\frac45$ comes from the balance of two terms. For $U = V = N^c$ type I costs $N^{2c}$ and type II costs $N^{1 - c/2}$. They are equal for $c = \frac25$.

::: pitfall pit:anex-log-powers
For $N = 10^6$ the number $\log^4 N$ is 36430, and $N^{1/5}$ is 15.8. So the bound is worse than the trivial one, and it becomes better only for very large $N$.
:::

## Small denominators

If $q$ is small, the sum can be large. For $\alpha = \frac13$ all primes $p \neq 3$ have $e(\frac p3) = e(\pm\frac13)$. Both classes have about the same number of primes, so the sum with the weights $\log p$ is near $N \cos \frac{2\pi}{3} = - \frac N2$.

| $\alpha$ | $\frac{1}{N} \lvert \sum_{p \le N} \log p \; e(p\alpha) \rvert$ for $N = 10^6$ | $\frac{\lvert \mu(q) \rvert}{\varphi(q)}$ |
| --- | --- | --- |
| $\frac13$ | 0.4992 | 0.5000 |
| $\frac14$ | 0.0018 | 0 |
| $\frac15$ | 0.2501 | 0.2500 |
| $\sqrt2$ | 0.0008 | |
| $\frac{\sqrt5 - 1}{2}$ | 0.0028 | |

For a rational $\alpha$ the sum depends on the primes in the classes modulo $q$, and for small $q$ we know them by @thm:ansg-siegel-walfisz.

::: lemma lem:anex-small-q (Small denominators)
Let $B \ge 1$. There are constants $c > 0$ and $C$ that depend only on $B$ with this property. Let $N \ge 3$, $1 \le q \le \log^B N$, $\gcd(a, q) = 1$ and $\delta = \beta - \frac aq$. Then
$$ \Big|\sum_{n \le N} \Lambda(n) \, e(n\beta) \Big| \le \frac{N}{\varphi(q)} + C (1 + |\delta| N) N \exp({-c \sqrt{\log N}}) . $$ {#eq:anex-small-q}
:::

::: proof
*Step 1: the fraction.* For $2 \le u \le N$ let $W(u) = \sum_{n \le u} \Lambda(n) e(\frac{an}{q})$. The $n$ with $\gcd(n, q) > 1$ and $\Lambda(n) \neq 0$ are powers of primes that divide $q$. They give at most $\sum_{p \mid q} \log u \le q \log N$. The other $n$ lie in the reduced classes $r$ modulo $q$, so
$$ W(u) = \sum_{\substack{r \bmod q \\ \gcd(r, q) = 1}} e\Big( \frac{ar}{q} \Big) \psi(u; q, r) + O(q \log N) . $$
The sum $\rho$ of the numbers $e(\frac{ar}{q})$ over the reduced classes is the sum of all primitive roots of unity of order $q$. The sum over all $q$-th roots of unity is 0 for $q > 1$, so $\rho = \mu(q)$ by Möbius inversion (@prop:arf-mobius-sum). For $\sqrt N \le u \le N$ and large $N$ we have $q \le \log^{B + 1} u$. @thm:ansg-siegel-walfisz with $A = B + 1$ gives
$$ W(u) = \frac{\mu(q)}{\varphi(q)} u + E(u) , \qquad E(u) = O_B(N \exp( -c \sqrt{\log N})) , $$
where the factor $q$ from the sum over $r$ is absorbed by a smaller $c$. For $u < \sqrt N$ this is trivial.

*Step 2: from $\frac aq$ to $\beta$.* Partial summation with the factor $e(n\delta)$ gives
$$ \sum_{n \le N} \Lambda(n) e(n\beta) = W(N) e(N\delta) - 2\pi i \delta \int_0^N W(u) e(u\delta) \, du . $$
Put $W(u) = \frac{\mu(q)}{\varphi(q)} u + E(u)$. By partial integration the first part gives $\frac{\mu(q)}{\varphi(q)} \int_0^N e(u\delta) \, du$. This is at most $\frac{N}{\varphi(q)}$. The part with $E$ is at most $(1 + 2\pi |\delta| N) \max |E(u)|$.
:::

The constants of @thm:ansg-siegel-walfisz are not effective, so we cannot compute $C$ from the proof. The proof of the next theorem therefore gives no speed.

## Multiples of the primes modulo 1

Let $x_1, x_2, \dots$ be real numbers. They are *uniformly distributed modulo 1* if for all $0 \le c < d \le 1$ the proportion of the $n \le N$ with $c \le \{x_n\} < d$ tends to $d - c$ for $N \to \infty$.

::: lemma lem:anex-weyl-criterion (Weyl's criterion)
The sequence $x_1, x_2, \dots$ is uniformly distributed modulo 1 if and only if for every integer $h \neq 0$
$$ \lim_{N \to \infty} \frac1N \sum_{n = 1}^N e(h x_n) = 0 . $$ {#eq:anex-weyl-criterion}
:::

::: proof
For a function $g$ with period 1 write $m_N(g) = \frac1N \sum_{n \le N} g(x_n)$. Uniform distribution means that $m_N(g) \to \int_0^1 g$ for the periodic indicator function $g$ of each interval $[c, d)$. Then it also holds for step functions. The function $e(hx)$ is a uniform limit of step functions, and $\int_0^1 e(hx) \, dx = 0$. This proves one direction.

Now let @eq:anex-weyl-criterion hold. Then $m_N(g) \to \int_0^1 g$ for all trigonometric polynomials $g$. Let $g$ be continuous with period 1 and $\varepsilon > 0$. By @cor:sw-trigonometric there is a trigonometric polynomial $P$ with $|g - P| \le \varepsilon$. So $|m_N(g) - \int_0^1 g| \le 2\varepsilon + |m_N(P) - \int_0^1 P|$, and this is at most $3\varepsilon$ for large $N$. For the indicator function $g$ of $[c, d)$ there are continuous periodic functions $g^- \le g \le g^+$ with $\int_0^1 (g^+ - g^-) \le \varepsilon$. Then $m_N(g^-) \le m_N(g) \le m_N(g^+)$, and $m_N(g)$ is within $2\varepsilon$ of $\int_0^1 g$ for large $N$.
:::

::: theorem thm:anex-alpha-p (Vinogradov)
Let $\alpha$ be irrational, and let $p_1 < p_2 < \dots$ be the primes. Then the numbers $p_1 \alpha, p_2 \alpha, \dots$ are uniformly distributed modulo 1.
:::

::: proof
Let $h \neq 0$ be an integer and $\beta = h\alpha$. This is irrational. We show that $S(N) = \sum_{n \le N} \Lambda(n) e(n\beta)$ is $o(N)$.

*Step 1: a fraction.* Let $L = \log N$ and $Q = \lfloor N L^{-10} \rfloor$, for large $N$. By @prop:cfr-dirichlet there are integers $a$ and $q$ with $1 \le q \le Q$ and $|\beta - \frac aq| < \frac{1}{qQ} \le \frac{1}{q^2}$. We may cancel common factors, because this only makes $q$ smaller. Put $\delta = \beta - \frac aq$.

*Step 2: large $q$.* If $q > L^{10}$, then @thm:anex-vinogradov gives $S(N) = O(N L^{-5} L^4 + N^{4/5} L^4) = O(\frac NL)$.

*Step 3: small $q$.* If $q \le L^{10}$, then $|\delta| N \le \frac NQ \le 2 L^{10}$. @lem:anex-small-q with $B = 10$ gives $|S(N)| \le \frac{N}{\varphi(q)} + o(N)$. Now $q = q(N)$ depends on $N$. For $N \to \infty$ we have $|\beta - \frac aq| \to 0$. Since $\beta$ is irrational, it has a positive distance from the fractions with denominators up to any given bound. So $q(N) \to \infty$ in this case. Also $\varphi(q) \to \infty$ for $q \to \infty$: if $\varphi(q) \le T$, then the primes in $q$ are at most $T + 1$, and their exponents are bounded. So $\frac{N}{\varphi(q)} = o(N)$.

*Step 4: from the weights to the primes.* Let $\vartheta(u) = \sum_{p \le u} \log p \; e(p\beta)$. This is $S(u) + O(\sqrt u)$, so it is $o(u)$. By partial summation
$$ \sum_{p \le N} e(p\beta) = \frac{\vartheta(N)}{\log N} + \int_2^N \frac{\vartheta(u)}{u \log^2 u} \, du = o\Big( \frac{N}{\log N} \Big) . $$
There are about $\frac{N}{\log N}$ primes up to $N$. So the means of $e(h p_n \alpha)$ tend to 0, and @lem:anex-weyl-criterion finishes the proof.
:::

::: example ex:anex-prime-points (Primes up to a million)
There are 78498 primes $p \le 10^6$. For $\alpha = \sqrt 2$ the proportion of them with $c \le \{p\alpha\} < d$ differs from $d - c$ by at most 0.0025, for all $c$ and $d$.
:::

Vinogradov's theorem on sums of three primes also starts from @thm:anex-vinogradov. The volume on the circle method (T19) proves it.

::: check chk:anex-primes
1. What does @thm:anex-vinogradov say for $q = 1$?
2. Which step in the proof of @thm:anex-alpha-p is not effective?
:::
