---
title: Solutions
---

## Check yourself

::: answer chk:sql-tables
1. The terms are $1, \frac32, \frac53, \frac74, \frac95$. Since $a_n = 2 - \frac1n$, the dots rise towards the height 2 and never reach it.
2. The terms are $0$, $\sqrt2 = 1.414$, $1.848$, $1.962$ and $1.990$. They seem to approach 2.
3. $x_1 = \frac12\left(2 + \frac32\right) = 1.75$ and $x_2 = \frac12\left(1.75 + \frac{3}{1.75}\right) = 1.732\,14$. They approximate $\sqrt3 = 1.732\,05\ldots$
4. The path approaches the point $(L, L)$. Its corners lie alternately on the graph and on the line, so the point that they approach lies on both: $L = g(L)$.
:::

::: answer chk:sql-tends
1. $\frac3n < 0.01$ when $n > 300$, so $N = 301$.
2. $\left|\frac{n}{n + 1} - 1\right| = \frac{1}{n + 1}$, which is less than $\varepsilon$ when $n + 1 > \frac{1}{\varepsilon}$. Any whole $N > \frac1\varepsilon - 1$ works. For $\varepsilon = 0.05$ we need $n + 1 > 20$, so the smallest $N$ is 20.
3. No. If it tended to $L$, then with $\varepsilon = \frac12$ both terms 1 and 0 would occur from $N$ on, so $|1 - L| < \frac12$ and $|L - 0| < \frac12$. Then $1 \le |1 - L| + |L| < 1$, which is impossible.
4. $(-1)^n$ is bounded by 1 and has no limit. $a_n = n$ is unbounded.
:::

::: answer chk:sql-rules
1. Dividing by $n^3$ gives $\frac{5 - 1/n^2}{2 + 7/n^3} \to \frac52$. Dividing by $n^2$ gives $\frac{4/n + 1/n^2}{1 + 1/n^2} \to \frac01 = 0$.
2. $-\frac{1}{\sqrt n} \le \frac{\cos(n^2)}{\sqrt n} \le \frac{1}{\sqrt n}$, and $\frac{1}{\sqrt n} \to 0$ by @sec:sql-tends. The squeeze gives the limit 0.
3. $\sqrt{n + 1} - \sqrt n = \frac{(n + 1) - n}{\sqrt{n + 1} + \sqrt n} = \frac{1}{\sqrt{n + 1} + \sqrt n}$, which lies between 0 and $\frac{1}{\sqrt n}$. The squeeze gives the limit 0.
4. $L = \frac{L}{2} + 3$ gives $L = 6$.
:::

::: answer chk:sql-growth
1. $n^2 - 10n > 1000$ when $n > 5 + \sqrt{1025} = 37.02\ldots$, since $n^2 - 10n$ increases for $n \ge 5$. So $N = 38$: $38^2 - 380 = 1064$, while $37^2 - 370 = 999$.
2. The ratio is $\frac{(n + 1)^3}{3^{n+1}} \cdot \frac{3^n}{n^3} = \frac13\left(1 + \frac1n\right)^3 \to \frac13 < 1$.
3. $1.01^n$ grows faster, by @prop:sql-ladder with $k = 100$ and $b = 1.01$. Yet at $n = 100$, $n^{100} = 10^{200}$ while $1.01^{100} = 2.70\ldots$
4. The sequence has a limit $L$. By @ex:sql-fixed, $L = 2$.
:::

::: answer chk:sql-e
1. $\left(1 + \frac{1}{2n}\right)^{2n} = a_{2n}$, a term of the same sequence, so it tends to $e$. And $\left(1 + \frac1n\right)^{n+5} = a_n\left(1 + \frac1n\right)^5 \to e \cdot 1 = e$.
2. The error is about $\frac{e}{2n}$, and four decimals need an error below $0.000\,05$. So $n > \frac{e}{0.0001} \approx 27\,000$.
3. $\frac{1}{8! \cdot 8} = 3.1 \cdot 10^{-6}$ is too large, and $\frac{1}{9! \cdot 9} = 3.1 \cdot 10^{-7}$ is small enough. So $n = 9$.
4. $p_4 = 4 \cdot \frac{\sqrt2}{2} = 2\sqrt2 = 2.828$ and $p_8 = 8\sin\frac{\pi}{8} = 3.061$. The lower bounds are $\pi - \frac{\pi^3}{32} = 2.173$ and $\pi - \frac{\pi^3}{128} = 2.899$, and both values lie between the bound and $\pi$.
:::

## Exercises

::: solution exr:sql-terms
(a) $0, \frac13, \frac12, \frac35, \frac23$. Since $a_n = 1 - \frac{2}{n + 1}$, the dots rise towards 1. (b) $-2, 4, -8, 16, -32$: the dots jump to both sides and grow, so there is no limit. (c) $-1, 1, -1, 1, -1$: this is $(-1)^n$, with no limit. (d) $d_n = 1 + \frac{(-1)^n}{n}$ gives $0, \frac32, \frac23, \frac54, \frac45$, which jump around 1 and close in on it.
:::

::: solution exr:sql-find-n
$|a_n - 1| = \frac{2}{n} < 0.01$ when $n > 200$, so $N = 201$. For any $\varepsilon > 0$, a whole $N > \frac{2}{\varepsilon}$ gives $\frac2n \le \frac2N < \varepsilon$ for every $n \ge N$. So $a_n \to 1$.
:::

::: solution exr:sql-rational
(a) Divide by $n$: $\frac{7 - 2/n}{3 + 4/n} \to \frac73$. (b) Divide by $n^3$: $\frac{1/n + 1/n^3}{2 - 1/n^2} \to 0$. (c) $\frac{4n^2 + 4n + 1}{n^2 + 5} \to 4$. (d) $\frac{n^3}{n^2 + 1} = n - \frac{n}{n^2 + 1} > n - 1$, which grows past every bound, so there is no limit.
:::

::: solution exr:sql-cobweb-draw
From 0: $0, 1, 1.5, 1.75, 1.875$. From 4: $4, 3, 2.5, 2.25, 2.125$. Both approach 2, where the line $y = \frac{x}{2} + 1$ meets $y = x$. The first cobweb climbs a staircase from below and the second descends one from above. Since $x_{n+1} - 2 = \frac{x_n}{2} - 1 = \frac{x_n - 2}{2}$, we get $x_n - 2 = \frac{x_0 - 2}{2^n}$, which tends to 0 by @thm:gsq-size.
:::

::: solution exr:sql-heron5
$x_1 = 2.25$, $x_2 = 2.236\,111$ and $x_3 = 2.236\,067\,978$. They get 1, 3 and 9 decimals right. The errors $0.014$, $4.3 \cdot 10^{-5}$ and $4 \cdot 10^{-10}$ follow the rule $x_{n+1} - \sqrt5 = \frac{(x_n - \sqrt5)^2}{2x_n}$.
:::

::: solution exr:sql-sign
Suppose that $L < 0$, and let $\varepsilon = -L > 0$. From some $N$ on, $|a_n - L| < -L$, so $a_n < L + (-L) = 0$. This contradicts $a_n \ge 0$. So $L \ge 0$. For the second part, $b_n - a_n \ge 0$ and $b_n - a_n \to B - A$ by @thm:sql-rules, so $B - A \ge 0$. With $a_n = 0$ and $b_n = \frac1n$ we have $a_n < b_n$ for every $n$, but both limits are 0.
:::

::: solution exr:sql-squeeze-use
(a) $\frac{1}{n^2} \le \frac{2 + \sin n}{n^2} \le \frac{3}{n^2}$, so the limit is 0. (b) The terms lie between $-\frac{1}{\sqrt n}$ and $\frac{1}{\sqrt n}$, so the limit is 0. (c) $1 - \frac1n \le \frac{n + \cos n}{n} \le 1 + \frac1n$, so the limit is 1. (d) $\frac{10n}{3} - 1 < \lfloor \frac{10n}{3} \rfloor \le \frac{10n}{3}$, so the terms lie between $\frac{10}{3} - \frac1n$ and $\frac{10}{3}$, and the limit is $\frac{10}{3}$.
:::

::: solution exr:sql-conjugate
$$ \sqrt{n^2 + n} - n = \frac{(n^2 + n) - n^2}{\sqrt{n^2 + n} + n} = \frac{n}{\sqrt{n^2 + n} + n} = \frac{1}{\sqrt{1 + \frac1n} + 1}. $$
By @prop:sql-inside, $\sqrt{1 + \frac1n} \to 1$, so the limit is $\frac12$. The argument "both are about $n$" ignores the size of the error. Both numbers are large, and an error that is small compared with $n$ can still be $\frac12$. In fact $\sqrt{n^2 + n}$ is close to $n + \frac12$.
:::

::: solution exr:sql-infinity
For $n \ge 4$, $n^2 - 3n = n(n - 3) \ge n$. Given a level $M$, let $N$ be a whole number with $N \ge 4$ and $N > M$. Then $n^2 - 3n \ge n \ge N > M$ for every $n \ge N$. For the second sequence, $(n + 1)(n - 1) + 2 = n^2 + 1$, so $\frac{n^2 + 1}{n + 1} = n - 1 + \frac{2}{n + 1} > n - 1$, which is above $M$ for every $n > M + 1$.
:::

::: solution exr:sql-geometric
$S_n = \frac{a}{1 - r} - \frac{a}{1 - r}\,r^n$. Since $|r| < 1$, $r^n \to 0$ by @thm:gsq-size and the squeeze. By parts 1 and 2 of @thm:sql-rules, $S_n \to \frac{a}{1 - r} - 0 = \frac{a}{1 - r}$.
:::

::: solution exr:sql-compare
(a) $\log_2 n$, $\sqrt n$, $n^3$, $1.5^n$, $3^n$, $n!$, $n^n$. For the first pair, take $k$ with $2^k \le n < 2^{k+1}$: then $\frac{\log_2 n}{\sqrt n} < \frac{k + 1}{(\sqrt2)^k}$, which tends to 0 by @prop:sql-ladder with $b = \sqrt2$. Also $\frac{1.5^n}{3^n} = \left(\frac12\right)^n \to 0$. The other steps are in @prop:sql-ladder. (b) $\frac{n^5}{2^n} \to 0$, so $\frac{2^n}{n^5} \to \infty$ by @prop:sql-reciprocal. $\frac{10^n}{n!} \to 0$. And $\frac{n^2 \cdot 2^n}{3^n} = \frac{n^2}{1.5^n} \to 0$.
:::

::: hint exr:sql-nth-root
All terms of the binomial expansion of $(1 + d_n)^n$ are at least 0. Keep only the term $\binom{n}{2} d_n^2$.
:::

::: solution exr:sql-nth-root
For $n \ge 2$, the binomial theorem gives $n = (1 + d_n)^n \ge \binom{n}{2} d_n^2 = \frac{n(n - 1)}{2}\,d_n^2$. So $d_n^2 \le \frac{2}{n - 1}$ and $0 \le d_n \le \sqrt{\frac{2}{n - 1}}$. The right side tends to 0 by @prop:sql-inside, so $d_n \to 0$ by the squeeze, and $n^{1/n} = 1 + d_n \to 1$.
:::

::: hint exr:sql-nested
If $a < b$, then $\sqrt{2 + a} < \sqrt{2 + b}$, and $\sqrt{2 + b} < 2$ when $b < 2$.
:::

::: solution exr:sql-nested
For $n = 1$: $x_1 = 1$ and $x_2 = \sqrt3 = 1.73$, so $1 \le x_1 < x_2 < 2$. If $1 \le x_n < x_{n+1} < 2$, then $x_{n+2} = \sqrt{2 + x_{n+1}} > \sqrt{2 + x_n} = x_{n+1}$, and $x_{n+2} < \sqrt{2 + 2} = 2$. Also $x_{n+1} > x_n \ge 1$. By induction the claim holds for every $n$. The sequence increases and is bounded above by 2, so it has a limit by @thm:sql-monotone, and by @ex:sql-fixed the limit is 2. From $x_1 = 3$ the terms $3, \sqrt5 = 2.236, 2.058, \dots$ decrease and stay above 2, by the same induction with the inequalities reversed. They tend to 2 again.
:::

::: hint exr:sql-e-squared
$\left(1 + \frac1n\right)^{2n} = a_n \cdot a_n$, and $\left(1 + \frac{1}{2n}\right)^{n} = \sqrt{a_{2n}}$.
:::

::: solution exr:sql-e-squared
By the product rule, $a_n^2 \to e^2$. For the second, let $\varepsilon > 0$ and take $N$ with $|a_n - e| < \varepsilon$ for $n \ge N$. For $n \ge N$ also $2n \ge N$, so $|a_{2n} - e| < \varepsilon$. Thus $a_{2n} \to e$. Since $\left(1 + \frac{1}{2n}\right)^{n} = \sqrt{a_{2n}}$, @prop:sql-inside gives the limit $\sqrt{e} = 1.648\ldots$
:::

::: hint exr:sql-fibonacci
$\frac{F_{n+2}}{F_{n+1}} = \frac{F_{n+1} + F_n}{F_{n+1}}$. For the inequality, write $r_{n+1} - \varphi = \frac{1}{r_n} - \frac{1}{\varphi}$ over a common denominator.
:::

::: solution exr:sql-fibonacci
$r_{n+1} = \frac{F_{n+1} + F_n}{F_{n+1}} = 1 + \frac{F_n}{F_{n+1}} = 1 + \frac{1}{r_n}$, and $r_n \ge 1$ since $F_{n+1} \ge F_n$. Then
$$ |r_{n+1} - \varphi| = \left|\frac{1}{r_n} - \frac{1}{\varphi}\right| = \frac{|\varphi - r_n|}{r_n\varphi} \le \frac{|r_n - \varphi|}{\varphi}. $$
By induction $|r_n - \varphi| \le \frac{|r_1 - \varphi|}{\varphi^{n-1}}$. Since $\frac{1}{\varphi} = 0.618 < 1$, the right side tends to 0 by @thm:gsq-size, and $r_n \to \varphi$.
:::

::: hint exr:sql-outside
Write $\tan\frac{\pi}{n} = \frac{\sin(\pi/n)}{\cos(\pi/n)}$, so that $q_n = \frac{p_n}{\cos(\pi/n)}$.
:::

::: solution exr:sql-outside
$q_6 = 6\tan\frac{\pi}{6} = \frac{6}{\sqrt3} = 2\sqrt3 = 3.464$ and $q_{96} = 3.142\,71$, which is less than $3\frac17 = 3.142\,857$. Since $\frac{\pi}{n} \to 0$, @prop:sql-inside gives $\cos\frac{\pi}{n} \to \cos 0 = 1$. With $p_n \to \pi$ from @prop:sql-pi, the quotient rule gives $q_n = \frac{p_n}{\cos(\pi/n)} \to \frac{\pi}{1} = \pi$.
:::

::: hint exr:sql-cesaro
Given $\varepsilon$, choose $N$ with $|a_n| < \frac{\varepsilon}{2}$ for $n > N$. Split the sum into the first $N$ terms, which add up to a fixed number, and the rest.
:::

::: solution exr:sql-cesaro
Let $\varepsilon > 0$, choose $N$ as in the hint, and let $C = |a_1| + \dots + |a_N|$. For $n > N$,
$$ |m_n| \le \frac{C}{n} + \frac{|a_{N+1}| + \dots + |a_n|}{n} < \frac{C}{n} + \frac{n - N}{n} \cdot \frac{\varepsilon}{2} < \frac{C}{n} + \frac{\varepsilon}{2}. $$
For $n > \frac{2C}{\varepsilon}$ also $\frac{C}{n} < \frac{\varepsilon}{2}$, so $|m_n| < \varepsilon$. If $a_n \to L$, apply this to $a_n - L \to 0$: the average of the $a_k - L$ is $m_n - L$, so $m_n \to L$. For $a_n = (-1)^n$, $m_n$ is $-\frac1n$ or 0, so $m_n \to 0$, while $a_n$ has no limit.
:::

::: hint exr:sql-sine-button
After one press, $x_1$ lies in $[-1, 1]$. For $0 < x_1 \le 1$, show that the terms decrease and stay positive, and use @thm:sql-monotone. For $x_1 < 0$ use $\sin(-x) = -\sin x$.
:::

::: solution exr:sql-sine-button
$x_1 = \sin x_0$ lies in $[-1, 1]$. If $x_1 = 0$, all later terms are 0. If $0 < x_1 \le 1$, then by induction $0 < x_{n+1} = \sin x_n < x_n \le 1$. The terms decrease and are bounded below by 0, so they have a limit $L$ in $[0, 1]$, and $\sin L = L$ as in @ex:sql-fixed. If $L > 0$ then $\sin L < L$, so $L = 0$. If $x_1 < 0$, the terms are the negatives of the terms from $-x_1$, and they tend to 0 too.

For the cosine button, each press multiplies the error by at most $\sin 1 < 1$, so the error falls like a geometric sequence. For the sine button, $\frac{x_{n+1}}{x_n} = \frac{\sin x_n}{x_n}$ lies between $\cos x_n$ and 1 by @thm:nfo-sinc, so it tends to 1. There is no fixed factor below 1, and the terms creep towards 0: after 100 presses they still have the size $0.17$.
:::
