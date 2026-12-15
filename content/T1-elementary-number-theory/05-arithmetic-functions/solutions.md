---
title: Solutions
---

## Check yourself

::: answer chk:arf-functions
1. $30 = 2 \cdot 3 \cdot 5$ gives $\tau = 8$, $\sigma = 3 \cdot 4 \cdot 6 = 72$, $\mu = \lambda = -1$. $32 = 2^5$ gives $\tau = 6$, $\sigma = 63$, $\mu = 0$, $\lambda = -1$. $45 = 3^2 \cdot 5$ gives $\tau = 6$, $\sigma = 13 \cdot 6 = 78$, $\mu = 0$, $\lambda = -1$.
2. For a product of $k$ distinct primes, $\Omega(n) = k$, so $\lambda(n) = (-1)^k = \mu(n)$. And $\mu(n) \neq 0$ exactly when $n$ is squarefree.
3. For $n = 1$ and for the primes. For $p^a$ with $a \geq 2$, $\Lambda = \log p < \log n$; otherwise $\Lambda(n) = 0 < \log n$.
:::

::: answer chk:arf-multiplicative
1. $1000 = 2^3 \cdot 5^3$, so $\tau(1000) = 4 \cdot 4 = 16$ and $\sigma(1000) = 15 \cdot 156 = 2340$. $\sigma_2(12) = (1 + 4 + 16)(1 + 9) = 210$.
2. Yes, since $\omega(mn) = \omega(m) + \omega(n)$ for coprime $m$ and $n$. It is not completely multiplicative: $f(4) = 2$ but $f(2)^2 = 4$.
3. The sum is multiplicative by @thm:arf-multiplicative-sum, and at $p^a$ it is $1 + 1 = 2$.
:::

::: answer chk:arf-perfect
1. $496 = 2^4 \cdot 31$ gives $\sigma = 31 \cdot 32 = 992 = 2 \cdot 496$. $8128 = 2^6 \cdot 127$ gives $\sigma = 127 \cdot 128 = 16256 = 2 \cdot 8128$.
2. $2^3 - 1 = 7$ and $2^5 - 1 = 31$ divide $2^{15} - 1$; 7 and $2^7 - 1 = 127$ divide $2^{21} - 1$.
3. The proof shows that $m$ is the prime $2^k - 1$. So $m = 3$, $k = 2$, and $n = 6$ is the only case.
:::

::: answer chk:arf-convolution
1. $(\mathrm{id} * \mathrm{id})(n) = \sum_{d \mid n} d \cdot (n/d) = n \, \tau(n)$, so the value at 12 is $12 \cdot 6 = 72$.
2. $g(n) = -\sum_{d \mid n, d < n} g(d)$ gives $1, -1, -1, 0, -1, 1$, the values of $\mu$.
3. Take $f = \varepsilon$ and $g(n) = n + 1$. Then $f * g = g$ is not multiplicative.
:::

::: answer chk:arf-mobius
1. The first sum is 0, since $60 > 1$. The second is $(\mu * \mathrm{id})(60) = \varphi(60) = 16$ by @prop:arf-phi-mobius.
2. $P_2(6) = 2^6 - 2^3 - 2^2 + 2 = 54$, so there are $54/6 = 9$ primitive necklaces. As least rotations they are $000001$, $000011$, $000101$, $000111$, $001011$, $001101$, $001111$, $010111$ and $011111$.
3. $N_5(2) = (25 - 5)/2 = 10$ and $N_3(3) = (27 - 3)/3 = 8$.
:::

::: answer chk:arf-averages
1. The values of $\tau$ for $n = 1, \dots, 10$ are $1, 2, 2, 3, 2, 4, 2, 4, 3, 4$, with sum $D(10) = 27$. With $s = 3$: $2(10 + 5 + 3) - 9 = 27$.
2. $10 \log 10 = 23.03\ldots$, so the bounds are $13.03\ldots < 27 \leq 33.03\ldots$.
3. $\Phi(10) = 1 + 1 + 2 + 2 + 4 + 2 + 6 + 4 + 6 + 4 = 32$ and $C(10) = 63$. So $C(10)/100 = 0.63$, against $6/\pi^2 = 0.6079\ldots$.
:::

## Exercises

::: solution exr:arf-compute
$210 = 2 \cdot 3 \cdot 5 \cdot 7$: $\tau = 16$, $\sigma = 3 \cdot 4 \cdot 6 \cdot 8 = 576$, $\varphi = 1 \cdot 2 \cdot 4 \cdot 6 = 48$, $\mu = 1$.

$1024 = 2^{10}$: $\tau = 11$, $\sigma = 2^{11} - 1 = 2047$, $\varphi = 512$, $\mu = 0$.

$2025 = 3^4 \cdot 5^2$: $\tau = 5 \cdot 3 = 15$, $\sigma = 121 \cdot 31 = 3751$, $\varphi = 54 \cdot 20 = 1080$, $\mu = 0$.
:::

::: solution exr:arf-sigma-odd
Since $\sigma$ is multiplicative, $\sigma(n)$ is odd exactly when each factor $\sigma(p^a)$ is odd. $\sigma(2^a) = 2^{a+1} - 1$ is odd. For odd $p$, $\sigma(p^a)$ is a sum of $a + 1$ odd terms, odd exactly when $a$ is even. So $\sigma(n)$ is odd exactly when $n = 2^b m^2$ with $m$ odd: a square for even $b$, twice a square for odd $b$.
:::

::: solution exr:arf-convolution-12
For $(\mu * \tau)(12)$ the terms $\mu(d) \tau(12/d)$ for $d = 1, 2, 3, 4, 6, 12$ are $6, -4, -3, 0, 2, 0$, with sum 1. This agrees with $\mu * \tau = \mu * \mathbf{1} * \mathbf{1} = \mathbf{1}$. For $(\varphi * \sigma)(12)$ the terms are $28, 12, 14, 8, 6, 4$, with sum 72. Indeed $\varphi * \sigma = \varphi * \mathbf{1} * \mathrm{id} = \mathrm{id} * \mathrm{id}$, which is $n \tau(n)$, with values 12 at 4 and 6 at 3.
:::

::: solution exr:arf-amicable
Since $k \geq 2$, the primes $p$ and $q$ are odd and different from $r$, so the formulas of @prop:arf-tau-sigma-formulas apply. With $p + 1 = 3 \cdot 2^{k-1}$, $q + 1 = 3 \cdot 2^k$ and $r + 1 = 9 \cdot 2^{2k-1}$,
$$
\sigma(2^k p q) = (2^{k+1} - 1) \cdot 9 \cdot 2^{2k-1} = \sigma(2^k r) .
$$
Expanding, $pq + r = 9 \cdot 2^{2k} - 9 \cdot 2^{k-1} = 9 \cdot 2^{k-1}(2^{k+1} - 1)$, so $2^k p q + 2^k r$ is this common value of $\sigma$.

For $k = 2$: $p = 5$, $q = 11$, $r = 71$, the pair $(220, 284)$. For $k = 4$: $p = 23$, $q = 47$, $r = 1151$, the pair $(17296, 18416)$. For $k = 3$: $p = 11$ and $q = 23$ are prime, but $r = 287 = 7 \cdot 41$ is not.
:::

::: solution exr:arf-inverse-completely
Suppose $f$ is completely multiplicative. Then $f(d) f(n/d) = f(n)$, so
$$
(f * \mu f)(n) = \sum_{d \mid n} f(d) \, \mu(n/d) f(n/d) = f(n) \sum_{d \mid n} \mu(n/d) = f(n) \, \varepsilon(n) = \varepsilon(n) .
$$
Conversely, if $f * \mu f = \varepsilon$, then at $p^a$ only two terms survive: $f(p^a) - f(p^{a-1}) f(p) = 0$. By induction $f(p^a) = f(p)^a$, so $f$ is completely multiplicative. Finally $\lambda^{-1} = \mu \lambda = \mu^2$, since $\lambda = \mu$ where $\mu \neq 0$.
:::

::: solution exr:arf-liouville-sum
The sum is $(\lambda * \mathbf{1})(n)$, a multiplicative function. At $p^a$ it is $1 - 1 + 1 - \dots + (-1)^a$, which is 1 for even $a$ and 0 for odd $a$. So the product is 1 when every exponent in $n$ is even, that is, when $n$ is a square, and 0 otherwise.
:::

::: solution exr:arf-tau-bound
Pair each divisor $d < \sqrt{n}$ with $n/d > \sqrt{n}$. There are fewer than $\sqrt{n}$ such pairs, plus the divisor $\sqrt{n}$ when $n$ is a square, so $\tau(n) < 2\sqrt{n}$.

$\tau(n)/n^{1/3}$ is the product of $(a + 1)/p^{a/3}$ over the $p^a$ in $n$. For $p \geq 8$, $p^{a/3} \geq 2^a \geq a + 1$. The largest factors for $p = 2, 3, 5, 7$ are $2$, $3/9^{1/3} < 1.45$, $2/5^{1/3} < 1.17$ and $2/7^{1/3} < 1.05$, with product less than 4. So $\tau(n) \leq 4n^{1/3} \leq \sqrt{n}$ for $n \geq 4^6 = 4096$. The search finds 52 values of $n$ with $\tau(n) > \sqrt{n}$, the largest $1260$.
:::

::: solution exr:arf-even-perfect-digits
By @thm:arf-euclid-euler and @prop:arf-mersenne-prime-exponent, $n = 2^{p-1}(2^p - 1)$ with $p$ prime.

1. $p = 2$ gives 6. The last digits of $2^j$ cycle through $2, 4, 8, 6$. For $p \equiv 1 \pmod 4$, $n$ ends like $6 \cdot 1$; for $p \equiv 3 \pmod 4$, like $4 \cdot 7 = 28$.
2. $p = 3$ gives $28 \equiv 1$. For $p \geq 5$, $p \equiv 1$ or $5 \pmod 6$ and $2^6 \equiv 1 \pmod 9$. So $n \equiv 1 \cdot 1$ or $n \equiv 16 \cdot 31 \equiv 7 \cdot 4 \equiv 1 \pmod 9$.
:::

::: solution exr:arf-mu-floor
The term $\lfloor x/n \rfloor$ counts the $m \geq 1$ with $nm \leq x$. Grouping the pairs $(n, m)$ by $k = nm$,
$$
\sum_{n \leq x} \mu(n) \Big\lfloor \frac{x}{n} \Big\rfloor = \sum_{k \leq x} \sum_{n \mid k} \mu(n) = \sum_{k \leq x} \varepsilon(k) = 1 .
$$
Both sums of the last claim only use $n \leq N = \lfloor x \rfloor$, so take $x = N$. Write $\lfloor N/n \rfloor = N/n - \theta_n$ with $0 \leq \theta_n < 1$ and $\theta_1 = 0$. Then $N \sum_{n \leq N} \mu(n)/n = 1 + \sum_{n \leq N} \mu(n) \theta_n$, and the last sum has absolute value less than $N - 1$ for $N \geq 2$. So $\big| \sum_{n \leq N} \mu(n)/n \big| \leq 1$, and for $N = 1$ the sum is 1.
:::

::: solution exr:arf-irreducible
1. $N_2(n)$ for $n \leq 6$ is $2, 1, 2, 3, 6, 9$. $N_3(2) = 3$: $x^2 + 1$, $x^2 + x + 2$ and $x^2 + 2x + 2$, the monic quadratics with no root modulo 3.
2. In $n N_p(n) = \sum_{d \mid n} \mu(d) p^{n/d}$, the term $d = 1$ is $p^n$. The other terms have distinct exponents $n/d \leq n/2$, so their sum has absolute value at most
$$
\sum_{j=1}^{\lfloor n/2 \rfloor} p^j < \frac{p^{\lfloor n/2 \rfloor + 1}}{p - 1} \leq 2 p^{n/2} ,
$$
using $p/(p - 1) \leq 2$. So $n N_p(n) > p^n - 2p^{n/2} = p^{n/2}(p^{n/2} - 2)$, which is at least 0 for $n \geq 2$. For $n = 1$, $N_p(1) = p$. So $N_p(n) \geq 1$ for every $n$.
3. The same bound gives $|n N_p(n)/p^n - 1| < 2 p^{-n/2}$, which tends to 0.
:::

::: solution exr:arf-odd-perfect
1. $\sigma(p^a)/p^a = (p^{a+1} - 1)/(p^a (p - 1)) < p/(p - 1)$, and $\sigma(n)/n$ is multiplicative.
2. $p/(p - 1)$ decreases in $p$. With at most two odd primes, $\sigma(n)/n < \frac{3}{2} \cdot \frac{5}{4} = \frac{15}{8} < 2$.
3. If $p \geq 5$, the product is at most $\frac{5}{4} \cdot \frac{7}{6} \cdot \frac{11}{10} = \frac{385}{240} < 2$. So $p = 3$. If $q \geq 7$, the product is at most $\frac{3}{2} \cdot \frac{7}{6} \cdot \frac{11}{10} = \frac{231}{120} < 2$. So $q = 5$. Then $\frac{15}{8} \cdot \frac{r}{r - 1} > 2$ gives $15r > 16r - 16$, so $r < 16$, and $r$ is 7, 11 or 13.
:::

::: solution exr:arf-lambert
Work with formal power series. Every coefficient below is a finite sum, since $x^{mn}$ has degree at least $m$ and $n$.

1. $F(x) = \sum_m \sum_n a_n x^{mn}$. The coefficient of $x^N$ collects the pairs with $mn = N$, so it is $\sum_{n \mid N} a_n = (a * \mathbf{1})(N)$.
2. $\sum_m \mu(m) F(x^m) = \sum_m \mu(m) \sum_k b_k x^{mk}$, and the coefficient of $x^N$ is $\sum_{m \mid N} \mu(m) b_{N/m} = (\mu * b)(N) = a_N$ by @thm:arf-mobius-inversion.
3. With $a = \mathbf{1}$, $f(x) = x/(1 - x)$, so $F(x) = \sum_m x^m/(1 - x^m)$ and $b = \mathbf{1} * \mathbf{1} = \tau$. In the same way the coefficient of $x^N$ in $\sum_m \varphi(m) x^m/(1 - x^m)$ is $(\varphi * \mathbf{1})(N) = N$, and $\sum_N N x^N = x/(1 - x)^2$.
4. Take $a = \varepsilon$, so $f(x) = x$ and $F(x) = \sum_m x^m = x/(1 - x)$. Part 2 gives $x = \sum_m \mu(m) x^m/(1 - x^m)$.
:::

::: solution exr:arf-dirichlet-divisor
1. Write $\lfloor x/d \rfloor = x/d - \theta_d$ with $0 \leq \theta_d < 1$. Then $\sum_{d \leq s} \lfloor x/d \rfloor = x H(s) - \sum_{d \leq s} \theta_d$, and @prop:arf-hyperbola gives $D(x) = 2x H(s) - s^2 + E_1$ with $|E_1| \leq 2s$.
2. $\log s = \frac{1}{2} \log x + \log(1 - u)$ with $u = t/\sqrt{x} \leq 1/2$ for $x \geq 4$. Then $\log(1 - u) = -u + \eta$ with $|\eta| \leq u^2$, so $2x \log s = x \log x - 2t\sqrt{x} + E_2$ with $|E_2| = 2x|\eta| \leq 2t^2$. The bound on $\eta$ follows from the series: $|\log(1 - u) + u| \leq \frac{u^2}{2}(1 + u + u^2 + \dots) \leq u^2$.
3. With $H(s) = \log s + \gamma + \delta(s)$ and $s^2 = x - 2t\sqrt{x} + t^2$,
$$
D(x) = x \log x + (2\gamma - 1) x + E_2 + 2x \delta(s) - t^2 + E_1 .
$$
The terms $\pm 2t\sqrt{x}$ cancel. Now $|E_2| + t^2 < 3$, $|E_1| \leq 2\sqrt{x}$, and $|2x\delta(s)| \leq 2x/s \leq 4\sqrt{x}$, since $s \geq \sqrt{x} - 1 \geq \sqrt{x}/2$ for $x \geq 4$. As $3 \leq 1.5\sqrt{x}$, the error is at most $7.5\sqrt{x}$, so $C = 8$ works.
:::

::: solution exr:arf-abundant-compute
Fill an array with $\sigma(n)$ by @alg:arf-sieve, or by adding each $d$ to its multiples, and keep the $n$ with $\sigma(n) > 2n$. The counts below $10^k$ for $k = 2, \dots, 5$ are $21$, $245$, $2487$ and $24794$, so the proportion settles near $0.248$. The odd ones begin 945, 1575, 2205.
:::
