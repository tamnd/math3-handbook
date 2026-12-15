---
title: Solutions
---

## Check yourself

::: answer chk:cheb-counting
1. $\pi(50) = 15$. $\theta(12) = \log(2 \cdot 3 \cdot 5 \cdot 7 \cdot 11) = \log 2310$, and $\psi(12) = \log(2^3 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11) = \log 27720$.
2. With $n = 6$: $722, 723, 724, 725, 726$. The least run of five is $24, 25, 26, 27, 28$, between the primes 23 and 29.
3. $\psi(x) - \theta(x)$ is the sum of $\log p$ over the prime powers $p^k \leq x$ with $k \geq 2$. Such a $p$ has $p \leq \sqrt x$, so there are at most $\sqrt x$ of these primes. Each has at most $\log x/\log p$ powers up to $x$, so it contributes at most $\log x$.
:::

::: answer chk:cheb-legendre-formula
1. $33 + 11 + 3 + 1 = 48$. In base 3, $100 = 10201_3$, so $s_3(100) = 4$ and $(100 - 4)/2 = 48$.
2. $v_5(1000!) = 200 + 40 + 8 + 1 = 249$, and $v_2$ is larger, so 249 zeros.
3. $16 + 16 = 10000_2 + 10000_2$ has one carry, so $v_2\binom{32}{16} = 1$. $9 + 9 = 100_3 + 100_3 = 200_3$ has none, so $v_3\binom{18}{9} = 0$.
:::

::: answer chk:cheb-central
1. $184756 = 2^2 \cdot 11 \cdot 13 \cdot 17 \cdot 19$. (1) $2^2 \leq 20$. (2) The primes above $\sqrt{20}$ appear at most once. (3) The primes in $(10, 20]$ are 11, 13, 17 and 19, each once. (4) The prime 7 lies in $(20/3, 10]$ and does not divide.
2. $\binom{2n}{n} = \binom{2n - 1}{n - 1} + \binom{2n - 1}{n} = 2\binom{2n - 1}{n - 1}$, since the two terms are equal by symmetry.
3. Only primes $p \leq 10$ can appear more than once. By Kummer's theorem $v_2 = 3$, $v_3 = 4$, $v_5 = 0$ and $v_7 = 0$. So 2 and 3.
:::

::: answer chk:cheb-bounds
1. For $n = 100$: $7.5 \leq 25 < 86.9$. For $n = 1000$: $50.2 \leq 168 < 579.1$.
2. $\binom{3}{1} = 3 \leq 4$, $\binom{5}{2} = 10 \leq 16$ and $\binom{7}{3} = 35 \leq 64$.
3. $\pi(n)/n < 4/\log n$, and $4/\log n \to 0$.
:::

::: answer chk:cheb-bertrand
1. 11, 101 and 1009.
2. 1259, 2503 and 5003. Each is prime, and $1259 < 1262$, $2503 < 2518$ and $5003 < 5006$.
3. Apply it with $n = 10^{d - 1}$. The prime lies in $(10^{d - 1}, 2 \cdot 10^{d - 1}]$, and these numbers have $d$ digits.
:::

::: answer chk:cheb-reciprocals
1. $\sum_{p \leq 30} 1/p = 1.533$, while $\log \log 30 - 1 = 0.224$ and $\log \log 30 + M = 1.486$.
2. The product is $1/P(x)$, and the proof shows $P(x) > \log x$.
3. Each term is at most $1/n^2$ for $n = p$, and $\sum 1/n^2$ converges.
:::

::: answer chk:cheb-progressions
1. $\Phi_3 = x^2 + x + 1$, $\Phi_6 = x^2 - x + 1$ and $\Phi_8 = x^4 + 1$, of degrees $2 = \varphi(3)$, $2 = \varphi(6)$ and $4 = \varphi(8)$.
2. $\Phi_6(2) = 3$ and $\Phi_6(5) = 21 = 3 \cdot 7$. The prime 7 is $\equiv 1 \pmod 6$. The prime 3 is not, but it divides $n = 6$, and @prop:cheb-cyclotomic-divisors excludes such primes.
3. $P = 4$ and $\Phi_4(4) = 17$, a prime $\equiv 1 \pmod 4$.
:::

## Exercises

::: solution exr:cheb-small-values
$\pi(30) = 10$. $\theta(30) = \log(2 \cdot 3 \cdots 29) = \log 6469693230$. The prime powers $p^k \leq 30$ with $k \geq 2$ are $4, 8, 16, 9, 27, 25$, so $\psi(30) = \log(2^4 \cdot 3^3 \cdot 5^2 \cdot 7 \cdot 11 \cdots 29) = \log 2329089562800$. The least common multiple contains each prime to the highest power at most 30, which is the same product.
:::

::: solution exr:cheb-legendre-guess
For $x = 10^3$, $10^6$ and $10^9$, $x/\log x$ is $145$, $72382$ and $48254942$, and Legendre's formula gives $172$, $78543$ and $50917519$. The true values are 168, 78498 and 50847534. Legendre's formula is closer. At $10^9$ it is $0.14$ percent too large, and $x/\log x$ is $5.1$ percent too small.
:::

::: solution exr:cheb-factorial-zeros
From @chk:cheb-legendre-formula, $1000!$ ends in 249 zeros. Next, $v_7(1000!) = 142 + 20 + 2 = 164$. In base 7, $1000 = 2626_7$, so $s_7(1000) = 16$ and $(1000 - 16)/6 = 164$.
:::

::: solution exr:cheb-legendre-digits
Put $p = 2$ in @thm:cheb-legendre-formula. Since $s_2(n) \geq 1$ for $n \geq 1$, $v_2(n!) \leq n - 1 < n$. Equality $v_2(n!) = n - 1$ means $s_2(n) = 1$, that is, $n$ has a single binary digit 1, so $n$ is a power of 2.
:::

::: solution exr:cheb-kummer-rows
By @prop:cheb-kummer, $\binom{n}{k}$ is odd when $k + (n - k)$ has no carry in base 2. This happens exactly when the binary digits 1 of $k$ are among those of $n$, and then $n - k$ has the others. So the odd entries correspond to the subsets of the $s_2(n)$ digits 1 of $n$, and there are $2^{s_2(n)}$ of them. All entries are odd when $2^{s_2(n)} = n + 1$, that is, $n = 2^m - 1$. Row $30 = 11110_2$ has 16 odd entries, and row $31 = 11111_2$ has 32.
:::

::: solution exr:cheb-central-lower
For $n = 1$ both sides are 2. The ratio of consecutive terms is $\binom{2n + 2}{n + 1}/\binom{2n}{n} = (2n + 1)(2n + 2)/(n + 1)^2 = 2(2n + 1)/(n + 1)$. It suffices that this is at least $4\sqrt n/\sqrt{n + 1}$, that is, $(2n + 1)^2 \geq 4n(n + 1)$, which is $1 \geq 0$. The bound is better than $4^n/(2n)$ by the factor $\sqrt n$.
:::

::: solution exr:cheb-lcm
The exponent of $p$ in $\operatorname{lcm}(1, \dots, n)$ is the largest $k$ with $p^k \leq n$, which is the number of $k \geq 1$ with $p^k \leq n$. So $\log \operatorname{lcm}(1, \dots, n) = \sum_p \sum_{p^k \leq n} \log p = \psi(n)$. By @prop:cheb-central-primes (1), $p^{v_p(N)} \leq 2n$ for $N = \binom{2n}{n}$, so $v_p(N)$ is at most the exponent of $p$ in $\operatorname{lcm}(1, \dots, 2n)$. Hence $N$ divides it, and $\psi(2n) \geq \log N \geq n \log 4 - \log 2n$ by @prop:cheb-central-bounds.
:::

::: solution exr:cheb-theta-pi
By @chk:cheb-counting, $\theta(x) \leq \psi(x) \leq \theta(x) + \sqrt x \log x$, and $\sqrt x \log x / x \to 0$. So $\theta(x)/x \to 1$ if and only if $\psi(x)/x \to 1$. Next, $\theta(x) \leq \pi(x) \log x$. In the other direction, the hint gives
$$
\frac{\theta(x)}{x} \geq (1 - \varepsilon) \Big( \frac{\pi(x) \log x}{x} - \frac{\log x}{x^{\varepsilon}} \Big) ,
$$
and $\log x / x^\varepsilon \to 0$. If $\pi(x) \log x/x \to 1$, then $\limsup \theta(x)/x \leq 1$ and $\liminf \theta(x)/x \geq 1 - \varepsilon$ for every $\varepsilon$, so $\theta(x)/x \to 1$. If $\theta(x)/x \to 1$, then $\liminf \pi(x) \log x/x \geq 1$ and $\limsup \pi(x)\log x/x \leq 1/(1 - \varepsilon)$ for every $\varepsilon$.
:::

::: solution exr:cheb-nth-prime
Write $p = p_k$, so $\pi(p) = k$. The upper bound of @thm:cheb-bounds gives $k < 4p/\log p$. Since $p \geq k$, $p > \frac14 k \log p \geq \frac14 k \log k$. The lower bound gives $k \geq c\, p/\log p$ with $c = \frac12 \log 2$. Since $\log p \leq \sqrt p$, $p/\log p \geq \sqrt p$, so $\sqrt p \leq k/c$ and $\log p \leq 2 \log(k/c)$. Then $p \leq (k/c) \log p \leq (2k/c) \log(k/c)$, and $\log(k/c) \leq \log k + \log(1/c) \leq 3 \log k$ for $k \geq 2$. So $b = 6/c$ works.
:::

::: solution exr:cheb-factorial-square
Write $n = 2m$ or $n = 2m + 1$ with $m \geq 1$. By @thm:cheb-bertrand there is a prime $p$ with $m < p \leq 2m \leq n$. Then $p \geq m + 1 > n/2$, so $2p > n$ and $v_p(n!) = 1$. An exponent 1 is odd, so $n!$ is not a square.
:::

::: solution exr:cheb-harmonic-integer
As in @exr:cheb-factorial-square, there is a prime $p$ with $n/2 < p \leq n$. It is the only multiple of $p$ up to $n$. Let $L = \operatorname{lcm}(1, \dots, n)$, so $v_p(L) = 1$. In $L \cdot H(n) = \sum_{k \leq n} L/k$, every term with $k \neq p$ is a multiple of $p$, and the term $L/p$ is not. So $p \nmid L \cdot H(n)$. If $H(n)$ were an integer, $L \cdot H(n)$ would be a multiple of $L$, hence of $p$.
:::

::: solution exr:cheb-erdos-reciprocals
The numbers $n \leq N$ divisible by $p_i$ number $\lfloor N/p_i \rfloor \leq N/p_i$. Summing over $i > k$, fewer than $N/2$ numbers have such a factor. Every other $n \leq N$ has the form $n = r s^2$ with $r$ squarefree. The factor $r$ is a product of some of $p_1, \dots, p_k$, which gives at most $2^k$ choices, and $s \leq \sqrt N$. So there are at most $2^k \sqrt N$ such $n$. Hence $N < N/2 + 2^k \sqrt N$, that is, $\sqrt N < 2^{k + 1}$. For $N = 4^{k + 1}$ this is false.
:::

::: solution exr:cheb-cyclotomic-compute
$\Phi_8 = x^4 + 1$, $\Phi_9 = x^6 + x^3 + 1$, $\Phi_{10} = x^4 - x^3 + x^2 - x + 1$ and $\Phi_{12} = x^4 - x^2 + 1$. Then $\Phi_3(x^3) = x^6 + x^3 + 1 = \Phi_9(x)$, and $\Phi_5(-x) = x^4 - x^3 + x^2 - x + 1 = \Phi_{10}(x)$.
:::

::: solution exr:cheb-run-proof
For $n = 4$, $P = 4$ gives $\Phi_4(4) = 17$. With the list $\{17\}$, $P = 68$ and $\Phi_4(68) = 4625 = 5^3 \cdot 37$. Both 5 and 37 are $\equiv 1 \pmod 4$ and new. For $n = 3$, $\Phi_3(3) = 13$. For $n = 5$, $\Phi_5(5) = 781 = 11 \cdot 71$, and both are $\equiv 1 \pmod 5$.
:::

::: solution exr:cheb-five-mod-six
Let $p_1, \dots, p_r$ be primes $\equiv 5 \pmod 6$, and let $N = 6 p_1 \cdots p_r - 1$. Then $N \equiv 5 \pmod 6$, so $N$ is odd and not a multiple of 3. Every prime factor of $N$ is $\equiv 1$ or $5 \pmod 6$. If all were $\equiv 1$, then $N \equiv 1$. So some prime factor $q \equiv 5 \pmod 6$, and $q \neq p_i$ since $N \equiv -1 \pmod{p_i}$. For the class $1 \pmod 6$, a number $\equiv 1 \pmod 6$ can be a product of primes $\equiv 5 \pmod 6$, as $25 = 5 \cdot 5$, so no factor of the required class is forced.
:::

::: solution exr:cheb-chebyshev-source
By @ex:arf-mangoldt-inversion, $\log m = \sum_{d \mid m} \Lambda(d)$. So $T(x) = \sum_{m \leq x} \sum_{d \mid m} \Lambda(d)$. Count the pairs $(d, n)$ with $dn \leq x$ by $n$ first, to get $T(x) = \sum_{n \leq x} \psi(x/n)$. Then $U(x) = \sum_n c_n \psi(x/n)$, with $c_n = 1 + [30 \mid n] - [2 \mid n] - [3 \mid n] - [5 \mid n]$. The partial sums of $c_n$ are 0 or 1, and are 1 for $n \leq 5$ and 0 for $n = 6$. Since $\psi(x/n)$ decreases in $n$, summation by parts gives $\psi(x) - \psi(x/6) \leq U(x) \leq \psi(x)$. Stirling's formula gives $T(x) = x \log x - x + O(\log x)$. The terms in $x \log x - x$ cancel, since $1 + \frac{1}{30} - \frac12 - \frac13 - \frac15 = 0$, and the rest is $Ax + O(\log x)$ with $A = 0.92129$. So $\psi(x) \geq U(x) \geq Ax - O(\log x)$. Also $\psi(x) - \psi(x/6) \leq Ax + O(\log x)$. Adding this at $x, x/6, x/36, \dots$ gives $\psi(x) \leq \frac65 Ax + O(\log^2 x)$, and $\frac65 A = 1.10555$ [@chebyshev1852].
:::

::: solution exr:cheb-gaps-compute
$\pi(10^9) = 50847534$, which the test of the package checks in a few seconds. The longest gap below $10^6$ is 114, from 492113 to 492227. The largest ratio is $(1361 - 1327)/1327 = 34/1327 \approx 0.026$. Bertrand allows a ratio up to 1, so the bound is far from sharp in this range.
:::
