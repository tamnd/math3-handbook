---
title: Solutions
---

## Check yourself

::: answer chk:gkm-opening
1. We have $\frac{13}{5} = 2 + \frac35$, $\frac53 = 1 + \frac23$, $\frac32 = 1 + \frac12$ and $\frac21 = 2 + 0$. The digits are $2, 1, 1, 2$. Then the orbit is at $0$ and the digits stop.
2. $\lfloor \frac1x \rfloor = 3$ says $3 \le \frac1x < 4$. So $\frac14 < x \le \frac13$.
3. The condition is $\frac1x - 1 = x$, that is $x^2 + x - 1 = 0$. So $x = \frac{\sqrt 5 - 1}{2} = 0.6180$, with all digits equal to $1$.
:::

::: answer chk:gkm-convergents
1. The numerators $p_1, p_2, p_3$ are $1, 15, 16$, and the denominators $q_1, q_2, q_3$ are $7, 106, 113$. With $3$ added we get $3 + \frac{16}{113} = \frac{355}{113}$.
2. Here $p_1 = 1$, $q_1 = 2$, $p_2 = 1$ and $q_2 = 3$. The ends are $\frac13$ and $\frac{1 + 1}{3 + 2} = \frac25$, and the length is $\frac{1}{3 \cdot 5} = \frac{1}{15}$. No end belongs to $I(2, 1) = (\frac13, \frac25)$, since $a_2 = 1$. The number $\frac13$ has only the digit $3$, and $\frac25$ has the digits $2, 2$.
:::

::: answer chk:gkm-gauss-measure
1. The interval has the ends $\frac{1}{k + 1}$ and $\frac1k$. So $\mu(I(k)) = \log_2 \frac{1 + 1/k}{1 + 1/(k + 1)} = \log_2 \frac{(k + 1)^2}{k (k + 2)}$.
2. By @ex:gkm-interval it is $\log_2 \frac{1 + 3/4}{1 + 2/3} = \log_2 \frac{21}{20} = 0.0704$. The length is $\frac{1}{12} = 0.0833$. The density of $\mu$ is below $1$ on this interval.
3. The first coordinate must satisfy $Gx = x$ with the digit $1$, so $x = \frac{\sqrt 5 - 1}{2}$. The second must satisfy $y = \frac{1}{1 + y}$, which is the same equation. The point is $\big( \frac{\sqrt 5 - 1}{2}, \frac{\sqrt 5 - 1}{2} \big)$.
:::

::: answer chk:gkm-ergodic
1. We have $q_0 = q_1 = 1$, so $r = 1$ and $h(t) = \frac{2}{(1 + t)^2}$. Its integral is $2 \big( 1 - \frac12 \big) = 1$.
2. The denominators are $5, 26, 135$, so the interval has the length $\frac{1}{135 \cdot 161} = \frac{1}{21735}$. The points with $a_1 = 1$ have the length $\frac12$. So the lower bound is $\frac12 \cdot \frac12 \cdot \frac{1}{21735} = \frac{1}{86940}$, about $1.15 \cdot 10^{-5}$.
:::

::: answer chk:gkm-statistics
1. $c_1 + c_2 = \log_2 \big( \frac43 \cdot \frac98 \big) = \log_2 \frac32 = 0.585$.
2. By @thm:gkm-lochs we need about $\frac{1000}{0.9703} \approx 1031$ decimals.
:::

::: answer chk:gkm-kuzmin
1. For $x = 0$ the weights are $\frac{1}{k(k + 1)}$ and the values are $f(\frac1k) = \frac{k}{k + 1}$. So $Pf(0) = \sum_k \frac{1}{(k + 1)^2} = \zeta(2) - 1 = 0.6449$.
2. We need $\theta^n \log 2 < 10^{-3}$, that is $n > \frac{\log(1000 \log 2)}{-\log \theta} = 23.7$. So $24$ steps are enough by the bound. In the table the error is below $10^{-3}$ already for $n = 4$.
:::

::: answer chk:gkm-borel-bernstein
1. No: $\sum \frac{1}{n^2}$ converges, so it happens only finitely often. For the constant bound $10^6$ the series diverges, so $a_n \ge 10^6$ happens infinitely often for almost every $x$.
2. Add @eq:gkm-large over all intervals of rank $9$. The probability is between $\frac{1}{400}$ and $\frac{2}{100}$.
3. For $s \le 2$. Then $q^{-s} \ge q^{-2}$, and by @eq:gkm-error the convergents are infinitely many such fractions, even for every irrational $x$. For $s > 2$ use $\psi(q) = q^{1 - s}$ in @thm:gkm-khinchin-approx. The series converges, so almost every $x$ has only finitely many.
:::

::: answer chk:gkm-exceptions
1. Here $q_n = F_{n+1}$, which grows like $\varphi^n$ with $\varphi = \frac{1 + \sqrt 5}{2}$. The limit is $\log \varphi = 0.4812$.
2. The numbers $\sqrt 3$ and $\frac{1 + \sqrt 5}{2}$ are quadratic irrationals, so their digits are bounded and they are badly approximable. The digits of $e$ are not bounded, so $e$ is not.
3. Let the digit at the place $2^j$ be $j + 1$ for $j \ge 1$, and let all other digits be $1$. The digits are unbounded. Among the first $n$ places at most $\log_2 n$ have another digit than $1$, and $\frac{\log_2 n}{n} \to 0$.
:::

::: answer chk:gkm-computing
1. The start is $\frac uv = \frac{25}{100}$ and $\frac wz = \frac{26}{100}$. Then $k = \lfloor \frac{100}{26} \rfloor = 3$ and $l = \lfloor \frac{99}{25} \rfloor = 3$, so the first digit is $3$. The new ends are $\frac{22}{26}$ and $\frac{25}{25}$. Now $k = 1$ and $l = \lfloor \frac{25}{22} \rfloor = 1$, so the second digit is $1$. The new lower end has the numerator $25 - 25 = 0$, and the algorithm stops. The digits $3, 1$ are certain.
2. We have $\frac1x < \frac vu$ and not $\frac1x = \frac vu$. If $\frac vu$ is an integer, then the first digit is at most $\frac vu - 1$, which is $\lfloor \frac{v - 1}{u} \rfloor$. If $\frac vu$ is not an integer, the two roundings agree.
3. Up to rational points, $G^{n+1}x < t$ holds exactly if $G^n x$ is in one of the intervals $(\frac{1}{k + t}, \frac1k)$. These are disjoint, and the set of the $x$ with $G^n x$ in the interval $k$ has the length $\Phi_n(\frac1k) - \Phi_n(\frac{1}{k + t})$. Add over $k$.
:::

## Solutions

::: solution exr:gkm-sqrt2
Let $x = \sqrt 2 - 1$. Then $\frac1x = \sqrt 2 + 1 = 2 + x$. So $a_1 = 2$ and $Gx = x$, and all digits are $2$. The first four are $2, 2, 2, 2$.

The digit $2$ has the frequency $1$, and all other digits have the frequency $0$. The law gives $c_2 = 0.1699$ for the digit $2$. This is no contradiction, since @cor:gkm-frequencies speaks about almost every $x$. The number $\sqrt 2 - 1$ belongs to the null set that it leaves out.
:::

::: solution exr:gkm-interval-111
The numerators $p_1, p_2, p_3$ are $1, 1, 2$, and the denominators are $1, 2, 3$. By @prop:gkm-cylinder the ends are $\frac23$ and $\frac{2 + 1}{3 + 2} = \frac35$. The rank is odd, so $\frac23$ is the right end, and it does not belong to the interval since $a_3 = 1$. So $I(1, 1, 1) = (\frac35, \frac23)$.

The length is $\frac{1}{3 \cdot 5} = \frac{1}{15}$. The Gauss measure is $\log_2 \frac{5/3}{8/5} = \log_2 \frac{25}{24} = 0.0589$.

The Gauss measure of $[0, \frac12]$ is $\log_2 \frac32 = 0.5850$, more than the length $\frac12$: the density is larger near $0$.
:::

::: solution exr:gkm-ten
We have $a_1(x) \ge 10$ exactly if $0 < x \le \frac{1}{10}$. By @cor:bkh-time-space and @thm:gkm-ergodic the share of the digits that are at least $10$ tends to $\mu((0, \frac{1}{10}]) = \log_2 \frac{11}{10} = 0.1375$ for almost every $x$. The length of this set is only $0.1$. The Gauss measure has more weight near $0$, so large digits are more frequent than the lengths suggest.
:::

::: solution exr:gkm-pair
By @cor:gkm-frequencies the frequency is $\mu(I(1, 1))$. By @ex:gkm-interval $I(1, 1) = (\frac12, \frac23)$. So the frequency is $\log_2 \frac{5/3}{3/2} = \log_2 \frac{10}{9} = 0.1520$.

A share of $c_1 = 0.4150$ of the places has the digit $1$. Among these places, the share with a $1$ at the next place is $\frac{0.1520}{0.4150} = 0.3662$. This is less than $0.4150$. So a $1$ is less likely after a $1$.
:::

::: solution exr:gkm-arithmetic
Let $K$ be a positive integer. The function $f_K = \min(a_1, K)$ is bounded, so it is integrable. By @cor:bkh-time-space and @thm:gkm-ergodic there is a null set $Z_K$ such that for $x \notin Z_K$ the averages of $f_K$ along the orbit tend to
$$ \int f_K \, d\mu \ge \sum_{k = 1}^K k \, c_k \ge \sum_{k=1}^K \frac{1}{k + 2} . $$
The last step uses $\log_2(1 + u) \ge u$ for $0 \le u \le 1$. This holds since the logarithm is concave and both sides agree at $0$ and $1$.

Let $x$ be outside the union of all $Z_K$, which is a null set. Since $a_j \ge \min(a_j, K)$,
$$ \liminf_{n \to \infty} \frac1n (a_1 + \dots + a_n) \ge \sum_{k=1}^K \frac{1}{k + 2} $$
for each $K$. The right side tends to $\infty$ as $K \to \infty$.
:::

::: solution exr:gkm-harmonic
The inverse of the harmonic mean is $\frac1n \sum_{j \le n} \frac{1}{a_j}$. This is the average of $f(x) = \frac{1}{a_1(x)}$ along the orbit. We have $0 < f \le 1$, so $f$ is integrable. By @cor:bkh-time-space and @thm:gkm-ergodic the averages tend for almost every $x$ to
$$ \frac1H = \int f \, d\mu = \sum_{k=1}^\infty \frac{c_k}{k} = \sum_{k=1}^\infty \frac1k \log_2 \Big( 1 + \frac{1}{k(k + 2)} \Big) . $$
The sum is $0.5729$, and $H = 1.7454$.
:::

::: solution exr:gkm-error-rate
By @eq:gkm-error and $q_n \le q_{n+1}$,
$$ \frac{1}{2 q_{n+1}^2} \le \frac{1}{q_n (q_n + q_{n+1})} < \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{q_n^2} . $$
So $\frac1n \log \lvert x - \frac{p_n}{q_n} \rvert$ lies between $-\frac{\log 2}{n} - \frac2n \log q_{n+1}$ and $-\frac2n \log q_n$. By @thm:gkm-levy, for almost every $x$ both $\frac1n \log q_n$ and $\frac1n \log q_{n+1} = \frac{n+1}{n} \cdot \frac{1}{n+1} \log q_{n+1}$ tend to $\frac{\pi^2}{12 \log 2}$. So both bounds tend to $-\frac{\pi^2}{6 \log 2}$.
:::

::: solution exr:gkm-pair-law
Let $(x, y)$ have the law $\widehat\mu$. By @prop:gkm-extension $x$ has the law $\mu$, and for each $n$ the point $\widehat{G}^n(x, y) = (G^n x, y_n)$ has the law $\widehat\mu$. So the mean of $f(G^n x, y_n)$ is $\int f \, d\widehat\mu$ for each $n$.

Let $n \ge 1$. By @eq:gkm-extension $y_n = [0; a_n, \dots, a_2, a_1 + y]$. If we start with $0$ in place of $y$, we get $\frac{q_{n-1}}{q_n} = [0; a_n, \dots, a_1]$ by @eq:gkm-reverse. Both numbers are values of $\psi_w$ on $[0, 1]$ for the word $w = (a_n, \dots, a_1)$. So they lie in the closed interval with the ends of $I(w)$, which has at most the length $F_{n+1}^{-2}$ by @eq:gkm-length and @prop:gkm-convergents.

The function $f$ is uniformly continuous on $[0, 1]^2$. So the maximum $\varepsilon_n$ of $\lvert f(u, v) - f(u, v') \rvert$ over $\lvert v - v' \rvert \le F_{n+1}^{-2}$ tends to $0$. The mean of $f \big( G^n x, \frac{q_{n-1}}{q_n} \big)$ differs from $\int f \, d\widehat\mu$ by at most $\varepsilon_n$, and this proves the claim.

Take an $f$ that depends only on the second coordinate. The density of $\widehat\mu$ is symmetric, so the limit law of $\frac{q_{n-1}}{q_n}$ is $\mu$ too.
:::

::: solution exr:gkm-quadratic
*Digits that repeat.* Let $a_{n+r} = a_n$ for all $n > s$, with some $r \ge 1$. Then $y = G^s x$ and $G^r y$ have the same digits, so $G^r y = y$ by @prop:gkm-expansion. Let $p_r$, $q_r$ belong to the digits $a_{s+1}, \dots, a_{s+r}$. Part 2 of @prop:gkm-convergents gives $y = \frac{p_r + p_{r-1} y}{q_r + q_{r-1} y}$, that is
$$ q_{r-1} y^2 + (q_r - p_{r-1}) y - p_r = 0 . $$
Here $p_r \ge 1$, so this polynomial in $y$ is not $0$.

The number $x$ is $\psi_w(y)$ for the word $w$ of the first $s$ digits. The matrix of $\psi_w$ has integer entries and the determinant $\pm 1$. So $y = \frac{\alpha x + \beta}{\gamma x + \delta}$ with integers $\alpha, \beta, \gamma, \delta$. Put this into the equation and multiply by $(\gamma x + \delta)^2$. The result is $A x^2 + B x + C = 0$ with integers $A$, $B$, $C$. They are not all $0$: otherwise the equation for $y$ would have infinitely many solutions. If $A$ were $0$, then $x$ would be rational. So $A \ne 0$, and $x$ is a quadratic irrational.

*Quadratic irrationals.* Let $A x^2 + B x + C = 0$ with integers and $A \ne 0$. Put $f(s, t) = A s^2 + B s t + C t^2$ and $y_n = G^n x$. By part 2 of @prop:gkm-convergents $x$ is the quotient of $p_n + p_{n-1} y_n$ and $q_n + q_{n-1} y_n$. So $f$ is $0$ at this pair, and this says
$$ A_n y_n^2 + B_n y_n + C_n = 0 , \qquad A_n = f(p_{n-1}, q_{n-1}) , \quad C_n = f(p_n, q_n) , $$
with an integer $B_n$. The matrix in @eq:gkm-matrix has the determinant $\pm 1$, so the discriminant does not change: $B_n^2 - 4 A_n C_n = B^2 - 4AC$. This number is not $0$, since otherwise $x = -\frac{B}{2A}$ would be rational. So $A_n$, $B_n$, $C_n$ are not all $0$.

By @eq:gkm-error $p_n = q_n x + \frac{\varepsilon}{q_n}$ with $\lvert \varepsilon \rvert < 1$. So
$$ C_n = q_n^2 (A x^2 + B x + C) + 2 A x \varepsilon + B \varepsilon + \frac{A \varepsilon^2}{q_n^2} , \qquad \lvert C_n \rvert \le 3 \lvert A \rvert + \lvert B \rvert . $$
For $n \ge 1$ we have $A_n = C_{n-1}$, so $A_n$ has the same bound. Then $B_n^2 = B^2 - 4AC + 4 A_n C_n$ is bounded too. So there are only finitely many triples $(A_n, B_n, C_n)$. Each has at most two roots, so the $y_n$ take only finitely many values. So $G^j x = G^{j+l} x$ for some $j \ge 1$ and $l \ge 1$. This means $a_{n+l} = a_n$ for all $n > j$.
:::

::: solution exr:gkm-periodic
Let $B = b_1 b_2 \cdots b_r$, and let the period start after the place $s$. For $n > s$ the first $n$ digits contain $\lfloor \frac{n - s}{r} \rfloor$ full periods. The other digits are at most $s + r$ in number, and all come from a finite set. So $\log(a_1 \cdots a_n) = \frac{n - s}{r} \log B + O(1)$. Divide by $n$: the geometric mean tends to $B^{1/r}$, the geometric mean of the period.

*Larger than $M$.* Take an integer $b > M$ and let all digits be $b$. By @exr:gkm-quadratic the number is a quadratic irrational. The limit is $b > M$.

*Near $K_0$.* Take a period with $u$ digits $2$ and $v$ digits $3$. The logarithm of the limit is $\frac{u \log 2 + v \log 3}{u + v} = (1 - t) \log 2 + t \log 3$ with $t = \frac{v}{u + v}$. Here $t$ can be any rational number in $[0, 1]$. Since $2 < K_0 < 3$, there is a real $t_0 \in (0, 1)$ that gives $\log K_0$. The exponential function is continuous. So a rational $t$ close enough to $t_0$ gives a limit within $10^{-6}$ of $K_0$.
:::

::: solution exr:gkm-even
The even digits have the set $\bigcup_j I(2j)$ of points $x$, so by @cor:bkh-time-space the share tends to
$$ \sum_{j \ge 1} c_{2j} = \log_2 \prod_{j=1}^\infty \frac{(2j + 1)^2}{2j (2j + 2)} = \log_2 \prod_{j=1}^\infty \frac{(j + \frac12)^2}{j (j + 1)} . $$
By $\Gamma(s + 1) = s \, \Gamma(s)$ the product of the first $N$ factors is
$$ \frac{\Gamma(N + \frac32)^2}{\Gamma(\frac32)^2} \cdot \frac{1}{\Gamma(N + 1) \, \Gamma(N + 2)} . $$
Put $n = N + 1$. Then $\Gamma(N + 2) = n \, \Gamma(n)$. So the product is $\Gamma(\frac32)^{-2}$ times the square of $\frac{\Gamma(n + 1/2)}{\Gamma(n)} n^{-1/2}$, which tends to $1$. Since $\Gamma(\frac32) = \frac12 \Gamma(\frac12) = \frac{\sqrt \pi}{2}$ (@ex:tech-gamma-half), the infinite product is $\frac4\pi$.

The share of the even digits is $\log_2 \frac4\pi = 0.3485$. About $65$ percent of the digits are odd.
:::

::: solution exr:gkm-bounded
A shift by an integer changes nothing, so let $x \in X$. Put $\delta(q) = \min_p \lvert x - \frac pq \rvert$. The digits are integers, so $a_n \le M$ for all $n$ from some $n_0$ on, and $a_n = M$ for infinitely many $n$.

*Upper bound.* For each $n$ with $a_{n+1} = M$ we have $q_n^2 \, \delta(q_n) < \frac1M$ by @eq:gkm-error. There are infinitely many such $q_n$, and $q_n \to \infty$.

*Lower bound.* Let $Q > q_{n_0}$ be an integer. The distance of $x$ to the fractions with a denominator below $Q$ has a minimum $\delta > 0$. Let $\frac pq$ be a fraction with $q^2 \delta \ge 1$, and let $\frac{p'}{q'}$ be the same number in lowest terms, so $q' \le q$.

- If $q' < Q$, then $q^2 \lvert x - \frac pq \rvert \ge q^2 \delta \ge 1$.
- If $q' \ge Q$ and the fraction is a convergent $\frac{p_n}{q_n}$, then $n > n_0$ and $a_{n+1} \le M$. So $q^2 \lvert x - \frac pq \rvert \ge q_n^2 \lvert x - \frac{p_n}{q_n} \rvert \ge \frac{1}{M + 2}$ by @eq:gkm-error.
- If $q' \ge Q$ and the fraction is not a convergent, then $q^2 \lvert x - \frac pq \rvert \ge \frac12$ by @lem:gkm-legendre.

Since $M \ge 1$, we have $\frac{1}{M + 2} < \frac12$. So $q^2 \delta(q) \ge \frac{1}{M + 2}$ for all large $q$.

If $a_n \le M$ for all $n \ge 1$, the last two cases cover all fractions, without $Q$. So the bound $\frac{1}{(M + 2) q^2}$ holds for all of them.
:::

::: solution exr:gkm-log
Let $b_1 = 1$ and $b_{n+1} = n \log 4$ for $n \ge 1$. All these numbers are at least $1$, and $\sum \frac{1}{b_n} = \infty$. By @thm:gkm-borel-bernstein almost every $x$ has $a_{n+1} \ge n \log 4$ for infinitely many $n$.

By @thm:gkm-levy almost every $x$ has $\frac1n \log q_n \to 1.18657$, and this is less than $\log 4 = 1.386$. So $\log q_n \le n \log 4$ for all large $n$. For the $n$ with both properties, @eq:gkm-error gives
$$ \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{a_{n+1} q_n^2} \le \frac{1}{n \log 4 \cdot q_n^2} \le \frac{1}{q_n^2 \log q_n} . $$
These are infinitely many different fractions.
:::

::: solution exr:gkm-monotone
Let $f$ be a function on $[0, 1]$ that does not decrease. It is bounded. Let $0 \le x < x' \le 1$ and $u_k = f(\frac{1}{k + x})$. Then $f(\frac{1}{k + x'}) \le u_k$, so $Pf(x') \le \sum_k \pi_k(x') \, u_k$. The $u_k$ do not increase in $k$. Let $u$ be their limit. With $s_k = \pi_1 + \dots + \pi_k \to 1$, summation by parts gives
$$ \sum_k \pi_k(x') \, u_k = u + \sum_k s_k(x') (u_k - u_{k+1}) \le u + \sum_k s_k(x) (u_k - u_{k+1}) = Pf(x) . $$
The inequality holds since $u_k - u_{k+1} \ge 0$ and $s_k = \frac{k}{k + 1 + x}$ decreases in $x$ (@eq:gkm-weights). So $Pf$ does not increase. With $-f$ in place of $f$ we see that $Pf$ does not decrease if $f$ does not increase.

The density of $m$ with respect to $\mu$ is $f_0(x) = (1 + x) \log 2$, which increases. So $f_n = P^n f_0$ does not decrease for even $n$ and does not increase for odd $n$. By the proof of @thm:gkm-kuzmin
$$ D_n(t) = m \{ G^n x < t \} - \log_2(1 + t) = \int_0^t (f_n - 1) \, d\mu , \qquad D_n(0) = D_n(1) = 0 . $$
Let $n$ be even. Then $f_n - 1$ does not decrease. So it is at most $0$ up to some point and at least $0$ after it. So $D_n$ first does not increase and then does not decrease. Both end values are $0$, so $D_n \le 0$. For odd $n$ the signs are opposite, and $D_n \ge 0$. So $D_n(t)$ has the sign $(-1)^{n+1}$ or is $0$.
:::

::: solution exr:gkm-largest
*Digits with a gap.* Let $I = I(w)$ have the rank $r$. By the proof of @cor:gkm-mixing the image under $G^r$ of $\mu$ restricted to $I$ and divided by $\mu(I)$ has a density $f$ with respect to $\mu$. By the formula there and @eq:gkm-derivative it is a constant times
$$ \frac{1 + t}{(1 + \psi_w(t)) (q_r + q_{r-1} t)^2} = \frac{1 + t}{\big( (q_r + p_r) + (q_{r-1} + p_{r-1}) t \big) (q_r + q_{r-1} t)} . $$
The derivative of $\log f$ is $\frac{1}{1 + t}$ minus two terms. Each of the two is between $0$ and $1$, since $q_{r-1} \le q_r$ and $q_{r-1} + p_{r-1} \le q_r + p_r$. So $\lvert (\log f)' \rvert \le 2$. The integral of $f$ is $1$, so $f = 1$ at some point. This gives $f \le e^2$ and $\lvert f' \rvert \le 2 e^2 < 15$. By @thm:gkm-kuzmin, for each $g \ge 0$ and each Borel set $B$,
$$ \lvert \mu(A \cap G^{-(r + g)}B) - \mu(A) \mu(B) \rvert \le 15 \, \theta^g \mu(A) \mu(B) \qquad (*) $$
for $A = I$. We add such inequalities. So $(*)$ holds for each $A$ that is a union of intervals of rank $r$.

*The events.* Fix $s > 0$ and let $N = \lfloor \frac{s n}{\log 2} \rfloor + 1$. Let $A_j = \{ a_j \ge N \}$ and $p = \mu(A_j) = \log_2(1 + \frac1N)$. Then $n p \to \frac1s$. We need the limit of the measure of $V = \{ L_n < N \}$, where no $A_j$ with $j \le n$ happens. By $(*)$ with $g = 0$ we have $\mu(A_i \cap A_j) \le 16 p^2$ for $i < j$.

*Blocks.* Fix $k$, and let $l = \lfloor \frac nk \rfloor$ and $g = \lfloor \sqrt n \rfloor$. For $i = 1, \dots, k$ let $V_i$ be the event that no $A_j$ happens for $(i - 1) l < j \le i l - g$. The set $V_1 \cap \dots \cap V_i$ is a union of intervals of rank $i l - g$, up to rational points, and $V_{i+1} = G^{-i l} V_1$. So we use $(*)$ in $k - 1$ steps and get
$$ \lvert \mu(V_1 \cap \dots \cap V_k) - \mu(V_1)^k \rvert \le 15 k \, \theta^g \to 0 \qquad (n \to \infty) . $$
At most $k g + k$ places are outside the blocks, and $(k g + k) p \to 0$. So $\mu(V) - \mu(V_1)^k \to 0$.

*One block.* The probability that some $A_j$ in the first block happens is at most $l p$. It is at least $(l - g) p - \sum_{i < j \le l} \mu(A_i \cap A_j) \ge (l - g) p - 8 l^2 p^2$. Since $l p \to \frac{1}{k s}$ and $g p \to 0$, all limit points of $\mu(V_1)$ are between $1 - \frac{1}{k s}$ and $1 - \frac{1}{k s} + \frac{8}{k^2 s^2}$. So for $k > \frac1s$ all limit points of $\mu(V)$ are between
$$ \Big( 1 - \frac{1}{k s} \Big)^k \qquad \text{and} \qquad \Big( 1 - \frac{1}{k s} + \frac{8}{k^2 s^2} \Big)^k . $$
This holds for each such $k$. For $k \to \infty$ both bounds tend to $e^{-1/s}$. So $\mu(V) \to e^{-1/s}$. Last, $L_n \le \frac{s n}{\log 2}$ says the same as $L_n < N$, since $L_n$ is an integer.
:::

::: solution exr:gkm-nearest
Let $h(x) = \frac{1}{\varphi + x} + \frac{1}{\varphi^2 - x}$. By @prop:mps-transfer we have to show that the sum of $x^2 h(x)$ over the preimages $x$ of almost every $y$ is $h(y)$, since $\lvert T'(x) \rvert = x^{-2}$.

*The preimages.* Let $0 < y < \frac12$. We have $Tx = y$ exactly if $\frac1x = k + y$ or $\frac1x = k - y$ for an integer $k$. Since $x \le \frac12$, we need $\frac1x \ge 2$. So $k \ge 2$ in the first case and $k \ge 3$ in the second.

*One term.* Let $x = \frac1s$. With $\varphi^2 = \varphi + 1$,
$$ \frac{1}{s^2} \cdot \frac{1}{\varphi + \frac1s} = \frac{1}{s (\varphi s + 1)} = \frac1s - \frac{1}{s + \varphi^{-1}} , \qquad \frac{1}{s^2} \cdot \frac{1}{\varphi^2 - \frac1s} = \frac{1}{s (\varphi^2 s - 1)} = \frac{1}{s - \varphi^{-2}} - \frac1s . $$
Put $u(s) = \frac{1}{s - \varphi^{-2}}$. We have $\varphi^{-1} + \varphi^{-2} = 1$. So the sum of the two terms is $\frac{1}{s - \varphi^{-2}} - \frac{1}{s + \varphi^{-1}} = u(s) - u(s + 1)$.

*The sum.* Both series telescope, and $u(s) \to 0$. Since $\varphi^{-2} = 2 - \varphi$, they give
$$ u(2 + y) + u(3 - y) = \frac{1}{\varphi + y} + \frac{1}{1 + \varphi - y} = h(y) . $$
So the density is invariant.

*The constant.* The integral of $h$ over $[0, \frac12]$ is $\log \frac{\varphi + 1/2}{\varphi} + \log \frac{\varphi^2}{\varphi^2 - 1/2}$. Since $\varphi^2 - \frac12 = \varphi + \frac12$, this is $\log \varphi$. So the density in the exercise belongs to a probability.
:::

::: solution exr:gkm-cube-root
The function `CubeRootFraction` in `examples/N16/gauss/gauss.go` finds the decimals. The whole part of the cube root of $2 \cdot 10^{3n}$ is $1$ followed by the first $n$ decimals of $\sqrt[3]{2}$. Leave out the $1$ and give the rest to `Digits`, with $d = 10^n$. For $n = 10^4$ the result has $9782$ digits after the first $1$. So one decimal fixes $0.9782$ digits, and Lochs's number is $0.9703$.

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| share | 0.4173 | 0.1676 | 0.0951 | 0.0636 | 0.0420 |
| $c_k$ | 0.4150 | 0.1699 | 0.0931 | 0.0589 | 0.0406 |

The geometric mean is $2.6534$, against $K_0 = 2.6855$. The value of $\frac1n \log q_n$ is $1.1767$, against $1.1866$. The largest digit is $12737$, at the place $1990$. All values are near the limits. Up to this place these statistics show no difference from a random number. This proves nothing about the limits.
:::

::: solution exr:gkm-lean
```lean
import Mathlib.Tactic

/-- `num a n` is `p (n - 1)`: it starts with `p (-1) = 1` and `p 0 = 0`. -/
def num (a : ℕ → ℤ) : ℕ → ℤ
  | 0 => 1
  | 1 => 0
  | n + 2 => a (n + 1) * num a (n + 1) + num a n

/-- `den a n` is `q (n - 1)`: it starts with `q (-1) = 0` and `q 0 = 1`. -/
def den (a : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | 1 => 1
  | n + 2 => a (n + 1) * den a (n + 1) + den a n

theorem num_den_det (a : ℕ → ℤ) (n : ℕ) :
    num a n * den a (n + 1) - num a (n + 1) * den a n = (-1) ^ n := by
  induction n with
  | zero => simp [num, den]
  | succ n ih =>
    rw [pow_succ, ← ih]
    simp only [num, den]
    ring
```

Lean counts from $0$, so `num a n` is $p_{n-1}$ and `den a n` is $q_{n-1}$. The first two lines of each definition are the values for $n = -1$ and $n = 0$, and the third line is @eq:gkm-recurrence. The proof is an induction. The start is $1 \cdot 1 - 0 \cdot 0 = 1$. In the step the recurrence gives $p_n q_{n+1} - p_{n+1} q_n = p_n q_{n-1} - p_{n-1} q_n$, since the terms with $a_{n+1}$ cancel. The tactic `ring` does this. The digits need not be positive for this identity.

The code was checked with Lean 4.36.0 and Mathlib.
:::
