---
title: Solutions
---

## Check yourself

::: answer chk:anpt-opening
1. About $\frac{1000}{\log 10^8} = 54.3$.
2. At $x = 10$ the errors are $0.3$ and $1.1$, so $\frac{x}{\log x}$ is better. It is still better at $10^2$, with $3.3$ against $4.1$. From the line $10^3$ on $\operatorname{li}(x)$ is better.
3. Five values do not decide a limit. Values above 1 that come down can have the limit 1, and from $10^3$ on these values do come down.
:::

::: answer chk:anpt-equivalents
1. They are $4, 8, 16, 32, 64$, then $9, 27, 81$, and $25$ and $49$. There are ten.
2. Take $x = p_n$. Then $n \ge \frac{c\, p_n}{\log p_n}$, so $\log n \ge \log p_n - \log \log p_n + \log c$. Also $n \le p_n$. Divide by $\log p_n$. Both bounds for $\frac{\log n}{\log p_n}$ tend to 1.
3. $\frac{x}{\log x - a} = \frac{x}{\log x} \cdot \frac{1}{1 - a/\log x} = \frac{x}{\log x} + \frac{ax}{\log^2 x} + O_a\big( \frac{x}{\log^3 x} \big)$. So $a = 1$.
:::

::: answer chk:anpt-line
1. The residue is 1 at $s = 1$ and $-m$ at a zero of the multiplicity $m$.
2. We use it when we say that $\frac{s}{s - 1}$ is bounded near $1 + it$, and that the only singular part there comes from a zero. For $t = 0$ the function $\Phi$ is holomorphic at 1. Then both limits are 0, and the argument says nothing.
3. The upper limit of $(\sigma - 1)\, \lvert \Phi(\sigma + it) \rvert$ is at most $\frac{\lvert 1 + it \rvert}{10} \le \frac{\sqrt{82}}{10} < 1$. The limit is also $m$, and $m$ is an integer. So $m = 0$: there is no such zero.
:::

::: answer chk:anpt-tauberian
1. It is needed on $C_+$, and for $g_T$ on $C_-'$. Without it the bound for the integrand on $C_+$ is $\frac{B e^{-xT}}{x} \cdot e^{xT} \cdot \frac1R = \frac{B}{xR}$. This is not bounded near $\pm iR$, and its integral over $C_+$ diverges.
2. $g(z) = \frac{1}{z + 1}$, which is holomorphic for $z \ne -1$. The difference is $1 - (1 - e^{-T}) = e^{-T}$.
3. $F(s) = \sum_{k \ge 0} 2^{-ks} = \frac{1}{1 - 2^{-s}}$, and all its poles have $\sigma = 0$. So the hypothesis holds with $c = 0$. Here $A(x) = \lfloor \frac{\log x}{\log 2} \rfloor + 1$, and $\frac{A(x)}{x} \to 0$.
:::

::: answer chk:anpt-wiener-ikehara
1. The products are $8$, $2 \cdot 4$, $4 \cdot 2$ and $2 \cdot 2 \cdot 2$, so $h(8) = 4$. The rule gives $h(1) + h(2) + h(4) = 1 + 1 + 2 = 4$. (In the rule $d$ is the product of all factors but the last.)
2. In Step 1 for the weak bound, and in Steps 4 and 5. Step 2 and Step 4 use that $A(x) \ge 0$.
3. No. For each $c$ the function $F(s) - \frac{c}{s - 1}$ is not bounded near $s = 1$, so it has no continuous extension to this point.
:::

::: answer chk:anpt-mobius
1. The values are $1, -1, -1, 0, -1, 1, -1, 0, 0, 1$, and $M(10) = -1$. The second sum is $1 - \frac12 - \frac13 - \frac15 + \frac16 - \frac17 + \frac{1}{10} = \frac{19}{210} = 0.0905$.
2. The squarefree numbers have the density $\frac{6}{\pi^2}$. The numbers of the two kinds differ by $M(x) = o(x)$. So each kind has the density $\frac{3}{\pi^2} = 0.304$.
3. Still $-2\gamma$, because the series $\sum \frac{\mu(n)}{n}$ converges to 0.
:::

::: answer chk:anpt-selberg
1. The values are $0$, $\log^2 2$, $\log 2 \log 4 + \log^2 2 = 3 \log^2 2$, $2 \log 2 \log 3$ and $0$. For $n = 6$ the sum over the divisors $1, 2, 3, 6$ is $\log^2 2 + \log^2 3 + 2 \log 2 \log 3 = (\log 2 + \log 3)^2 = \log^2 6$.
2. For the $n$ with exactly one or exactly two different prime factors.
3. $h(1) = 4\gamma^2 - 2\gamma = 0.178$ and $\log^2 1 = 0$. $h(2) = 2 \log 2 - 4\gamma + 4\gamma^2 = 0.410$ and $\log^2 2 = 0.480$. In general the functions are not near each other. For a prime $n$ we have $h(n) = 2 \log n - 4\gamma + 4\gamma^2$, which is much smaller than $\log^2 n$ when $n$ is large. Only the sums agree.
:::

::: answer chk:anpt-uses
1. $\pi(10^{100}) - \pi(10^{99})$ is about $\frac{10^{100}}{100 \log 10} - \frac{10^{99}}{99 \log 10} = 3.9 \cdot 10^{97}$.
2. The root is $e^{\theta(n)/n}$, and it tends to $e$.
3. Yes, because there are only $\pi(\sqrt x)$ squares. For $x = 10^6$ there are $\pi(1000) = 168$ of them.
:::

::: answer chk:anpt-computing
1. Here $a = \pi(\sqrt{30}) = 3$. We get $\phi(30, 1) = 15$, $\phi(30, 2) = 15 - \phi(10, 1) = 10$ and $\phi(30, 3) = 10 - \phi(6, 2) = 10 - 2 = 8$. So $\pi(30) = 8 + 3 - 1 = 10$.
2. $V = \{100, 50, 33, 25, 20, 16, 14, 12, 11, 10, 9, 8, \dots, 1\}$. For $p = 7$ only the entries $v \ge 49$ change, and these are 100 and 50.
3. When the loop comes to $p$, all primes below $p$ have been used. So every composite number up to $p$ is already removed, because it has a prime factor below $p$. Then $S(p) = \pi(p)$ and $S(p - 1) = \pi(p - 1)$. They differ exactly if $p$ is a prime.
:::

## Exercises

::: solution exr:anpt-prime-sum
Partial summation with the terms 1 at the primes and $f(t) = t$ gives $\sum_{p \le x} p = x\, \pi(x) - \int_2^x \pi(t)\, dt$. The first term is $\sim \frac{x^2}{\log x}$.

Integration by parts gives $\int_2^x \frac{t}{\log t}\, dt = \frac{x^2}{2 \log x} - \frac{2}{\log 2} + \frac12 \int_2^x \frac{t}{\log^2 t}\, dt$. The last integral is at most $\frac{x}{\log^2 2}$ up to $\sqrt x$ and at most $\frac{x^2}{\log^2 \sqrt x}$ from there on. So $\int_2^x \frac{t}{\log t}\, dt \sim \frac{x^2}{2 \log x}$. This tends to infinity and $\pi(t) \sim \frac{t}{\log t}$, so $\int_2^x \pi(t)\, dt \sim \frac{x^2}{2 \log x}$ too. The difference is $\sim \frac{x^2}{2 \log x}$.

For $x = 10^6$ the sum is $37\,550\,402\,023$, and the quotient is $1.0376$.
:::

::: solution exr:anpt-log-square
Integration by parts gives $\int_2^x \frac{dt}{\log^2 t} = \frac{x}{\log^2 x} - \frac{2}{\log^2 2} + 2 \int_2^x \frac{dt}{\log^3 t}$. Cut the last integral at $\sqrt x$. It is at most $\frac{\sqrt x}{\log^3 2} + \frac{x}{\log^3 \sqrt x} = \frac{\sqrt x}{\log^3 2} + \frac{8x}{\log^3 x}$. Both terms and the constant are $O\big( \frac{x}{\log^3 x} \big)$ for $x \ge 2$.

For $x = 10^6$ the integral is $6247.0$, and $\frac{x}{\log^2 x} = 5239.2$. The error is still large, because $\frac{2}{\log x}$ is $0.14$.
:::

::: solution exr:anpt-doubling
@cor:anpt-short-intervals with $\varepsilon = 1$ gives $\pi(2x) - \pi(x) \sim \frac{x}{\log x} \sim \pi(x)$. For $x = 10^6$ there are $70\,435$ primes in $(x, 2x]$, and $\frac{70\,435}{78\,498} = 0.897$.
:::

::: solution exr:anpt-powers-of-two
No. Suppose that there is one for all $n \ge n_0$. Different $n$ give different powers. The pairs $p_n, p_{n + 1}$ with $n \ge n_0$ and $p_{n + 1} \le x$ would give at least $\pi(x) - n_0$ powers of 2 up to $x$. But there are only $\lfloor \frac{\log x}{\log 2} \rfloor + 1$ powers of 2 up to $x$. This is smaller than $\pi(x) - n_0$ for large $x$, because $\pi(x) \sim \frac{x}{\log x}$.
:::

::: solution exr:anpt-transfer-log
Use @prop:anpt-transfer with $E(x) = \frac{x}{\log^2 x}$. We have $\frac{E(x)}{\log x} = \frac{x}{\log^3 x}$, and $\frac{\sqrt x}{\log x}$ is smaller than a constant times this. The integral is $\int_2^x \frac{dt}{\log^4 t}$. Cut it at $\sqrt x$: it is at most $\frac{\sqrt x}{\log^4 2} + \frac{16x}{\log^4 x} = O\big( \frac{x}{\log^3 x} \big)$.
:::

::: solution exr:anpt-minus-one
1. For $\log x \ge 2 \lvert a \rvert$ the geometric series gives $\frac{x}{\log x - a} = \frac{x}{\log x} + \frac{ax}{\log^2 x} + O_a\big( \frac{x}{\log^3 x} \big)$. By @prop:anpt-li-expansion with $K = 2$ and the assumption, $\pi(x) = \frac{x}{\log x} + \frac{x}{\log^2 x} + O\big( \frac{x}{\log^3 x} \big)$. Subtract. For $a \ne 1$ the difference has the size $\frac{x}{\log^2 x}$, and for $a = 1$ it is $O\big( \frac{x}{\log^3 x} \big)$. So $a = 1$ is the best for large $x$.
2. The differences $\pi(x) - \frac{x}{\log x - a}$ are as follows.

| $x$ | $a = 1$ | $a = 1.08366$ |
| --- | --- | --- |
| $10^6$ | $467.6$ | $-45.2$ |
| $10^{12}$ | $57\,718\,368$ | $-60\,615\,397$ |

At $10^6$ the value of Legendre is ten times better. At $10^{12}$ the two are nearly equal, and $a = 1$ is a little better.
:::

::: solution exr:anpt-dense
Let $0 < a < b$. We look for primes with $a < \frac pq < b$. Let $\varepsilon = \frac{b - a}{2a}$, so that $(1 + \varepsilon)\, a = \frac{a + b}{2} < b$. Take a prime $q$ so large that $aq \ge x_0(\varepsilon)$. By @cor:anpt-short-intervals there is a prime $p$ with $aq < p \le (1 + \varepsilon)\, aq < bq$. Divide by $q$.
:::

::: solution exr:anpt-reciprocal-log
1. Since $p_n \sim n \log n$, we have $p_n \ge \frac12 n \log n$ for large $n$, and also $p_n \ge n$. So $\frac{1}{p_n \log p_n} \le \frac{2}{n \log^2 n}$ for large $n$. The series $\sum \frac{1}{n \log^2 n}$ converges, because $\int_2^\infty \frac{dt}{t \log^2 t}$ is finite.
2. Let $f(t) = \frac{1}{t \log t}$, so that $-f'(t) = \frac{\log t + 1}{t^2 \log^2 t}$. Partial summation between $x$ and $Y$, and then $Y \to \infty$, gives
$$ \sum_{p > x} \frac{1}{p \log p} = -\frac{\pi(x)}{x \log x} + \int_x^\infty \pi(t)\, \frac{\log t + 1}{t^2 \log^2 t}\, dt . $$
The first term is $O\big( \frac{1}{\log^2 x} \big)$. The integrand is $\frac{1 + o(1)}{t \log^2 t}$ for $t \to \infty$, so the integral is $\frac{1 + o(1)}{\log x}$.

For $x = 10^7$ we have $\frac{1}{\log x} = 0.0620$. So the whole sum is about $1.5746 + 0.0620 = 1.6366$. The series converges slowly: the primes up to $10^7$ leave an error of $0.06$. The prime number theorem gives this error.
:::

::: solution exr:anpt-mobius-to-psi
Let $F(y) = \sum_{n \le y} f(n)$ with $f = \log - \tau + 2\gamma$. By @eq:ands-log-factorial and @thm:ands-divisor the main terms of the three sums are $y \log y - y$, $-y \log y - (2\gamma - 1)\, y$ and $2\gamma y$. Their sum is 0. So there is a constant $C$ with $\lvert F(y) \rvert \le C \sqrt y$ for $y \ge 1$.

Add @eq:anpt-mobius-bridge over $n \le x$, and use @lem:ands-hyperbola with $\frac xz$ and $z$, where $z \ge 1$ is fixed and $x \ge z$:
$$ \psi(x) - \lfloor x \rfloor = \sum_{a \le x/z} \mu(a)\, F\Big( \frac xa \Big) + \sum_{b \le z} f(b)\, M\Big( \frac xb \Big) - M\Big( \frac xz \Big)\, F(z) - 2\gamma . $$
The first sum is at most $C \sqrt x \sum_{a \le x/z} \frac{1}{\sqrt a} \le C \sqrt x \cdot 2 \sqrt{\frac xz} = \frac{2Cx}{\sqrt z}$ in absolute value. The second sum has finitely many terms, and each is $o(x)$ for $x \to \infty$, because $M(x) = o(x)$ and $b$ is bounded. The third term is $o(x)$ too. So
$$ \limsup_{x \to \infty} \frac{\lvert \psi(x) - \lfloor x \rfloor \rvert}{x} \le \frac{2C}{\sqrt z} $$
for every $z \ge 1$. Let $z \to \infty$. The upper limit is 0, and $\psi(x) \sim x$.
:::

::: solution exr:anpt-k-primes
For $k = 1$ this is the prime number theorem. Let $k \ge 2$ and $j = k - 1$, and let $l = \log \log x$. All constants depend on $k$.

*Two sums.* Let $\Omega(m)$ be the number of prime factors of $m$ with multiplicity, and $S(x) = \sum \frac1m$ over all $m \le x$ with $\Omega(m) = j$. We show $S(x) = \frac{l^j}{j!} + O(l^{j - 1})$. Let $P(x) = \sum_{p \le x} \frac1p = l + O(1)$ (@thm:ands-mertens). An $m$ with $j$ different primes comes from exactly $j!$ ordered tuples of primes, and any other $m$ from fewer. So $j!\, S(x) \ge P(x^{1/j})^j = (l + O(1))^j$. On the other side, the $m$ with different primes add at most $P(x)^j$ to $j!\, S(x)$. The others (there are none for $j = 1$) have the form $p^2 m'$ with $\Omega(m') = j - 2$, and they add at most $j! \sum_p \frac{1}{p^2} \cdot P(x)^{j - 2} = O(l^{j - 1})$.

In the same way, with ordered tuples and $\log m = \log p_1 + \dots + \log p_j$,
$$ \sum_{m \le x,\ \Omega(m) = j} \frac{\log m}{m} \le j \sum_{p \le x} \frac{\log p}{p} \cdot P(x)^{j - 1} = O(l^{j - 1} \log x) . $$

*Upper bound.* Write $n = mq$, where $q$ is the largest prime factor of $n$. Then $\Omega(m) = j$, and each prime in $m$ is at most $q \le \frac xm$. So $m \le \big( \frac xm \big)^{k - 1}$, which gives $m \le x^{1 - 1/k}$ and $\frac xm \ge x^{1/k}$. So $\pi_k(x) \le \sum_m \pi(\frac xm)$ over these $m$. Let $\varepsilon > 0$. For large $x$ every $\pi(\frac xm)$ is at most $(1 + \varepsilon) \frac{x}{m \log(x/m)}$. With $u = \frac{\log m}{\log x} \le 1 - \frac1k$ we have $\log \frac xm = (1 - u) \log x$ and $\frac{1}{1 - u} = 1 + \frac{u}{1 - u} \le 1 + ku$. So
$$ \pi_k(x) \le \frac{(1 + \varepsilon)\, x}{\log x} \Big( S(x) + \frac{k}{\log x} \sum_{m \le x,\ \Omega(m) = j} \frac{\log m}{m} \Big) = \frac{(1 + \varepsilon)\, x}{\log x} \Big( \frac{l^j}{j!} + O(l^{j - 1}) \Big) . $$

*Lower bound.* Take only the $m \le y = x^{1/(2k)}$ with $\Omega(m) = j$, and the primes $q$ with $y < q \le \frac xm$. Then $q$ is the largest prime factor of $mq$, so different pairs give different $n$. This gives $\pi_k(x) \ge \sum_{m \le y} \big( \pi(\frac xm) - y \big) \ge (1 - \varepsilon) \frac{x}{\log x}\, S(y) - y^2$ for large $x$. Here $y^2 \le \sqrt x$, and $\log \log y = l - \log 2k$. So $S(y) = \frac{l^j}{j!} + O(l^{j - 1})$. Since $\varepsilon$ was any positive number, the claim follows.
:::

::: solution exr:anpt-newman-power
Choose $R$ with $0 < R < 1$ such that the closed disc $\lvert w - 1 \rvert \le R$ lies in the open set. Let $\lvert f(w) \rvert \le B$ on this disc. Let $f_N(w) = \sum_{n < N} a_n w^n$, and
$$ K(w) = \frac{(w - w_+)(w - w_-)}{R^2} , \qquad K(1) = \frac{\lvert 1 - w_+ \rvert^2}{R^2} = 1 . $$
The point 0 is outside the disc. So with $C$ the circle $\lvert w - 1 \rvert = R$ the residue theorem gives
$$ f(1) - f_N(1) = \frac{1}{2\pi i} \oint_C \big( f(w) - f_N(w) \big)\, w^{-N} K(w)\, \frac{dw}{w - 1} . $$

*The factor.* Let $w = 1 + Re^{i\varphi}$ and $w_\pm = 1 + Re^{\pm i\varphi_0}$. Then $\lvert w \rvert^2 = 1 + 2R \cos \varphi + R^2$, and this is 1 for $\varphi = \varphi_0$. So $\lvert w \rvert^2 - 1 = 2R(\cos \varphi - \cos \varphi_0)$. Also $(e^{i\varphi} - e^{i\varphi_0})(e^{i\varphi} - e^{-i\varphi_0}) = e^{i\varphi}(2 \cos \varphi - 2 \cos \varphi_0)$. So
$$ \lvert K(w) \rvert = \lvert 2 \cos \varphi - 2 \cos \varphi_0 \rvert = \frac{\big\lvert \lvert w \rvert^2 - 1 \big\rvert}{R} . $$
We write $r = \lvert w \rvert$. On $C$ we have $\frac{\lvert dw \rvert}{\lvert w - 1 \rvert} = d\varphi$, so a bound $b$ for the integrand without $\frac{dw}{w - 1}$ gives a contribution of at most $b$.

*Inside the unit circle.* Let $\varepsilon_N$ be the least upper bound of $\lvert a_n \rvert$ for $n \ge N$. For $r < 1$ we have $\lvert f(w) - f_N(w) \rvert \le \varepsilon_N \frac{r^N}{1 - r}$. The bound is $\frac{\varepsilon_N}{1 - r} \cdot \frac{1 - r^2}{R} \le \frac{2\varepsilon_N}{R}$, and this tends to 0.

*Outside, the part with $f$.* For $r > 1$ we have $r \le 1 + R \le 2$, so $\lvert K(w) \rvert \le \frac{3(r - 1)}{R}$. For $j \ge 1$ we have $r^j \ge 1 + j(r - 1)$, so $r^{-j}(r - 1) \le \frac1j$. With $j = N$ the bound is $\frac{3B}{RN}$, and this tends to 0.

*Outside, the part with $f_N$.* The bound is $\frac3R \sum_{n < N} \lvert a_n \rvert\, r^{-(N - n)}(r - 1)$. Fix a number $H$, and let $N > H$. The terms with $n \ge H$ add at most $\varepsilon_H \sum_{j \ge 1} r^{-j}(r - 1) = \varepsilon_H$. The terms with $n < H$ add at most $\frac{\varepsilon_0 H}{N - H}$. For $N \to \infty$ the upper limit of this part is at most $\frac{3 \varepsilon_H}{R}$. This holds for every $H$, and $\varepsilon_H \to 0$. So the limit is 0.

All parts tend to 0, and $f_N(1) \to f(1)$. The condition $a_n \to 0$ is needed: for $a_n = (-1)^n$ the function $\frac{1}{1 + w}$ is holomorphic at 1, but the series diverges.
:::

::: solution exr:anpt-liouville
*First way.* The numbers $1 + \lambda(n)$ are 0 or 2, and their sums are $\lfloor x \rfloor + L(x) = O(x)$. By @exr:ands-squarefree-series the series of $\lambda(n)$ is $\frac{\zeta(2s)}{\zeta(s)}$. The function $\zeta(2s)$ is holomorphic for $\sigma > \frac12$, and $\frac{1}{\zeta(s)}$ is holomorphic on an open set that contains all $s$ with $\sigma \ge 1$. So $\zeta(s) + \frac{\zeta(2s)}{\zeta(s)}$ satisfies the hypothesis of @thm:anpt-tauberian with $c = 1$. This gives $\lfloor x \rfloor + L(x) \sim x$, so $L(x) = o(x)$.

*Second way.* Write $n = d^2 m$. The formula for $\lambda$ gives $L(x) = \sum_{d \le \sqrt x} M\big( \frac{x}{d^2} \big)$. Let $\varepsilon > 0$. There is a constant $C_\varepsilon$ with $\lvert M(y) \rvert \le \varepsilon y + C_\varepsilon$ for all $y \ge 1$. So $\lvert L(x) \rvert \le \varepsilon x \sum_d \frac{1}{d^2} + C_\varepsilon \sqrt x$, and $\limsup \frac{\lvert L(x) \rvert}{x} \le \varepsilon\, \zeta(2)$. This holds for every $\varepsilon > 0$.

The values are $L(10^2) = -2$, $L(10^4) = -94$ and $L(10^6) = -530$.
:::

::: solution exr:anpt-one-sided
1. Let $b_n = a_n + 1 \ge 0$. The sums are $A(x) + \lfloor x \rfloor = O(x)$, the series is $F(s) + \zeta(s)$, and the constant is $c + 1$. By part (b) $\frac{A(x) + \lfloor x \rfloor}{x} \to c + 1$. Subtract $\frac{\lfloor x \rfloor}{x} \to 1$.
2. We may suppose $K > 0$. The series of $\overline{a_n}$ is $\overline{F(\bar s)}$. It extends in the same way, to the mirror image of the open set, with the constant $\bar c$. So the series of $\operatorname{Re} a_n = \frac12 (a_n + \overline{a_n})$ has the constant $\operatorname{Re} c$, and the series of $\operatorname{Im} a_n$ has the constant $\operatorname{Im} c$. The numbers $\frac{\operatorname{Re} a_n}{K}$ and $\frac{\operatorname{Im} a_n}{K}$ are real and at least $-1$. Use part 1 for each and multiply by $K$.
3. The terms are $a_n = -n$ for even $n$. They have no lower bound, so no positive multiple of the sequence satisfies the condition of part 1.
:::

::: solution exr:anpt-ordered-products
1. For real $s > 1$ each term $n^{-s}$ with $n \ge 2$ decreases, so $\zeta$ is strictly decreasing and continuous. It tends to infinity for $s \to 1$ and to 1 for $s \to \infty$. So it takes the value 2 exactly once. For $\sigma > \rho$ we have $\lvert \zeta(s) - 1 \rvert \le \zeta(\sigma) - 1 < 1$. The number of products of $n$ with $k$ factors is the coefficient of $n^{-s}$ in $(\zeta(s) - 1)^k$. At the real point $\sigma$ all terms are $\ge 0$ and the sum over $k$ is finite. So we may change the order of the sums over $n$ and $k$ at $s$, and @eq:anpt-ordered-series holds for $\sigma > \rho$.
2. Suppose that $\zeta(\rho + it) = 2 = \zeta(\rho)$. The real part of the difference is $\sum_{n \ge 1} n^{-\rho} \big( 1 - \cos(t \log n) \big) = 0$. All terms are $\ge 0$, so all are 0. For $n = 2$ and $n = 3$ this says $t \log 2 = 2\pi a$ and $t \log 3 = 2\pi b$ with integers $a$ and $b$. If $t \ne 0$, then $a$ and $b$ are not 0 and have the same sign. Then $a \log 3 = b \log 2$, so $3^{\lvert a \rvert} = 2^{\lvert b \rvert}$. This contradicts unique factorization. So $t = 0$.
3. We have $\zeta'(\rho) = -\sum \frac{\log n}{n^\rho} < 0$, so $2 - \zeta(s)$ has a simple zero at $\rho$. By parts 1 and 2 it has no other zero with $\sigma \ge \rho$. So $F(s) - \frac{c}{s - \rho}$ with $c = -\frac{1}{\zeta'(\rho)}$ is holomorphic on an open set that contains all $s$ with $\sigma \ge \rho$. In particular it is $C^1$ up to the line. By @prop:ands-integral-formula and @cor:anpt-ikehara-power $\sum_{n \le x} h(n) \sim C x^\rho$ with $C = \frac c\rho = -\frac{1}{\rho\, \zeta'(\rho)}$. With $\rho = 1.728647$ and $\zeta'(\rho) = -1.81815$ this is $C = 0.318174$.
:::

::: solution exr:anpt-elementary
Constants in $O$ are absolute. We use $\psi(y) \le 4y$ for $y \ge 1$, and $\sum_{n \le x} \frac{\Lambda(n)}{n} = \log x + O(1)$ (@thm:ands-mertens).

*Part 1.* By partial summation $\sum_{n \le x} \Lambda(n) \log n = \psi(x) \log x + O(x)$. Put this and $\psi(y) = y + R(y)$ into @eq:anpt-selberg-lambda. The main terms cancel, and for $x \ge 1$
$$ R(x) \log x + \sum_{n \le x} \Lambda(n)\, R\Big( \frac xn \Big) = O(x) . $$
Call this (A). Let $x \ge 2$. Multiply (A) by $\log x$. Then take (A) at $\frac xm$, multiply it by $\Lambda(m)$ and add over $m \le x$:
$$ \sum_{m \le x} \Lambda(m)\, R\Big( \frac xm \Big) \log \frac xm + \sum_{mn \le x} \Lambda(m) \Lambda(n)\, R\Big( \frac{x}{mn} \Big) = O\Big( x \sum_{m \le x} \frac{\Lambda(m)}{m} \Big) = O(x \log x) . $$
Subtract the second equation from the first. Since $\log x - \log \frac xm = \log m$,
$$ R(x) \log^2 x = -\sum_{n \le x} \Lambda(n) \log n\; R\Big( \frac xn \Big) + \sum_{ab \le x} \Lambda(a) \Lambda(b)\, R\Big( \frac{x}{ab} \Big) + O(x \log x) . $$
Take absolute values. The two weights add up to $\Lambda_2(n)$.

*Part 2.* Let $b_1 = 0$ and $b_n = \Lambda_2(n) - 2 \int_{n - 1}^n \log t\, dt$ for $n \ge 2$. By @eq:anpt-selberg-lambda the sums $\beta(y) = \sum_{n \le y} b_n$ are $O(y)$. Let $G(y) = \psi(y) + y$. This function increases, $G(y) \le 5y$, and
$$ \big\lvert \lvert R(y) \rvert - \lvert R(y') \rvert \big\rvert \le G(y) - G(y') \qquad (y \ge y' \ge 1) . $$
Let $N = \lfloor x \rfloor$. Partial summation gives
$$ \sum_{n \le x} b_n \Big\lvert R\Big( \frac xn \Big) \Big\rvert = \sum_{n < N} \beta(n) \Big( \Big\lvert R\Big( \frac xn \Big) \Big\rvert - \Big\lvert R\Big( \frac{x}{n + 1} \Big) \Big\rvert \Big) + \beta(N) \Big\lvert R\Big( \frac xN \Big) \Big\rvert . $$
With $\lvert \beta(n) \rvert \le Cn$ this is at most $C \sum_{n < N} n \big( G(\frac xn) - G(\frac{x}{n + 1}) \big) + O(x)$. The sum over $n$ is at most $\sum_{n \le N} G(\frac xn) \le 5x \sum_{n \le N} \frac1n = O(x \log x)$. So we may replace $\Lambda_2(n)$ by $2 \int_{n - 1}^n \log t\, dt$.

For $n - 1 \le t \le n$ the numbers $\lvert R(\frac xn) \rvert$ and $\lvert R(\frac xt) \rvert$ differ by at most $G(\frac{x}{n - 1}) - G(\frac xn)$. The weight is at most $2 \log n \le 2(n - 1)$. So the same sum bounds the error when we replace $R(\frac xn)$ by $R(\frac xt)$ under the integral. The rest of the integral, from $N$ to $x$, is $O(\log x)$. The result is
$$ \lvert R(x) \rvert \log^2 x \le 2 \int_1^x \Big\lvert R\Big( \frac xt \Big) \Big\rvert \log t\, dt + O(x \log x) . $$
Let $x = e^\xi$ and $t = e^{\xi - u}$. Then $\lvert R(\frac xt) \rvert\, dt$ becomes $e^u \lvert V(u) \rvert\, e^{\xi - u}\, du = e^\xi \lvert V(u) \rvert\, du$. Divide by $e^\xi$. This is the claim, for $\xi \ge 1$.

*Part 3.* With $t = e^u$ and partial summation
$$ \int_0^\xi V(u)\, du = \int_1^x \frac{\psi(t)}{t^2}\, dt - \log x = \sum_{n \le x} \frac{\Lambda(n)}{n} - \frac{\psi(x)}{x} - \log x = O(1) . $$
The integral over $[a, b]$ is a difference of two such integrals, so it is at most a constant $C_0$ in absolute value.

Let $2 \le x < y \le 2x$. Take the difference of @eq:anpt-selberg-lambda at $y$ and at $x$. All terms are $\ge 0$, so
$$ (\psi(y) - \psi(x)) \log x \le 2y \log y - 2x \log x + O(x) = 2(y - x) \log x + 2y \log \frac yx + O(x) . $$
So $0 \le \psi(y) - \psi(x) \le 2(y - x) + O\big( \frac{x}{\log x} \big)$. Subtract $y - x$: $\lvert R(y) - R(x) \rvert \le (y - x) + O\big( \frac{x}{\log x} \big)$. With $x = e^u$ and $y = e^{u + v}$, divide by $e^{u + v}$:
$$ \lvert V(u + v) \rvert \le \lvert V(u) \rvert + (1 - e^{-v}) + O\Big( \frac1u \Big) \le \lvert V(u) \rvert + v + O\Big( \frac1u \Big) . $$
For $1 \le u$ we have $x \ge e$, so this covers the claim.

*Part 4.* $V$ is bounded, so $\alpha$ is finite. Let $\beta = \limsup_{\xi \to \infty} \frac1\xi \int_0^\xi \lvert V(u) \rvert\, du$.

*First $\alpha \le \beta$.* We have $\int_0^\xi (\xi - u)\, \lvert V(u) \rvert\, du = \int_0^\xi \big( \int_0^w \lvert V(u) \rvert\, du \big)\, dw$. For $\varepsilon > 0$ the inner integral is at most $(\beta + \varepsilon)\, w + O_\varepsilon(1)$. So part 2 gives $\xi^2 \lvert V(\xi) \rvert \le (\beta + \varepsilon)\, \xi^2 + O_\varepsilon(\xi)$, and $\alpha \le \beta + \varepsilon$ for every $\varepsilon > 0$.

*Then $\beta < \alpha$ if $\alpha > 0$.* Let $\ell = \min\big( \frac\alpha2, \log 2 \big)$, and choose $L$ with $L\alpha \ge C_0 + \frac32 \ell\alpha$. These numbers do not depend on $\varepsilon$. Let $0 < \varepsilon < 1$. For all large $a$ we have $\lvert V(u) \rvert \le \alpha + \varepsilon$ on $[a, a + L]$. We show
$$ \int_a^{a + L} \lvert V(u) \rvert\, du \le L(\alpha + 2\varepsilon) - \frac{\ell\alpha}{2} . $$
Case 1: $V$ has no change of sign on $[a, a + L - \ell]$. Then the integral of $\lvert V \rvert$ over this interval is $\lvert \int V \rvert \le C_0$. The rest is at most $\ell(\alpha + \varepsilon)$. The sum is at most $L\alpha - \frac32 \ell\alpha + \ell\alpha + \ell\varepsilon$, and $\ell < L$.

Case 2: $V$ changes its sign there. $V$ is continuous apart from jumps of the height $\frac{\Lambda(n)}{n}$ at the points $u = \log n$. So there is a point $u_0$ in $[a, a + L - \ell]$ where $V(u_0) = 0$, or where $V$ jumps from one sign to the other. In both cases $\lvert V(u_0) \rvert \le u_0 e^{-u_0} \le \varepsilon$ for large $a$. By part 3 $\lvert V(u_0 + v) \rvert \le v + 2\varepsilon$ for $0 \le v \le \ell$ and large $a$. So the integral over $[u_0, u_0 + \ell]$ is at most $\frac{\ell^2}{2} + 2\varepsilon\ell \le \frac{\ell\alpha}{4} + 2\varepsilon\ell$. The rest of $[a, a + L]$ gives at most $(L - \ell)(\alpha + \varepsilon)$. The sum is at most $L(\alpha + 2\varepsilon) - \frac34 \ell\alpha$.

Now cover $[a, \xi]$ by intervals of the length $L$. The result is $\beta \le \alpha + 2\varepsilon - \frac{\ell\alpha}{2L}$ for every $\varepsilon$ with $0 < \varepsilon < 1$. So $\beta \le \alpha - \frac{\ell\alpha}{2L} < \alpha$. This contradicts $\alpha \le \beta$. So $\alpha = 0$, which means $\psi(x) - x = o(x)$.

*Part 5.* Selberg works with $\theta$ in place of $\psi$, and with sums in place of integrals. His inequality (2.14) is $\lvert R(x) \rvert \le \frac{1}{\log x} \sum_{n \le x} \lvert R(\frac xn) \rvert$ with the error $O\big( \frac{x \log \log x}{\log x} \big)$. A footnote mentions a version with the factor $\frac{2}{\log^2 x}$ and the error $O\big( \frac{x}{\log x} \big)$, which is near to our part 2. His Section 3 has both facts of our part 3. He finds in each interval $(x, e^{K/\delta} x)$ a shorter interval on which $\lvert R(z) \rvert < 4\delta z$. This is our point $u_0$ with the interval after it. In Section 4 a bound $\lvert R(x) \rvert < \alpha x$ gives a better one, and he repeats this step. We used the upper limit, so one step is enough. The introduction describes the first proof, which used the theorem of Erdős on the primes between $x$ and $x + \delta x$. For this theorem read [@erdos1949].
:::

::: solution exr:anpt-zagier
1. Let $\Phi(s) = \sum_p \frac{\log p}{p^s}$. The first three steps are (I) the Euler product of $\zeta(s)$, (II) the continuation of $\zeta(s) - \frac{1}{s - 1}$ to $\sigma > 0$ and (III) $\theta(x) = O(x)$. Step (IV) says that $\zeta(s)$ has no zero with $\sigma \ge 1$, and that $\Phi(s) - \frac{1}{s - 1}$ is holomorphic there. Step (V) says that $\int_1^\infty \frac{\theta(x) - x}{x^2}\, dx$ converges, and (VI) is $\theta(x) \sim x$. In this book (I) is @thm:ands-euler-product, (II) is @thm:gz-zeta-continuation and (III) follows from @thm:cheb-bounds. For (IV) see @thm:gz-no-zeros-line and @lem:anpt-log-derivative. (V) and (VI) are parts (a) and (b) of @thm:anpt-tauberian. The analytic theorem is @thm:anpt-newman.
2. For $\sigma > 1$ we have $-\frac{\zeta'(s)}{\zeta(s)} = \sum_p \sum_{j \ge 1} \frac{\log p}{p^{js}} = \sum_p \frac{\log p}{p^s - 1}$. The difference to $\Phi(s)$ is $\sum_p \frac{\log p}{p^s (p^s - 1)}$. Let $\sigma \ge \sigma_0 > \frac12$. Then $\lvert p^s - 1 \rvert \ge p^{\sigma_0} - 1 \ge \big( 1 - 2^{-1/2} \big)\, p^{\sigma_0}$. So the terms are at most $4\, p^{-2\sigma_0} \log p$ in absolute value, and the sum of these bounds is finite. The series converges uniformly for $\sigma \ge \sigma_0$, and its sum is holomorphic for $\sigma > \frac12$.
3. Let $\alpha \ne 0$ be real, and let $\zeta$ have zeros of the multiplicities $m \ge 0$ at $1 + i\alpha$ and $\nu \ge 0$ at $1 + 2i\alpha$. The points $1 - i\alpha$ and $1 - 2i\alpha$ have the same multiplicities. By part 2 $\varepsilon\, \Phi(1 + \varepsilon + i\beta)$ tends for $\varepsilon \to 0$ to $1$, $-m$ and $-\nu$ if $\beta$ is $0$, $\pm \alpha$ and $\pm 2\alpha$ respectively. Now
$$ \sum_{r = -2}^2 \binom{4}{2 + r}\, \Phi(1 + \varepsilon + ir\alpha) = \sum_p \frac{\log p}{p^{1 + \varepsilon}} \big( p^{i\alpha/2} + p^{-i\alpha/2} \big)^4 \ge 0 , $$
since the bracket is the real number $2 \cos \frac{\alpha \log p}{2}$. Multiply by $\varepsilon$ and let $\varepsilon \to 0$. This gives $6 - 8m - 2\nu \ge 0$. So $m = 0$, because $m$ is an integer. The inequality is the known one: $\big( 2 \cos \frac\alpha2 \big)^4 = (2 + 2 \cos \alpha)^2 = 2(3 + 4 \cos \alpha + \cos 2\alpha)$.
4. The source says that the integral with $g$ over $C_-$ tends to 0, because $e^{zT}$ tends to 0 fast and uniformly on compact sets in $\operatorname{Re} z < 0$. But $C_-$ is not such a set: it ends at $\pm iR$. The missing detail is a bound for the short arcs near these points. The rest of the integrand is at most $M$ there. So the parts of the arcs with $-\eta \le \operatorname{Re} z \le 0$ contribute at most a constant times $M\eta$ for every $T$. On the rest of $C_-$ the convergence is uniform. First take a small $\eta$ and then a large $T$. Our proof computes the integral over the arcs, and it gets the bound $\frac{2M}{\pi T}$.
:::

::: solution exr:anpt-count-program
The function `PrimeCount` of @sec:anpt-computing is such a program. It gives the values $4, 25, 168, 1229, 9592, 78\,498$ of the table, and $\pi(10^{10}) = 455\,052\,511$. It needs $614\,552$ subtractions for $x = 10^8$ and $15\,697\,618$ for $x = 10^{10}$.

The quotient of the two counts is $25.5$. The bound $x^{3/4}$ would give $100^{3/4} = 31.6$. The count is smaller because only the primes $p$ need a subtraction, and not all integers. The density of the primes gives a factor of the size $\frac{1}{\log x}$, and $31.6 \cdot \frac{8}{10} = 25.3$.
:::

::: solution exr:anpt-lean
The bound says $\lvert \psi(x) - \theta(x) \rvert \le 2 \sqrt x \log x$ for $x \ge 1$. So the difference is $O(\sqrt x \log x)$, and this is $o(x)$. The statement $\psi \sim x$ means that $\psi(x) - x$ is $o(x)$, and $\psi(x) - x$ is the sum of $\psi(x) - \theta(x)$ and $\theta(x) - x$.

```lean
import Mathlib.NumberTheory.LSeries.WeakPNT

open Filter Asymptotics Chebyshev

theorem psi_of_theta (h : θ ~[atTop] (id : ℝ → ℝ)) : ψ ~[atTop] (id : ℝ → ℝ) := by
  have hb : (fun x ↦ ψ x - θ x) =O[atTop] fun x ↦ √x * Real.log x := by
    refine IsBigO.of_bound 2 ?_
    filter_upwards [eventually_ge_atTop 1] with x hx
    have h1 := abs_psi_sub_theta_le_sqrt_mul_log hx
    have h2 : 0 ≤ √x * Real.log x := mul_nonneg (Real.sqrt_nonneg x) (Real.log_nonneg hx)
    rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg h2]
    linarith
  have hl : (fun x ↦ √x * Real.log x) =o[atTop] (id : ℝ → ℝ) := by
    have h1 := (isBigO_refl (fun x : ℝ ↦ √x) atTop).mul_isLittleO
      (isLittleO_log_rpow_atTop (r := 1 / 2) (by norm_num))
    refine h1.congr' EventuallyEq.rfl ?_
    filter_upwards [eventually_ge_atTop 0] with x hx
    rw [← Real.sqrt_eq_rpow, Real.mul_self_sqrt hx, id]
  have hs : ψ - (id : ℝ → ℝ) = (fun x ↦ ψ x - θ x) + (θ - id) := by
    ext x
    simp
  rw [IsEquivalent, hs]
  exact (hb.trans_isLittleO hl).add h
```

Mathlib also has the first half as `Chebyshev.isLittleO_psi_sub_theta_id`, which makes the proof much shorter: `(isLittleO_psi_sub_theta_id.add h).congr_left fun x ↦ by simp`.
:::
