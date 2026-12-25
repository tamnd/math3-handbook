---
title: Solutions
---

## Check yourself

::: answer chk:acf-exponential-growth
1. The growth rates are 3, $27/4$ and 5. For $\binom{3n}{n}$ the ratios are $\frac{(3n + 3)(3n + 2)(3n + 1)}{(n + 1)(2n + 2)(2n + 1)} \to 27/4$. For the third sequence, condition 2 of @def:acf-growth-rate needs only infinitely many $n$.
2. $3 - 15/(2n) = 3\bigl(1 - \frac{5}{2n}\bigr)$, so $K = 3$ and $\beta = -5/2$.
3. $1 - x - 2x^2 = (1 - 2x)(1 + x)$ has the roots $1/2$ and $-1$, so the growth rate is 2. The roots of $4 + x^2$ are $\pm 2i$, so the growth rate is $1/2$.
:::

::: answer chk:acf-radius-link
1. The growth rates are 4 and 0, so the radii are $1/4$ and $\infty$.
2. At the roots $(-1 \pm \sqrt5)/2$ of $1 - z - z^2$. The nearer one is $1/\varphi \approx 0.618$, so $R = 1/\varphi$ and the growth rate is $\varphi$.
3. The coefficients are nonnegative, the function is finite for $0 \le r < 1$ and tends to $\infty$ as $r \to 1$. So $R = 1$.
:::

::: answer chk:acf-poles
1. For the first function $\rho = 1/2$ is simple, with $Q_1(1/2) = (1 - 1/2)^2 = 1/4$, so $a_n \sim 4 \cdot 2^n$. The exact value is $2^{n+2} - n - 3$. For the second, $m = 2$ and $Q_1 = 1$, so $a_n \sim n 2^n$; the exact value is $(n + 1) 2^n$.
2. The series is $1/(1 - 2x) - 2/(1 - x)$. The simple root $1/2$ gives $2^n$, and the root 1 of the larger absolute value gives the term $-2$.
3. For $1/(1 - x^3)$ the three cube roots of 1 are dominant. For the second function only $1/2$ is dominant.
:::

::: answer chk:acf-saddle-bound
1. $a(r) = 2nr/(1 + r) = n$ gives $r = 1$, and the bound is $4^n$. For $n = 5$ it is 1024, against $\binom{10}{5} = 252$.
2. $a(r) = r/(1 - r)$, and the saddle point is $r = n/(n + 1)$. The bound is $(n + 1)(1 + 1/n)^n < e(n + 1)$, for the true value 1.
3. $r_3 \approx 1.05$, and the bound is $6 \, e^{3/r_3 - 1}/r_3^3 \approx 33.2$, against $B_3 = 5$.
:::

::: answer chk:acf-saddle-point-link
1. $a(r) = b(r) = 2r$, so $r_n = n/2$ and $b(r_n) = n$. The estimate is $e^n/\bigl((n/2)^n \sqrt{2\pi n}\bigr) = 2^n \big/ \bigl(\sqrt{2\pi n}(n/e)^n\bigr)$, which is $2^n/n!$ by Stirling's formula.
2. $b(r_5) = 5(1 + r_5) \approx 11.63$, and the estimate is $120 \, e^{e^{r_5} - 1}/\bigl(r_5^5 \sqrt{2\pi \cdot 11.63}\bigr) \approx 54.4$, against 52.
3. Here $r_n = n/(n + 1)$ and $b(r_n) = n(n + 1)$, and the estimate is about $e/\sqrt{2\pi} \approx 1.08$, against $a_n = 1$. Condition 2 fails: the weights $r^k(1 - r)$ form a geometric distribution, which is not close to a normal one.
:::

::: answer chk:acf-singularity-link
1. $\binom{2n}{n} = 4^n [z^n](1 - z)^{-1/2} \sim 4^n/\sqrt{\pi n}$, and $[z^n](1 - z)^{-3/2} \sim n^{1/2}/\Gamma(\tfrac32) = 2\sqrt{n/\pi}$.
2. The singularities are $1/2$ and $1$, and $1/2$ is dominant. Near $1/2$ the factor $1/(1 - z)$ tends to 2, so the coefficients are asymptotic to $2 \cdot 2^n \cdot \bigl(-1/(2\sqrt\pi n^{3/2})\bigr) = -2^n/(\sqrt\pi \, n^{3/2})$.
3. $\Gamma(\tfrac12) = -\tfrac12 \Gamma(-\tfrac12)$ gives $\Gamma(-\tfrac12) = -2\sqrt\pi$. Then $\Gamma(-\tfrac32) = \Gamma(-\tfrac12)/(-\tfrac32) = \tfrac43\sqrt\pi$, and $[z^n](1 - z)^{3/2} \sim \frac{3}{4\sqrt\pi} n^{-5/2}$.
:::

::: answer chk:acf-partitions
1. The upper bound is $e^{\pi\sqrt{20/3}} \approx 3333$, and the lower bound $e^{2\sqrt{10} - 2\log 10 - 6} \approx 0.014$ is trivial. Both hold for $p(10) = 42$.
2. The formula gives $e^{\pi\sqrt{10/3}}/(20\sqrt3) \approx 8.94$, so the ratio is about $1.28$.
3. The formula is about $2.44 \cdot 10^{31}$, so $p(1000)$ has 32 digits.
:::

## Exercises

::: solution exr:acf-growth-small
1. 3, since $3^n/n$ is the larger term and $n^5 2^n = O(2.5^n)$.
2. The ratios tend to $\frac{4^4}{3^3} = \frac{256}{27}$.
3. 2: $\lvert a_n \rvert \le 2^n$, and $\lvert a_n \rvert = 2^n$ for $n$ divisible by 3.
4. $n!/(2n)! \le 1/n!$ has the growth rate 0. $(n!)^2/(2n)! = 1/\binom{2n}{n}$ lies between $4^{-n}$ and $(2n + 1)4^{-n}$, so its growth rate is $1/4$.
:::

::: solution exr:acf-dominant-pole
1. $1 - 3x + 2x^2 = (1 - x)(1 - 2x)$, the dominant root is $1/2$ with $Q_1(1/2) = 1/2$, so $a_n \sim 2^{n+1}$. Indeed $a_n = 2^{n+1} - 1$.
2. The roots are $1/2$ with multiplicity 3 and $-1/3$, and $-1/3$ is nearer to 0. It is simple, with $P(-1/3) = 2/3$ and $Q_1(-1/3) = (5/3)^3$, so $a_n \sim \frac{18}{125} (-3)^n$. The triple root loses to the nearer simple root.
3. The root 1 has multiplicity 2 and $-1$ has multiplicity 1, so $a_n \sim n/Q_1(1) = n/2$, with $Q_1(x) = 1 + x$. The exact count $\lfloor n/2 \rfloor + 1$ agrees.
:::

::: solution exr:acf-factorial-bound
1. For $n = 10$ the three bounds are $e^5/5^{10} \approx 1.5 \cdot 10^{-5}$, $e^{10}/10^{10} \approx 2.2 \cdot 10^{-6}$ and $e^{20}/20^{10} \approx 4.7 \cdot 10^{-5}$, against $1/10! \approx 2.8 \cdot 10^{-7}$. The saddle point $r = n$ is the best.
2. $2^n/n! \le e^{2r}/r^n$, and $a(r) = 2r = n$ gives $r = n/2$ and the bound $(2e/n)^n$.
3. $\binom{m}{n} \le (1 + r)^m / r^n \le e^{mr}/r^n$, and $r = n/m$ gives $e^n (m/n)^n$.
:::

::: solution exr:acf-fibonacci-error
1. $\frac{1}{1 - x - x^2} = \frac{1}{\sqrt5}\Bigl(\frac{\varphi}{1 - \varphi x} - \frac{\psi}{1 - \psi x}\Bigr)$ with $\psi = -1/\varphi$, so $F_{n+1} = (\varphi^{n+1} - \psi^{n+1})/\sqrt5$, and the error is $-\psi^{n+1}/\sqrt5 = \pm\varphi^{-n-1}/\sqrt5$.
2. Newton's method from $x = 0.5$ gives $\rho \approx 0.543689$, so the growth rate is $1/\rho \approx 1.839287$. The constant is $-\rho/\bigl(\rho Q'(\rho)\bigr) = 1/(1 + 2\rho + 3\rho^2) \approx 0.336228$.
3. The nearest integer to $0.336228 \cdot 1.839287^n$ is the tribonacci number for all $n \le 30$. The other two roots of $1 - x - x^2 - x^3$ are complex conjugates, and the product of the three roots is 1, so their absolute value is $1/\sqrt\rho \approx 1.3562$. Their terms decrease like $0.7374^n$ and stay below $\tfrac12$.
:::

::: solution exr:acf-surjections
1. $k! \, S(n, k) = \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n$, and the term $j = 0$ is $k^n$. The others are $O\bigl((k - 1)^n\bigr)$.
2. The function $2 + z - e^z$ is 0 at $\rho$, and its derivative there is $1 - e^\rho = -(1 + \rho)$, which is not 0. The other zeros are a real one near $-1.84$ and complex ones of absolute value at least $7.64$, which Newton's method finds. So the pole at $\rho$ is simple and dominant, with $(1 - z/\rho)A(z) \to 1/\bigl(\rho(1 + \rho)\bigr)$, and @thm:acf-meromorphic gives $a_n/n! \sim 1/\bigl((1 + \rho)\rho^{n+1}\bigr)$.
3. The ratio of the formula to the count is $1.174$ for $n = 5$, $0.986$ for $n = 10$ and $0.99988$ for $n = 20$.
:::

::: solution exr:acf-no-short-cycles
1. By the exponential formula of Chapter 8, a permutation is a set of cycles, and the cycles of length $k \ge 3$ have the series $\sum_{k \ge 3} z^k/k = -\log(1 - z) - z - z^2/2$. Its exponential is $e^{-z - z^2/2}/(1 - z)$.
2. The function is analytic except at $z = 1$, where $(1 - z)A(z) \to e^{-3/2}$. So @thm:acf-meromorphic gives $a_n/n! = e^{-3/2} + O(r^{-n})$ for every $r > 1$, and $a_n \sim n! \, e^{-3/2}$. The answer to the question is no. The error of $a_n$ is only $O(n!/r^n)$, and this bound does not tend to $0$, since $n!$ grows faster than $r^n$. The counts are $1, 0, 0, 2, 6, 24, 160, 1140, \dots$. For $n = 5$ we have $a_5 = 24$, but $5! \, e^{-3/2} \approx 26.8$. For $n = 10$ we have $a_{10} = 809856$, but $10! \, e^{-3/2} \approx 809694.7$. Only the ratio is close: $a_{10}/10! \approx 0.223175$, against $e^{-3/2} \approx 0.223130$. For the derangements the coefficients of $e^{-z}$ are $\pm 1/k!$, and this makes the error small. The coefficients of $e^{-z - z^2/2}$ do not fall as fast.
3. The series is $e^{-H_m(z)}/(1 - z)$ with $H_m(z) = \sum_{k \le m} z^k/k$, and $a_n/n! \to e^{-H_m}$ with $H_m = 1 + \frac12 + \dots + \frac1m$.
:::

::: solution exr:acf-bell-bound
1. With $r = \log n$, $e^{e^r - 1} = e^{n - 1}$, and $r^n = (\log n)^n$.
2. $n! \le e \, n^{n+1} e^{-n}$, so $B_n \le e \, n^{n+1} e^{-n} e^{n - 1}/(\log n)^n = n(n/\log n)^n$.
3. For $n = 10$ the bound is about $2.4 \cdot 10^7$, against $115975$, and the bound at the saddle point is about $1.6 \cdot 10^6$.
:::

::: solution exr:acf-motzkin-growth
1. The number of words of length $n$ in $U$, $F$ and $D$ is $3^n$.
2. By @ex:acf-catalan-growth, $C_k \ge 4^k/\bigl((k + 1)(2k + 1)\bigr) \ge 4^k/(n + 1)^2$ for $2k \le n$. So $M_n \ge \sum_k \binom{n}{2k} 4^k/(n + 1)^2 = \bigl(3^n + (-1)^n\bigr)/\bigl(2(n + 1)^2\bigr)$. The identity is $\bigl((1 + 2)^n + (1 - 2)^n\bigr)/2$.
3. Both bounds have the $n$th root tending to 3. @ex:acf-motzkin finds the factor $n^{-3/2}$ that the bounds leave open.
:::

::: hint exr:acf-saddle-variance
1. Differentiate $a(r) = \sum k a_k r^k / A(r)$ and multiply by $r$.
2. If $a_m > 0$ for some $m > N$, then $a(r) \ge m \, a_m r^m / A(r)$ and the weights move to large $k$. Show that the weight of $\{k \le N\}$ tends to 0.
3. Bound the integrand of @eq:acf-cauchy by its maximum.
:::

::: hint exr:acf-central-binomial
1. $a(r) = 2nr/(1 + r)$ and $b(r) = 2nr/(1 + r)^2$.
2. $\cos^{2n}(\theta/2) = e^{2n \log\cos(\theta/2)}$, and $\log\cos(\theta/2) = -\theta^2/8 + O(\theta^4)$. Split at $\lvert\theta\rvert = n^{-2/5}$. The odd part of the integrand integrates to 0.
3. The saddle point is $r = 1/2$, with $b = 2n/3$, and the estimate is $\frac{27^n}{4^n}\sqrt{\frac{3}{4\pi n}}$.
:::

::: hint exr:acf-involutions
1. $r = \bigl(\sqrt{1 + 4n} - 1\bigr)/2$.
2. Write $r = \sqrt n - \tfrac12 + \varepsilon$ and expand $r + r^2/2 - n \log r$ up to terms that tend to 0. The terms of order $\sqrt n$ give $e^{\sqrt n}$, and the constants give $e^{-1/4}$.
3. The closed form gives $0.923$, $0.973$ and $0.991$; the estimate @eq:acf-saddle-estimate gives $1.014$, $1.0016$ and $1.00017$.
:::

::: hint exr:acf-schroeder
1. The product is $1 - x(\rho + 1/\rho) + x^2$, and $\rho + 1/\rho = 6$.
2. Near $\rho$, $R(x) = c_0 - \frac{\sqrt{1 - \rho^2}}{2\rho}\sqrt{1 - x/\rho} + O(1 - x/\rho)$.
3. $\frac{c}{2}(3 + 2\sqrt2)^n n^{-3/2}$.
:::

::: hint exr:acf-fubini-poles
1. The derivative of $2 - e^z$ at $z_k$ is $-2$.
2. The terms $1/(2 z_k^{n+1})$ for $k = \pm 1$ are conjugate. For $n = 5$ the contribution is $-1.239 \cdot 10^{-5}$, against the error $-1.265 \cdot 10^{-5}$.
3. $z_1^{-n-1}$ turns by $-1.461$ at each step, a little less than a quarter turn.
:::

::: hint exr:acf-distinct-parts
1. $\log Q(e^{-t}) = \sum_{m \ge 1} \log(1 + e^{-mt})$, and each term is at most the integral over $[m - 1, m]$. Substitute $u = xt$ and expand $\log(1 + e^{-u})$ in powers of $e^{-u}$.
2. Minimize $\pi^2/(12t) + nt$.
3. The form gives about $4.53 \cdot 10^5$, so the ratio is about $1.018$.
:::

::: hint exr:acf-flajolet-odlyzko
1. The Cauchy integral over a circle of radius $1 + 1/n$ meets the singularity. Their contour leaves the circle near 1 and follows the wedge.
2. The coefficients are $\frac{1}{\sqrt{\pi n}}\bigl(\log n + \gamma + 2\log 2 + o(1)\bigr)$, where $\gamma$ is Euler's constant.
3. Their theorems cover the products of powers of $(1 - z)$ and of $\log\frac{1}{1 - z}$.
:::

::: hint exr:acf-hayman
1. $a(r) = r + r^2$ and $b(r) = r + 2r^2$. The cubic term of the expansion is of the order $r^2 \delta^3$, which tends to 0, while $b(r)\delta^2 \to \infty$ makes condition 3 hold.
2. Condition 2 fails: $\log\bigl(1/(1 - re^{i\theta})\bigr)$ is not close to a quadratic in $\theta$ on the scale $1/\sqrt{b(r)}$.
3. Hayman's theorem says $a_k r^k/A(r) = \frac{1}{\sqrt{2\pi b(r)}}\Bigl(e^{-(k - a(r))^2/(2b(r))} + o(1)\Bigr)$ uniformly in $k$.
:::

::: hint exr:acf-erdos
1. $x P'(x)/P(x) = \sum_m m x^m/(1 - x^m) = \sum_k \sigma(k) x^k$.
2. Erdős assumes $p(m) \le e^{c\sqrt m}$ (or $\ge$) for $m < n$ and puts it into the identity; the sum over $k$ is compared with an integral.
3. $a = 1/(4\sqrt3)$.
:::

::: hint exr:acf-hardy-ramanujan
1. The first term is $\frac{1}{2\pi\sqrt2}\frac{d}{dn}\frac{e^{C\lambda_n}}{\lambda_n}$ with $C = \pi\sqrt{2/3}$. Differentiate and keep the largest term.
2. The first term is already within a fraction of a percent of $p(100)$.
3. Eight terms, with an error of about $0.004$.
:::
