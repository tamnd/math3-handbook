---
title: Solutions
---

## Check yourself

::: answer chk:ands-opening
1. In $\zeta(s)^2$ it is $\tau(12) = 6$. In $\zeta(s)^3$ it is the number of triples $(a, b, c)$ with $abc = 12$. The exponent 2 of the prime 2 is shared by three numbers in 6 ways, and the exponent 1 of the prime 3 in 3 ways, so there are 18.
2. The mean of $\tau$ near 205 is about $\log 205 + 2\gamma = 6.48$. So we expect about $1098 + 65 = 1163$.
3. The product of $a^{-s}$ and $b \cdot b^{-s}$ is $b\, (ab)^{-s}$. So the coefficient of $n^{-s}$ is the sum of the divisors $b$ of $n$, and the sequence is $\sigma(n)$.
:::

::: answer chk:ands-partial-summation
1. The left side is $1 + 4 + 9 = 14$. On the right $A(3) f(3) = 27$ and $\int_1^3 \lfloor t \rfloor \cdot 2t\, dt = (4 - 1) + 2(9 - 4) = 13$, and $27 - 13 = 14$.
2. The first is true with $C = 6$. The second is false, because $5x$ is not bounded. The third is true, since the quotient is $1 + \frac5x$.
3. Take $a_n = \frac1n$, $f(t) = \log t$ and $H(t) = \log t + \gamma + E(t)$ with $\lvert E(t) \rvert \le \frac1t$. Then the sum is $H(x) \log x - \int_1^x \frac{H(t)}{t}\, dt$. The terms with $\gamma$ cancel. What is left is $\log^2 x - \frac12 \log^2 x = \frac12 \log^2 x$, the term $E(x) \log x = O(\frac{\log x}{x})$ and $-\int_1^x \frac{E(t)}{t}\, dt$. The last integral converges, and its part after $x$ is at most $\frac1x$. So the sum is $\frac12 \log^2 x + c + O(\frac{\log x}{x})$ for $x \ge 2$.
:::

::: answer chk:ands-convergence
1. $1 \le \sigma_c \le 2$, and so $1 \le \sigma_a \le 3$.
2. The terms are at most $5 n^{1/2 - \sigma}$ in absolute value. So the series converges for $\sigma > \frac32$, and it converges absolutely there.
3. Here $0 \le A(x) \le 1$. So the absolute value is at most $\lvert s \rvert \int_1^\infty x^{-\sigma - 1}\, dx = \frac{\lvert s \rvert}{\sigma}$.
:::

::: answer chk:ands-uniqueness
1. The function is $\zeta(s)$, so the sequence is constant 1. The identity is $\tau * \mu = \mathbf{1}$, which is Möbius inversion for $\tau = \mathbf{1} * \mathbf{1}$.
2. The coefficients are those of $\mu * \mu$. They are $1$, then $2\mu(1)\mu(2) = -2$ and $2\mu(1)\mu(3) = -2$, and for $n = 4$ we get $2\mu(1)\mu(4) + \mu(2)^2 = 1$.
3. No. For real $s \to \infty$ a Dirichlet series tends to $a_1$, as the proof of @thm:ands-uniqueness shows. But $\sin s$ has no limit.
:::

::: answer chk:ands-euler-product
1. Only the factor at 2 changes, from $\frac{1}{1 - 2^{-s}}$ to 1. The series is $(1 - 2^{-s})\, \zeta(s)$.
2. It is 1 at $p^k$ for even $k$ and 0 for odd $k$. So the function is 1 at the squares and 0 elsewhere, and its series is $\zeta(2s)$.
3. The series is $\zeta(s) \cdot \frac{1}{\zeta(2s)}$. So $\mu^2 = \mathbf{1} * g$ with $g(d^2) = \mu(d)$ and $g(n) = 0$ if $n$ is not a square.
:::

::: answer chk:ands-landau
1. No. The numbers $\lambda(n)$ take both signs for arbitrarily large $n$, so the lemma does not apply.
2. A finite $\sigma_c$ would be a singularity. The series converges somewhere, since $F$ is its sum. So $\sigma_c = -\infty$, and the series converges everywhere.
3. The centre $b = \sigma_c + 1$ and the point $c = \sigma_c - \delta$ need a real number $\sigma_c$. If $\sigma_c = -\infty$, there is no point where the function could be singular.
:::

::: answer chk:ands-mean-values
1. The first sum is $\lfloor \frac{10}{1} \rfloor + \lfloor \frac{10}{2} \rfloor = 15$. The second is $10 + 5 + 3 + 2 + 2 = 22$. The product is $2 \cdot 5 = 10$. So $D(10) = 15 + 22 - 10 = 27$.
2. $f(n) = 1$ for odd $n$, and $f(n) = 1 - 1 = 0$ for even $n$. The mean value is $1 - \frac12 = \frac12$.
3. Chebyshev's bounds say that $\frac{\psi(x)}{x}$, the mean of $\Lambda$, stays between two positive constants for $x \ge 2$. They do not say that it has a limit. That the limit exists and is 1 is the prime number theorem of Chapter 3.
:::

::: answer chk:ands-mertens
1. $\log \log 10^{100} + B = \log 230.26 + 0.2615 = 5.70$. The error term is small, because $\frac{1}{\log x}$ is $0.004$.
2. The difference is $\log \log x^2 - \log \log x + O(\frac{1}{\log x}) = \log 2 + O(\frac{1}{\log x})$. The limit is $\log 2$.
3. It is the product of $1 - \frac1p$ over these primes, about $\frac{\log 10^3}{\log 10^6} = \frac12$. The exact product is $0.5019$.
:::

::: answer chk:ands-computing
1. The primes up to $\sqrt{122}$ are 2, 3, 5, 7 and 11. For $120 = 2^3 \cdot 3 \cdot 5$ the rest is 1, with $\tau = 16$ and $\mu = 0$. For $121 = 11^2$ the rest is 1, with $\tau = 3$ and $\mu = 0$, and $\Lambda = \log 11$ because there is one prime. For 122 the rest is 61, a prime, so $\tau = 4$ and $\mu = 1$.
2. The value $\tau(n)$ needs the exponent $e$. The rest after all divisions shows whether there is one more prime above $\sqrt v$.
3. Two terms, $k = 2$ and $k = 3$. The sum $\frac1k \sum_{p > 1000} p^{-k}$ is $6 \cdot 10^{-5}$ for $k = 2$ and $2 \cdot 10^{-8}$ for $k = 3$. The term $k = 4$ is 0, and the term $k = 5$ is about $7 \cdot 10^{-15}$.
:::

## Exercises

::: solution exr:ands-abscissas
For $a_n = (-1)^n$ we have the alternating series with the opposite sign, so $\sigma_c = 0$ and $\sigma_a = 1$.

For $a_n = \log n$ the series diverges at $s = 1$, because $\frac{\log n}{n} \ge \frac1n$ for $n \ge 3$. For $\sigma > 1$ choose $\varepsilon$ with $0 < \varepsilon < \sigma - 1$. Then $\log n = O_\varepsilon(n^\varepsilon)$, and the series converges absolutely. So $\sigma_c = \sigma_a = 1$.

For $a_n = 2^{-n}$ the terms $2^{-n} n^{-\sigma}$ have a convergent sum for every real $\sigma$. So $\sigma_c = \sigma_a = -\infty$.
:::

::: solution exr:ands-squarefree-series
Both functions are multiplicative with absolute values at most 1, so the series converge absolutely for $\sigma > 1$. With $X = p^{-s}$ the factors are
$$ 1 + X = \frac{1 - X^2}{1 - X} , \qquad 1 - X + X^2 - \cdots = \frac{1}{1 + X} = \frac{1 - X}{1 - X^2} . $$
So the series of $\mu(n)^2$ is $\frac{\zeta(s)}{\zeta(2s)}$, and the series of $\lambda(n)$ is $\frac{\zeta(2s)}{\zeta(s)}$. Their product is 1. By @thm:ands-product and @thm:ands-uniqueness $\mu^2 * \lambda = \varepsilon$, so the two functions are inverse to each other in the convolution.
:::

::: solution exr:ands-sqrt-sum
Take $a_n = 1$ and $f(t) = \sqrt t$. With $\lfloor t \rfloor = t - \{t\}$ we get
$$ \sum_{n \le x} \sqrt n = \lfloor x \rfloor \sqrt x - \int_1^x \frac{\lfloor t \rfloor}{2 \sqrt t}\, dt = x^{3/2} - \{x\} \sqrt x - \frac{x^{3/2} - 1}{3} + \int_1^x \frac{\{t\}}{2 \sqrt t}\, dt . $$
The last integral lies between 0 and $\sqrt x - 1$. So the sum is $\frac23 x^{3/2} + \frac13 - \{x\} \sqrt x + O(\sqrt x)$, which is the claim. For $x = 100$ the sum is $671.463$, and $\frac23 \cdot 1000 = 666.667$. The difference $4.80$ is about $\frac12 \sqrt x$, because $\{t\}$ is $\frac12$ on average.
:::

::: solution exr:ands-loglog
Take $a_n = \frac1n$, $m = 2$ and $f(t) = \frac{1}{\log t}$. Then $A(t) = H(t) - 1 = \log t + \gamma - 1 + E(t)$ with $\lvert E(t) \rvert \le \frac1t$, and $f'(t) = -\frac{1}{t \log^2 t}$. So
$$ \sum_{2 \le n \le x} \frac{1}{n \log n} = \frac{A(x)}{\log x} + \int_2^x \frac{dt}{t \log t} + (\gamma - 1) \int_2^x \frac{dt}{t \log^2 t} + \int_2^x \frac{E(t)}{t \log^2 t}\, dt . $$
The first integral is $\log \log x - \log \log 2$ and the second is $\frac{1}{\log 2} - \frac{1}{\log x}$. The two terms with $\frac{\gamma - 1}{\log x}$ cancel. The third integral converges for $x \to \infty$, and its part after $x$ is at most $\frac{1}{\log^2 x} \int_x^\infty \frac{dt}{t^2} = \frac{1}{x \log^2 x}$. So the sum is $\log \log x + c + O(\frac{1}{x \log x})$ with
$$ c = 1 - \log \log 2 + \frac{\gamma - 1}{\log 2} + \int_2^\infty \frac{E(t)}{t \log^2 t}\, dt . $$
A program gives $c = 0.79468$.
:::

::: solution exr:ands-gap
For $\delta = 0$ take $\zeta(s)$, with $\sigma_c = \sigma_a = 1$. For $\delta = 1$ take the alternating series. For $0 < \delta < 1$ let $a_n = (-1)^{n + 1} + n^{-\delta}$, the sum of the alternating series and of $\zeta(s + \delta)$.

The alternating series converges for $\sigma > 0$, and the series of $\zeta(s + \delta)$ converges for $\sigma > 1 - \delta$ and diverges for $\sigma < 1 - \delta$. So the sum converges for $\sigma > 1 - \delta$. For $0 < \sigma < 1 - \delta$ one of the two series converges and the other does not, so the sum diverges. This gives $\sigma_c = 1 - \delta$. For large $n$ we have $\frac12 \le \lvert a_n \rvert \le 2$. So the series of the absolute values converges exactly when $\zeta(\sigma)$ does, and $\sigma_a = 1$. The distance is $\delta$.
:::

::: solution exr:ands-growth
Let $L$ be the upper limit on the right.

First, $L \ge 0$. If $A(x) \to 0$, then $\sum a_n$ converges. It does not, so there is a $c > 0$ with $\lvert A(n) \rvert \ge c$ for infinitely many $n$. For these $n$ the quotient is at least $\frac{\log c}{\log n}$, which tends to 0.

Second, $L \le \sigma_c$. We may suppose that $\sigma_c$ is finite. For each $\theta > \sigma_c \ge 0$ we have $A(x) = O(x^\theta)$ by @prop:ands-integral-formula. So $L \le \theta$ for all these $\theta$.

Third, $\sigma_c \le L$. We may suppose that $L$ is finite. Let $\sigma > \theta > L$. Then $\theta > 0$, and $\lvert A(x) \rvert \le x^\theta$ for all large $x$. So $\lvert A(x) \rvert \le C x^\theta$ for all $x \ge 1$. In
$$ \sum_{n \le x} \frac{a_n}{n^\sigma} = \frac{A(x)}{x^\sigma} + \sigma \int_1^x \frac{A(u)}{u^{\sigma + 1}}\, du $$
the first term tends to 0 and the integral converges. So the series converges at each real $\sigma > L$.

For $a_n = 2^{-n}$ the sum converges and $A(x) \to 1$. So the right side is 0, but $\sigma_c = -\infty$. For a convergent series the tail $\sum_{n > x} a_n$ must take the place of $A(x)$, as in @eq:ands-tail-formula.
:::

::: solution exr:ands-phi-mean
1. By @prop:arf-phi-mobius $\frac{\varphi(n)}{n} = \sum_{d \mid n} \frac{\mu(d)}{d}$. So we are in the case of @thm:ands-mean-value with $g(d) = \frac{\mu(d)}{d}$, and by @eq:ands-mean-sum
$$ \sum_{n \le x} \frac{\varphi(n)}{n} = x \sum_{d \le x} \frac{\mu(d)}{d^2} + O\Big( \sum_{d \le x} \frac1d \Big) = \frac{6}{\pi^2}\, x + O(\log x) . $$
Here $\sum_{d > x} \frac{1}{d^2} \le \frac2x$, so the full series costs only $O(1)$. Divide by $x$.

2. Let $P(x) = \frac{6}{\pi^2} x + E(x)$ be the sum in part 1, with $E(x) = O(\log x)$ for $x \ge 2$ and $E$ bounded on $[1, 2]$. Partial summation with $f(t) = t$ gives
$$ \sum_{n \le x} \varphi(n) = x P(x) - \int_1^x P(t)\, dt = \frac{6}{\pi^2} \Big( x^2 - \frac{x^2 - 1}{2} \Big) + O(x \log x) = \frac{3}{\pi^2}\, x^2 + O(x \log x) . $$
For $x = 1000$ the sum is 304 192, and the main term is 303 963.6.
:::

::: solution exr:ands-two-omega-sum
1. By @ex:ands-two-omega the series of $2^{\omega(n)}$ is $\zeta(s)^2 \cdot \frac{1}{\zeta(2s)}$. The first factor is the series of $\tau$. The second has the coefficient $\mu(d)$ at $d^2$ and 0 elsewhere. The product belongs to the convolution, and the coefficients are unique.

2. and 3. Sum the formula over $n \le x$. For fixed $d$ write $n = d^2 k$. Then with @thm:ands-divisor
$$ \sum_{n \le x} 2^{\omega(n)} = \sum_{d \le \sqrt x} \mu(d)\, D\Big( \frac{x}{d^2} \Big) = x \sum_{d \le \sqrt x} \frac{\mu(d)}{d^2} \big( \log x - 2 \log d + 2\gamma - 1 \big) + O\Big( \sum_{d \le \sqrt x} \frac{\sqrt x}{d} \Big) . $$
The error is $O(\sqrt x \log x)$. We extend the sums over $d$ to all $d$. The parts with $d > \sqrt x$ are $O(\frac{1}{\sqrt x})$ for $\frac{1}{d^2}$ and $O(\frac{\log x}{\sqrt x})$ for $\frac{\log d}{d^2}$. After the multiplication by $x$ and $\log x$ this is $O(\sqrt x \log x)$ again. The series $\sum \mu(d) d^{-s} = \frac{1}{\zeta(s)}$ has the derivative $-\sum \mu(d) (\log d) d^{-s} = -\frac{\zeta'(s)}{\zeta(s)^2}$. So
$$ \sum_{n \le x} 2^{\omega(n)} = \frac{6}{\pi^2}\, x \Big( \log x + 2\gamma - 1 - \frac{2\zeta'(2)}{\zeta(2)} \Big) + O(\sqrt x \log x) . $$
With $\zeta'(2) = -0.93755$ the second term is $0.78687\, x$. For $x = 10^6$ the sum is 9 185 685. Subtract $\frac{6}{\pi^2} x \log x$ and divide by $x$: the result is $0.78686$.
:::

::: solution exr:ands-circle
Let $R = \sqrt x \ge 1$, and let $N$ be the number of lattice points with $\lvert P \rvert \le R$. Around each of them put the square of side 1 whose centre is $P$ and whose sides are parallel to the axes. The squares overlap only at their borders, so their union $U$ has the area $N$. A point of a square has at most the distance $\frac{\sqrt2}{2}$ from its centre.

So $U$ lies in the disc of radius $R + \frac{\sqrt2}{2}$, and $N \le \pi (R + \frac{\sqrt2}{2})^2$.

Let $Q$ be a point with $\lvert Q \rvert \le R - \frac{\sqrt2}{2}$. Round its coordinates to the nearest integers. This gives a lattice point $P$ whose square contains $Q$, and $\lvert P \rvert \le \lvert Q \rvert + \frac{\sqrt2}{2} \le R$. So $Q$ is in $U$. Then $U$ contains the disc of radius $R - \frac{\sqrt2}{2}$, and $N \ge \pi (R - \frac{\sqrt2}{2})^2$. Together
$$ \lvert N - \pi x \rvert \le \pi \Big( \sqrt2\, R + \frac12 \Big) \le \pi \Big( \sqrt2 + \frac12 \Big) \sqrt x < 6.02 \sqrt x . $$
The sum from $n = 1$ is $N - 1$. Since $1 \le \sqrt x$, its error is less than $7.02 \sqrt x$.
:::

::: solution exr:ands-omega-mean
The number $\omega(n)$ counts the primes $p$ that divide $n$. Change the order of the sums:
$$ \sum_{n \le x} \omega(n) = \sum_{p \le x} \Big\lfloor \frac xp \Big\rfloor = x \sum_{p \le x} \frac1p + O(\pi(x)) . $$
By @thm:cheb-bounds $\pi(x) = O(\frac{x}{\log x})$. Divide by $x$ and use @eq:ands-mertens-second. For $x = 10^6$ the average is $2.8537$, and $\log \log x + B = 2.8873$.
:::

::: solution exr:ands-turan
1. We have $\omega(n)^2 = \sum_{p \mid n} \sum_{q \mid n} 1$ with primes $p$ and $q$. If $p \ne q$, both divide $n$ exactly when $pq$ does, and this holds for at most $\frac{x}{pq}$ of the $n \le x$. The pairs with $p = q$ give at most $\frac xp$. So the sum is at most $x \sum_{p, q \le x} \frac{1}{pq} + x \sum_{p \le x} \frac1p = x(P^2 + P)$.

2. For $x \ge 16$ we have $L > 1$. By Mertens $P = L + O(1)$, so $x(P^2 + P) = xL^2 + O(xL)$. By @exr:ands-omega-mean $\sum_{n \le x} \omega(n) = xL + O(x)$. So
$$ \sum_{n \le x} (\omega(n) - L)^2 = \sum_{n \le x} \omega(n)^2 - 2L \sum_{n \le x} \omega(n) + L^2 \lfloor x \rfloor \le xL^2 - 2xL^2 + xL^2 + O(xL) = O(xL) . $$
The terms with $L^2$ cancel. This is the whole point of the proof.

3. Each exception contributes more than $L^{3/2}$ to the sum in part 2. So there are at most $O(xL)/L^{3/2} = O(x/\sqrt L)$ exceptions. Divided by $x$ this tends to 0.

In the language of probability this is Chebyshev's inequality for a variance. The limit is slow: at $x = 10^6$ we have $L = 2.63$ and $L^{3/4} = 2.06$, and $4.5$ percent of the integers are exceptions.
:::

::: solution exr:ands-lcm
By @eq:ands-mertens-first there is a constant $C_0$ with $\big\lvert \sum_{m \le x} \frac{\Lambda(m)}{m} - \log x \big\rvert \le C_0$ for all $x \ge 1$. So for $1 \le u < v$
$$ \log \frac vu - 2C_0 \le \sum_{u < m \le v} \frac{\Lambda(m)}{m} \le \log \frac vu + 2C_0 . $$

Lower bound. Take $v = n$ and $u = \frac nK$ with $K = e^{2C_0 + 1}$ and $n \ge K$. The sum is at least $\log K - 2C_0 = 1$. Each term is at most $\frac Kn \Lambda(m)$. So $\psi(n) \ge \frac nK$, and $c = \frac1K$ is possible.

Upper bound. Take $v = x$ and $u = \frac x2$ with $x \ge 2$. Each term is at least $\frac{\Lambda(m)}{x}$, so $\psi(x) - \psi(\frac x2) \le x(\log 2 + 2C_0)$. Use this for $x = n, \frac n2, \frac n4, \dots$ as long as the number is at least 2, and note that $\psi(t) = 0$ for $t < 2$. The sum is at most $n(1 + \frac12 + \frac14 + \cdots)(\log 2 + 2C_0)$, so $C = 2(\log 2 + 2C_0)$ is possible.

Our proof of @eq:ands-mertens-first used an upper bound of Chebyshev. So the new information here is the lower bound: the averages of $\frac{\Lambda(m)}{m}$ do not allow long gaps without primes.
:::

::: solution exr:ands-tau-size
1. Write $n = \prod p^k$ over the primes that divide $n$, so $k \ge 1$. Then $\frac{\tau(n)}{n^\delta} = \prod \frac{k + 1}{p^{k\delta}}$. If $p^\delta \ge 2$, then $p^{k\delta} \ge 2^k \ge k + 1$, and the factor is at most 1. If $p^\delta < 2$, then $p < 2^{1/\delta}$, so there are fewer than $2^{1/\delta}$ such primes. For them
$$ p^{k\delta} \ge 2^{k\delta} = e^{k\delta \log 2} \ge k \delta \log 2 , \qquad \frac{k + 1}{p^{k\delta}} \le \frac{k}{p^{k\delta}} + 1 \le \frac{1}{\delta \log 2} + 1 . $$

2. Let $\varepsilon > 0$, and take $\delta = \frac{(1 + \varepsilon) \log 2}{\log \log n}$ for large $n$. Then $2^{1/\delta} = (\log n)^{1/(1 + \varepsilon)}$. Part 1 gives
$$ \log \tau(n) \le (1 + \varepsilon) \log 2 \cdot \frac{\log n}{\log \log n} + (\log n)^{1/(1 + \varepsilon)} \log \Big( 1 + \frac{\log \log n}{(1 + \varepsilon) \log^2 2} \Big) . $$
The second term divided by $\frac{\log n}{\log \log n}$ tends to 0. Since $\varepsilon$ is arbitrary, this is the claim.

3. Let $N = \prod_{p \le y} p$. Then $\tau(N) = 2^{\pi(y)}$, and $\log N = \theta(y) \le \pi(y) \log y$. In the proof of @prop:ands-phi-minimal we saw that $\log \log N = \log y + O(1)$. So
$$ \log \tau(N) = \pi(y) \log 2 \ge \log 2 \cdot \frac{\log N}{\log y} = (1 + o(1)) \log 2 \cdot \frac{\log N}{\log \log N} . $$
:::

::: solution exr:ands-zeros
1. Suppose that not all $a_n$ are 0, and let $m$ be the smallest index with $a_m \ne 0$. Choose a real $\sigma_1 > \sigma_a$. For $\sigma \ge \sigma_1$ and every $t$ the estimate in the proof of @thm:ands-uniqueness gives
$$ \lvert m^s F(s) - a_m \rvert \le \Big( \frac{m}{m + 1} \Big)^{\sigma - \sigma_1} \sum_{n > m} \lvert a_n \rvert \Big( \frac mn \Big)^{\sigma_1} . $$
The right side does not depend on $t$, and it tends to 0 for $\sigma \to \infty$. At $s = s_k$ the left side is $\lvert a_m \rvert > 0$ for every $k$. This is a contradiction, because $\sigma_k \to \infty$.

2. The function $1 - 2^{-s}$ is a Dirichlet series with the coefficients $1, -1, 0, 0, \dots$ It converges everywhere, and it is 0 at $s = \frac{2\pi i k}{\log 2}$ for each integer $k$. These zeros lie in the half-plane $\sigma > -1$. They have no limit point, so they do not contradict the identity theorem, and their real parts do not grow.
:::

::: solution exr:ands-dirichlet-paper
1. This part is reading. The points to look for are these. Which quantity does the source count in two ways? Where does it cut the sum, and what does it do with the pairs that are counted twice? How does it treat the sum of $\frac1a$, and where does Euler's constant enter? For $\varphi$, see whether the source uses the function $\mu$ or an equation between the sums of $\varphi$. For $\tau$ the source takes the least integer $m \ge \sqrt n$ and $k = \lfloor \frac nm \rfloor$, and it puts together the terms with the same $\lfloor \frac nd \rfloor$. This gives our lemma with $y = m$ and $z = \frac nm$, and the product $mk$ is subtracted once.

2. Write $n = qd + r$ with $0 \le r < d$. The number $\lfloor \frac{2n}{d} \rfloor - 2 \lfloor \frac nd \rfloor$ is 1 if $r \ge \frac d2$ and 0 if $r < \frac d2$. So the number of $d \le n$ with $r \ge \frac d2$ is
$$ \sum_{d \le n} \Big\lfloor \frac{2n}{d} \Big\rfloor - 2 \sum_{d \le n} \Big\lfloor \frac nd \Big\rfloor = \big( D(2n) - n \big) - 2 D(n) . $$
In the first sum we left out the $d$ from $n + 1$ to $2n$, and each of them has $\lfloor \frac{2n}{d} \rfloor = 1$. By @thm:ands-divisor this is
$$ 2n \log 2n + 2(2\gamma - 1) n - n - 2n \log n - 2(2\gamma - 1) n + O(\sqrt n) = (2 \log 2 - 1)\, n + O(\sqrt n) . $$
So the part with $r < \frac d2$ is $2 - 2 \log 2 + O(\frac{1}{\sqrt n})$. For $n = 1000$ there are 620 such $d$, and for $n = 10^6$ there are 613 772.
:::

::: solution exr:ands-mertens-paper
1. Let $L(t) = \sum_{p \le t} \frac{\log p}{p} = \log t + r(t)$ with $\lvert r(t) \rvert \le C$, and let $f(t) = \frac{1}{t^\delta \log t}$. This function decreases to 0. Partial summation over the primes $p > x$ gives
$$ \sum_{p > x} \frac{1}{p^{1 + \delta}} = -\int_x^\infty \big( L(t) - L(x) \big) f'(t)\, dt = -\int_x^\infty (\log t - \log x) f'(t)\, dt - \int_x^\infty \big( r(t) - r(x) \big) f'(t)\, dt . $$
The boundary term at infinity is 0, since $L(t) f(t) \to 0$. Integrate by parts: the first integral is $\int_x^\infty \frac{f(t)}{t}\, dt = \int_x^\infty \frac{dt}{t^{1 + \delta} \log t}$. The second is at most $2C \int_x^\infty \lvert f'(t) \rvert\, dt = 2C f(x) \le \frac{2C}{\log x}$ in absolute value.

2. Put $\log t = \frac v\delta$ and $a = \delta \log x$. The integral becomes $\int_a^\infty \frac{e^{-v}}{v}\, dv = -e^{-a} \log a + \int_a^\infty e^{-v} \log v\, dv$. For $\delta \to 0$ we have $a \to 0$, so this is $-\log \delta - \log \log x + J + o(1)$ with $J = \int_0^\infty e^{-v} \log v\, dv$.

To find $J$, use @eq:ands-mean-h with $H(u) = \log u + \gamma + \rho_1(u)$. Here $\lvert \rho_1(u) \rvert \le \frac1u$ for $u \ge 1$, and $\lvert \rho_1(u) \rvert \le \lvert \log u \rvert + 1$ for $0 < u < 1$. As in the proof of @lem:ands-mertens-constant $\delta \int_0^\infty \rho_1(u) e^{-\delta u}\, du \to 0$. The substitution $v = \delta u$ gives $\delta \int_0^\infty e^{-\delta u} \log u\, du = J - \log \delta$. So $-\log(1 - e^{-\delta}) = J - \log \delta + \gamma + o(1)$. The left side is $-\log \delta + o(1)$. So $J = -\gamma$.

3. Let $c = \sum_p \sum_{k \ge 2} \frac{1}{k p^k}$. By @eq:ands-log-zeta $\sum_p p^{-1 - \delta} = -\log \delta - c + o(1)$ for $\delta \to 0$. Subtract part 2 with the error of part 1. The terms with $\log \delta$ cancel:
$$ \sum_{p \le x} \frac{1}{p^{1 + \delta}} = \log \log x + \gamma - c + O\Big( \frac{1}{\log x} \Big) + o(1) . $$
The left side is a finite sum, so we may let $\delta \to 0$. Compare with @eq:ands-mertens-second for $x \to \infty$: the constant is $B = \gamma - c$, which is @lem:ands-mertens-constant.

4. This part is reading. For the error of $\sum_{p \le x} \frac1p$, look for an explicit bound: the source has $\frac{4}{\log(n + 1)} + \frac{2}{n \log n}$ with $n = \lfloor x \rfloor$. Compare it with the table of @sec:ands-mertens. For $x = 10^6$ the bound is $0.29$, and the true error is $0.00004$.
:::

::: solution exr:ands-circle-error
Fill a table of $r_2(n)$ for $n \le 10^6$: for each pair $a, b \ge 0$ with $a^2 + b^2 \le 10^6$ add 4 at $a^2 + b^2$, or 2 if one of the numbers is 0, or 1 if both are. Then add the table from the left and compare with $\pi x$. This needs about $8 \cdot 10^5$ pairs.

The largest value of $\lvert E(x) \rvert\, x^{-1/2}$ is $2.37$, already at $x = 5$. So the constant $6.02$ in our proof is not the best one, and $\sqrt x$ is too large for big $x$. The records of $\lvert E(x) \rvert\, x^{-1/4}$ grow slowly.

| $x$ | 5 183 | 40 320 | 201 600 | 574 560 |
| --- | --- | --- | --- | --- |
| $\lvert E(x) \rvert\, x^{-1/4}$ | 5.41 | 6.21 | 6.99 | 7.28 |

Now let $m(x)$ be the root of the mean of $E(n)^2$ over the integers $1 \le n \le x$.

| $x$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $m(x)\, x^{-1/4}$ | 1.556 | 1.356 | 1.323 | 1.306 | 1.301 | 1.302 |

The typical size of the error is a constant times $x^{1/4}$. The largest errors are a little larger, which agrees with the conjecture $O_\varepsilon(x^{1/4 + \varepsilon})$. A computation does not prove this.
:::

::: solution exr:ands-lean
Mathlib has the first statement as `vonMangoldt_sum`, for every natural number $n$ (for $n = 0$ both sides are 0). For the second write $\log n$ as a sum over all $d \le N$ with a condition, change the order of the sums, and count the multiples of $d$ with `Nat.Ioc_filter_dvd_card_eq_div`.

```lean
import Mathlib

open Finset ArithmeticFunction

theorem sum_divisors (n : ℕ) : ∑ d ∈ n.divisors, Λ d = Real.log n :=
  vonMangoldt_sum

theorem sum_log (N : ℕ) :
    ∑ n ∈ Icc 1 N, Real.log n = ∑ d ∈ Icc 1 N, Λ d * (N / d : ℕ) := by
  have h : ∀ n ∈ Icc 1 N, Real.log n = ∑ d ∈ Icc 1 N, if d ∣ n then Λ d else 0 := by
    intro n hn
    rw [mem_Icc] at hn
    rw [← vonMangoldt_sum, ← sum_filter]
    apply sum_congr _ (fun _ _ => rfl)
    ext d
    simp only [Nat.mem_divisors, mem_filter, mem_Icc]
    constructor
    · rintro ⟨hd, h0⟩
      exact ⟨⟨Nat.pos_of_dvd_of_pos hd hn.1, (Nat.le_of_dvd hn.1 hd).trans hn.2⟩, hd⟩
    · rintro ⟨_, hd⟩
      exact ⟨hd, by omega⟩
  rw [sum_congr rfl h, sum_comm]
  apply sum_congr rfl
  intro d hd
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
  congr 2
  have := Nat.Ioc_filter_dvd_card_eq_div N d
  rw [← this]
  congr 1
```

In the statement `(N / d : ℕ)` is the division of natural numbers, which is $\lfloor \frac Nd \rfloor$.
:::
