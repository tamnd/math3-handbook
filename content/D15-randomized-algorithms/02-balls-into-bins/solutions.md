---
title: Solutions
---

## Check yourself

::: answer chk:bins-opening

1. There are $\binom{23}{2} = 253$ pairs. Each pair shares a birthday with probability $\frac{1}{365}$, so by linearity of expectation the expected number of such pairs is $253/365 = 0.693$.
2. Each ball goes into the bin $1$ with probability $\frac{1}{n}$, independently of the other balls. So $X_1$ has the law $\operatorname{Bin}(m, \frac{1}{n})$, and its mean is $m/n$.
3. Exactly one of $X_1$ and $X_2$ is $1$. So $\mathbb{P}(X_1 = 1, X_2 = 1) = 0$, but $\mathbb{P}(X_1 = 1)\,\mathbb{P}(X_2 = 1) = \frac{1}{4}$.
:::

::: answer chk:bins-chernoff

1. Here $\mu = 5$ and $(1 + \delta)\mu = 10$, so $\delta = 1$. Part 1 gives $e^{-5/3} = 0.189$.
2. The step that writes $\mathbb{E}[e^{tX}]$ as the product of the $\mathbb{E}[e^{tX_i}]$. This is @thm:mgf-sum-independent, and it needs independence.
3. No. Part 3 needs the true mean $\mu$, or a lower bound on it. If $\mu = 0$, then $X = 0$ surely, and $\mathbb{P}(X \le (1 - \delta)\mu_H) = 1$ for every $\mu_H > 0$.
:::

::: answer chk:bins-median

1. We need $e^{-(2k+1)/8} \le 10^{-9}$, that is $2k + 1 \ge 72\ln 10 = 165.8$. So $167$ copies suffice.
2. The sorted values are $1, 2, 5$, so the median is $2$.
3. The proof bounds the number of bad copies by Hoeffding's inequality (@thm:hoeffding). This needs the indicators of the bad events to be independent.
:::

::: answer chk:bins-max-load

1. With $M = 3$ the bound is $1/3! = \frac{1}{6}$.
2. The union bound (@thm:union-bound) holds for any events, dependent or not. It needs only the probability of each event.
3. Here $3\ln n/\ln\ln n = 15.78$. So with probability at least $1 - 10^{-6}$, every load is at most $15$.
:::

::: answer chk:bins-poisson

1. Here $\lambda = \frac{1}{2}$. The conditional probability is $\lambda e^{-\lambda} \cdot e^{-\lambda}/(2\lambda e^{-2\lambda}) = \frac{1}{2}$. One ball goes into the bin $1$ with probability $\frac{1}{2}$, so $\mathbb{P}(X^{(1)} = (1, 0)) = \frac{1}{2}$ as well.
2. Yes. A ball never empties a bin, so if no bin is empty after $r$ balls, no bin is empty after $r + 1$ balls. Hence $g(r+1) \le g(r)$.
3. The step that writes $\mathbb{P}(Y^{(n)} \in A)$ as a product of $n$ equal factors. It needs the loads to be independent, which holds only in the Poisson model.
:::

::: answer chk:bins-empty

1. The share of empty bins is about $e^{-m/n} = e^{-2} = 0.135$.
2. The ball leaves one bin and enters another. Only these two bins change. The first can become empty and the second can become nonempty, so $Z$ changes by $-1$, $0$ or $1$.
3. We need $e^{-c} \le 0.01$, so $c = \ln 100$, and $t \ge 100\ln 100 + 100\ln 100 = 921.03$. So $922$ balls suffice. The sharper form $100 \cdot 0.99^t \le 0.01$ gives $917$ balls.
:::

::: answer chk:bins-two-choices

1. Map each bin with load at least $i$ to its $i$-th ball. This ball has height $i$, and different bins give different balls. So $\nu_i(t) \le \eta_i(t)$. The inequality is strict when some bin has load at least $i + 1$, since that bin holds a ball of height $i + 1$, which is not the image of any bin.
2. $\beta_7 = e\beta_6^2/n = e\,n^2/(4e^2 n) = n/(4e)$, and $\beta_8 = e\beta_7^2/n = n/(16e)$.
3. It is $(\nu_i(t-1)/n)^3$, since all three independent choices must lie among the $\nu_i(t-1)$ bins of load at least $i$.
:::

## Exercises

::: solution exr:bins-empty-twenty
By @eq:bins-empty-mean, $\mathbb{E}Z = 20 \cdot 0.95^{20} = 7.1697$. The number $n/e$ is $7.3576$. By @exr:bins-one-minus-x, $(1 - \frac{1}{n})^n \le e^{-1}$, so $\mathbb{E}Z = n(1 - \frac{1}{n})^n \le n/e$. The inequality is strict, since $1 - x < e^{-x}$ for $x \ne 0$. The run of @ex:bins-twenty with one choice left $6$ bins empty.
:::

::: solution exr:bins-pairs
For a pair $\{s, t\}$ of balls, let $I_{st}$ be the indicator of the event that $s$ and $t$ lie in the same bin. Ball $t$ lands in the bin of ball $s$ with probability $\frac{1}{n}$, since the balls are independent. The number of pairs in the same bin is the sum of the $\binom{m}{2}$ indicators, so by @thm:linearity-expectation its mean is $\binom{m}{2}/n$. For $m = n = 20$ this is $190/20 = 9.5$, and the run had $7$ such pairs. For $23$ people the mean is $253/365 = 0.693$. Let $W$ be the number of pairs with a shared birthday. Then $\mathbb{P}(W \ge 1) \le \mathbb{E}W$, by @thm:markov-inequality. The mean is larger, because a room with a shared birthday can hold two or more such pairs.
:::

::: solution exr:bins-thousand-coins
Here $\mu = 500$, and $X \ge 600$ means $X \ge (1 + \delta)\mu$ with $\delta = \frac{1}{5}$. Then $\varphi(\frac{1}{5}) = 1.2\ln 1.2 - 0.2 = 0.0187859$. The bound of @thm:bins-chernoff is $e^{-500 \cdot 0.0187859} = e^{-9.3929} = 8.33107 \cdot 10^{-5}$. Part 1 of @cor:bins-chernoff-forms gives $e^{-500/75} = 0.00127263$. Hoeffding's inequality with $s = 100$ gives $e^{-2 \cdot 100^2/1000} = e^{-20} = 2.06115 \cdot 10^{-9}$.

Hoeffding's bound is the best. It is only a factor $15$ above the exact $1.36423 \cdot 10^{-10}$. For fair coins the mean is half of $N$, and the variance $N/4 = 250$ is the largest possible. The multiplicative bound behaves as if the variance were $\mu = 500$, which is the variance of a Poisson law with this mean. So its exponent $9.39$ is about half of the exponent $20$ of Hoeffding.
:::

::: solution exr:bins-one-minus-x
Let $f(x) = e^{-x} - 1 + x$. Then $f'(x) = 1 - e^{-x}$, which is negative for $x < 0$ and positive for $x > 0$. So $f$ has its least value at $0$, and $f(0) = 0$. Hence $1 - x \le e^{-x}$ for every real $x$.

Put $x = \frac{1}{n}$. Both sides of $0 \le 1 - \frac{1}{n} \le e^{-1/n}$ are nonnegative, and $y \mapsto y^m$ is nondecreasing on $[0, \infty)$. So $(1 - \frac{1}{n})^m \le e^{-m/n}$, and $m = n$ gives $(1 - \frac{1}{n})^n \le e^{-1}$.

For $n \ge 2$, apply the inequality $1 + y \le e^y$ (the case $x = -y$) with $y = \frac{1}{n-1}$. Then
$$ \begin{aligned} \Bigl(1 - \frac{1}{n}\Bigr)^{n-1} &= \Bigl(\frac{n-1}{n}\Bigr)^{n-1} = \Bigl(1 + \frac{1}{n-1}\Bigr)^{-(n-1)} \\ &\ge \bigl(e^{1/(n-1)}\bigr)^{-(n-1)} = e^{-1} . \end{aligned} $$
:::

::: solution exr:bins-median-good
Sort the numbers as $z_{(1)} \le \dots \le z_{(2k+1)}$, so the median is $z_{(k+1)}$. Assume $z_{(k+1)} > \theta + \varepsilon$. Then the $k + 1$ numbers $z_{(k+1)}, \dots, z_{(2k+1)}$ lie outside the interval, and at most $k$ numbers lie in it. This is false. In the same way $z_{(k+1)} < \theta - \varepsilon$ is impossible. So the median lies in $[\theta - \varepsilon, \theta + \varepsilon]$.

The five numbers $0, 1, 5, 6, 7$ have exactly two numbers in $[-1, 1]$, and their median $5$ lies outside.
:::

::: solution exr:bins-chernoff-half
Part 1. Let $g(\delta) = \delta^2/2 - \varphi(\delta)$. Then $g(0) = 0$, $g'(\delta) = \delta - \ln(1 + \delta)$ and $g'(0) = 0$. Also $g''(\delta) = 1 - 1/(1 + \delta) > 0$ for $\delta > 0$. So $g' > 0$ on $(0, \infty)$, and $g(\delta) > 0$ for $\delta > 0$. Hence $e^{-\mu\varphi(\delta)} > e^{-\delta^2\mu/2}$.

Part 2. Let $\psi(\delta) = \varphi(\delta) - \delta^2/(2 + \delta)$. Write $\delta^2/(2 + \delta) = \delta - 2 + 4/(2 + \delta)$. Then
$$ \psi'(\delta) = \ln(1 + \delta) - 1 + \frac{4}{(2 + \delta)^2} , \qquad \psi''(\delta) = \frac{1}{1 + \delta} - \frac{8}{(2 + \delta)^3} . $$
We have $\psi(0) = 0$ and $\psi'(0) = 0$. Since $(2 + \delta)^3 = 8 + 12\delta + 6\delta^2 + \delta^3 \ge 8(1 + \delta)$, we get $\psi'' \ge 0$ for $\delta \ge 0$. So $\psi' \ge 0$ and $\psi \ge 0$ on $[0, \infty)$. By @thm:bins-chernoff, $\mathbb{P}(X \ge (1 + \delta)\mu) \le e^{-\mu\varphi(\delta)} \le e^{-\delta^2\mu/(2+\delta)}$.

For $0 < \delta \le 1$ we have $2 + \delta \le 3$, so this bound is at least as strong as part 1 of @cor:bins-chernoff-forms. It also holds for $\delta > 1$, where its exponent is about $\delta\mu$.
:::

::: solution exr:bins-two-to-minus-r
Write $1 + \delta = c$, so $(1 + \delta)\mu = R$.

Part 1. Since $e^\delta \le e^{1+\delta}$, the bound of @thm:bins-chernoff is at most $(e^c/c^c)^\mu = (e/c)^{R}$. For $c \ge 2e$ this is at most $2^{-R}$.

Part 2. The bound of @thm:bins-chernoff is $\exp(\mu((c - 1) - c\ln c))$, and $2^{-R} = \exp(-\mu c\ln 2)$. So the bound is at most $2^{-R}$ exactly when $(c - 1) - c\ln c \le -c\ln 2$, that is $h(c) = c\ln(c/2) - c + 1 \ge 0$. Now $h'(c) = \ln(c/2)$, so $h$ decreases on $(1, 2]$ and increases on $[2, \infty)$. Also $h(1) = -\ln 2 < 0$, $h(2) = -1$ and $h(c) \to \infty$. So $h$ has exactly one root $c^*$ in $(1, \infty)$, and $h(c) \ge 0$ exactly for $c \ge c^*$. Newton's method gives $c^* = 4.31107$, so the least $c$ is $4.311$. This is below $2e = 5.437$ and below the $6$ of @cor:bins-chernoff-forms.
:::

::: solution exr:bins-bounded-chernoff
Let $x \in [0, 1]$. Then $tx = x \cdot t + (1 - x) \cdot 0$ is a convex combination of $t$ and $0$. The function $y \mapsto e^y$ is convex, so $e^{tx} \le x e^t + (1 - x) = 1 + x(e^t - 1)$. Put $x = X_i$ and take expectations:
$$ \mathbb{E}\bigl[e^{tX_i}\bigr] \le 1 + \mathbb{E}[X_i](e^t - 1) \le \exp\bigl(\mathbb{E}[X_i](e^t - 1)\bigr) . $$
The proof of @thm:bins-chernoff uses about the $X_i$ only this bound, for $t > 0$, and their independence. So the theorem holds for $X$, and parts 1 and 2 of @cor:bins-chernoff-forms follow from it as before. The proof of part 3 uses the same bound with $-t$ in place of $t$. The bound above holds for every real $t$, so part 3 also holds.
:::

::: solution exr:bins-heavy
Each load $X_j$ has the law $\operatorname{Bin}(m, \frac{1}{n})$, a sum of $m$ independent coins with the mean $\mu = m/n$. Here $\ln n \le \mu \le 2\ln n$, so $R = 12\ln n \ge 6\mu$. Part 2 of @cor:bins-chernoff-forms gives $\mathbb{P}(X_j \ge 12\ln n) \le 2^{-12\ln n} = n^{-12\ln 2}$. The union bound over the $n$ bins gives
$$ \mathbb{P}\Bigl(\max_j X_j \ge 12\ln n\Bigr) \le n^{1 - 12\ln 2} = n^{-7.318} \le n^{-3} . $$
Since $\ln n \le m/n$, the maximum load is then less than $12\,m/n$.
:::

::: solution exr:bins-coupon-lower
Call a ball new if it lands in an empty bin. Ball number $s$ is thrown while exactly $i - 1$ bins are nonempty for some $i$, and this $i$ is a function of the balls before it. Given all earlier balls, ball $s$ is new with probability $(n - i + 1)/n$, since it is independent of them. Now fix positive integers $s_1, \dots, s_n$. The event $T_1 = s_1, \dots, T_n = s_n$ says, for each of the first $s_1 + \dots + s_n$ balls, whether it is new. Multiply the conditional probabilities ball by ball:
$$ \mathbb{P}(T_1 = s_1, \dots, T_n = s_n) = \prod_{i=1}^{n} \Bigl(\frac{i-1}{n}\Bigr)^{s_i - 1} \frac{n - i + 1}{n} . $$
This is a product of geometric laws with the parameters $p_i = (n - i + 1)/n$. So the $T_i$ are independent and $T_i$ is geometric with parameter $p_i$.

By @prop:dl-geometric-mean-variance, $\operatorname{Var}T_i = (1 - p_i)/p_i^2 = n(i-1)/(n-i+1)^2 < n^2/(n-i+1)^2$. By @thm:variance-of-sum,
$$ \operatorname{Var}T = \sum_{i=1}^{n} \operatorname{Var}T_i < n^2 \sum_{k=1}^{n} \frac{1}{k^2} < \frac{\pi^2 n^2}{6} . $$
Also $\mathbb{E}T = nH_n \ge n\ln n$. So $T \le n\ln n - cn$ implies $|T - \mathbb{E}T| \ge cn$, and @thm:chebyshev-inequality gives
$$ \mathbb{P}(T \le n\ln n - cn) \le \frac{\operatorname{Var}T}{c^2n^2} \le \frac{\pi^2}{6c^2} . $$
:::

::: solution exr:bins-compute
The function `Throw` of the Go package in examples/D15/bins throws the balls, and the test `TestCompute` makes the runs. It uses the generator `rand.NewPCG(d, n)` of math/rand/v2 for each pair $(n, d)$. Ties go to the first chosen bin. The table gives the share of runs with each maximum load.

| $n$ | rule | runs | maximum load: share of runs |
| --- | --- | --- | --- |
| $10^3$ | one choice | $10^4$ | $4$: $2.24\%$, $5$: $53.13\%$, $6$: $36.45\%$, $7$: $7.00\%$, $8$: $1.11\%$, $9$: $0.06\%$, $10$: $0.01\%$ |
| $10^3$ | two choices | $10^4$ | $2$: $0.01\%$, $3$: $99.37\%$, $4$: $0.62\%$ |
| $10^6$ | one choice | $100$ | $8$: $32\%$, $9$: $57\%$, $10$: $10\%$, $13$: $1\%$ |
| $10^6$ | two choices | $100$ | $4$: $100\%$ |

With one choice and $n = 10^3$, no run reached the threshold $10.72$ of @prop:bins-max-load-upper, and no run had a maximum load below $4$. This agrees with the proof of @cor:bins-max-load-lower, which bounds the probability of a maximum load below $4$ by $4.41 \cdot 10^{-7}$ for $n = 1000$. The share of runs with maximum load at least $7$ is $8.18\%$. The union bound of @ex:bins-max-load-thousand gives at most $8.2\%$, and it is nearly exact here, since two bins with load $7$ are rare. For $n = 10^6$ every run lies between $\lceil 5.261 \rceil = 6$ and $15.78$.

One run with $n = 10^6$ and one choice had a maximum load of $13$. This is a rare event. A fixed bin has load at least $13$ with probability $6.4 \cdot 10^{-11}$, so the chance of a load of $13$ in one run is about $6.4 \cdot 10^{-5}$, and in $100$ runs about $0.6\%$. In that run the other loads were small: one bin had load $10$, one had load $9$, and all others had load at most $8$. The rare runs show why a bound must hold with a stated probability: a few samples cannot show the tail.

With two choices the maximum load is $3$ or $4$ in all but one of the $10^4$ runs for $n = 10^3$, and that run had the maximum load $2$. For $n = 10^6$ it is $4$ in every run. The proof of @thm:bins-two-choices gives the bound $11$ for $n = 10^6$ in @ex:bins-million. The runs are far below it.
:::

::: solution exr:bins-poisson-increasing
Part 1. Here $a_k = e^{-m}m^k/k!$. So
$$ \frac{a_{m+j}}{a_{m-1-j}} = \frac{m^{2j+1}\,(m-1-j)!}{(m+j)!} . $$
The quotient $(m+j)!/(m-1-j)!$ is the product of the $2j + 1$ integers from $m - j$ to $m + j$. Pair $m - i$ with $m + i$ for $i = 1, \dots, j$. This gives $m\prod_{i=1}^{j}(m^2 - i^2)$, and the claim follows. All factors $m^2 - i^2$ are positive, since $j \le m - 1$.

Part 2. Each factor $m^2/(m^2 - i^2)$ is at least $1$, so $a_{m+j} \ge a_{m-1-j}$ for $0 \le j \le m - 1$. Sum over $j$:
$$ \mathbb{P}(S \ge m) \ge \sum_{j=0}^{m-1} a_{m+j} \ge \sum_{j=0}^{m-1} a_{m-1-j} = \mathbb{P}(S \le m - 1) = 1 - \mathbb{P}(S \ge m) . $$
So $\mathbb{P}(S \ge m) \ge \frac{1}{2}$.

Part 3. Keep the terms $k \ge m$ in @eq:bins-poisson-total, and use $g(k) \ge g(m)$ for $k \ge m$. This gives $\mathbb{E}f(Y^{(m)}) \ge g(m)\,\mathbb{P}(S \ge m) \ge \frac{1}{2}\,g(m)$. Since $g(m) = \mathbb{E}f(X^{(m)})$, we get $\mathbb{E}f(X^{(m)}) \le 2\,\mathbb{E}f(Y^{(m)})$.
:::

::: solution exr:bins-two-n
Write $\nu_i = \nu_i(2n)$ and $\eta_i = \eta_i(2n)$. Each bin with load at least $i$ holds at least $i$ of the $2n$ balls, so $\nu_i \le 2n/i$. For $i \ge 22$ this is at most $n/11 \le n/(4e)$, since $4e < 11$. Put
$$ \beta_{22} = \frac{n}{4e} , \qquad \beta_{i+1} = \frac{2e\,\beta_i^2}{n} , \qquad p_i = \Bigl(\frac{\beta_i}{n}\Bigr)^{2} \qquad (i \ge 22) . $$
The binomial law of @eq:bins-step with $m = 2n$ and $b = \beta_i$ has the mean $2np_i$, and $\beta_{i+1} = e \cdot 2np_i$. With $r_i = 2e\beta_i/n$ we get $r_{i+1} = r_i^2$ and $r_{22} = \frac{1}{2}$. So $\beta_{22+k} = n\,2^{-2^k}/(2e)$ and $2np_{22+k} = n\,2^{-2^{k+1}}/(2e^2)$.

Let $E_i$ be the event $\nu_i \le \beta_i$, and let $i^*$ be the least $i \ge 22$ with $2np_i < 2\ln n$. Then $E_{22}$ always holds. Step 2 of the proof of @thm:bins-two-choices works without change, with the mean $2np_i$ in place of $np_i$, and gives $\mathbb{P}(\text{not } E_{i^*}) \le (i^* - 22)/n^2$. With $k_0 = \lceil \log_2\log_2 n \rceil$ and $k = k_0 - 1$ we get $2np_{21+k_0} \le 1/(2e^2) < 2\ln n$, so $i^* \le 21 + k_0$.

Step 3 works without change and gives $\mathbb{P}(\nu_{i^*+1} > 6\ln n \text{ and } E_{i^*}) \le n^{-2}$. In Step 4 there are $2n$ balls. If $6\ln n \ge n$, then $2592\ln^4 n/n^2 \ge 2n^2 > 1$, and the claim holds, because every probability is at most $1$. Otherwise the probability that at least two balls have height $i^* + 2$ or more and $\nu_{i^*+1} \le 6\ln n$ is at most
$$ \binom{2n}{2}\Bigl(\frac{6\ln n}{n}\Bigr)^{4} \le 2n^2 \cdot \frac{1296\ln^4 n}{n^4} = \frac{2592\ln^4 n}{n^2} . $$
So $\mathbb{P}(\max_j X_j \ge i^* + 3) \le (i^* - 21 + 2592\ln^4 n)/n^2 \le (k_0 + 2592\ln^4 n)/n^2$. As in the proof of @thm:bins-two-choices, $k_0 \le 3\ln n \le 3\ln^4 n$, so the error is at most $2600\ln^4 n/n^2$. Finally $i^* + 3 \le k_0 + 24$. So the maximum load is at most $k_0 + 23$ with probability at least $1 - 2600\ln^4 n/n^2$.
:::

::: solution exr:bins-lower-constants
Part 1. Let $f(y) = y\ln y - y + 1 + \frac{1}{2}\ln y$. The proof of @thm:bins-poisson shows $\ln k! \le f(k)$. Now $f'(y) = \ln y + 1/(2y) > 0$ for $y \ge 1$, so $f$ increases on $[1, \infty)$. Since $k \le x + 1$, we get $\ln k! \le f(x + 1) = (x + 1)\ln(x + 1) - x + \frac{1}{2}\ln(x + 1)$.

Part 2. The inequality $k! \le n/(2e\ln n)$ reads $\ln k! \le L - 1 - \ln 2 - \ell$. We bound each term of part 1. First $\ln(x + 1) \le \ln x + 1/x$, since $\ln(1 + 1/x) \le 1/x$. Next $\ln x = \ell - \ln\ell \le \ell$, and $x\ln x = L - x\ln\ell$. So
$$ \begin{aligned} (x + 1)\ln(x + 1) &\le x\ln x + \ln x + 1 + \frac{1}{x} \le L - x\ln\ell + \ell + 1 + \frac{1}{x} , \\ \frac{1}{2}\ln(x + 1) &\le \frac{\ell}{2} + \frac{1}{2x} . \end{aligned} $$
Hence $\ln k! \le L - x(1 + \ln\ell) + 1.5\ell + 1 + 1.5/x$. The function $\ell \mapsto e^\ell/\ell$ increases for $\ell \ge 1$, and at $\ell = 3$ it is $6.695$. So $1/x \le 0.15$, and $\ln k! \le L - x(1 + \ln\ell) + 1.5\ell + 1.225$. This is at most $L - 1 - \ln 2 - \ell$ when $x(1 + \ln\ell) \ge 2.5\ell + 2.225 + \ln 2$. Since $2.225 + \ln 2 = 2.918 \le 3.2$, the inequality $x(1 + \ln\ell) \ge 2.5\ell + 3.2$ is enough.

Part 3. Let $G(\ell) = (e^\ell/\ell)(1 + \ln\ell) - 2.5\ell - 3.2$. At $\ell = 3$ we get $G(3) = 6.695 \cdot 2.0986 - 10.7 = 3.35 > 0$. The derivative of $(e^\ell/\ell)(1 + \ln\ell)$ is
$$ \frac{e^\ell}{\ell}\Bigl((1 + \ln\ell)\Bigl(1 - \frac{1}{\ell}\Bigr) + \frac{1}{\ell}\Bigr) \ge 6.695 \cdot \frac{2}{3} \cdot 2.0986 = 9.37 $$
for $\ell \ge 3$, which is more than $2.5$. So $G$ increases on $[3, \infty)$, and $G(\ell) > 0$ for all $\ell \ge 3$.

Part 4. Write $\rho(n) = n/(e\ln(2n))$, as in @eq:bins-lower-condition. For $n > e^e$ the number $k$ is a nondecreasing function of $n$, since $\ell \mapsto e^\ell/\ell$ increases. So each value of $k$ holds on an interval of integers $n$. A program finds the first $n$ of each interval by bisection: $n = 94$ for $k = 4$, $5504$ for $k = 5$, $332106$ for $k = 6$ and $24128092$ for $k = 7$. At $94$ the condition fails, since $\rho(94) = 6.604 < 24$. The program then tests each $n$ of this interval in turn. The condition fails up to $n = 442$, where $\rho(442) = 23.967$, and holds from $n = 443$ on. At the other three points it holds, since $217.57 \ge 120$, $9113.2 \ge 720$ and $501707.6 \ge 5040$. For $n \le 93$ a test of each $n$ shows that the condition fails exactly for $3 \le n \le 83$. So @eq:bins-lower-condition fails exactly for $3 \le n \le 83$ and for $94 \le n \le 442$, and the proof of @cor:bins-max-load-lower covers every $n \ge 443$.
:::

::: solution exr:bins-left
Only one step of the proof of @thm:bins-two-choices uses the rule of choice: the bound on the probability that ball $t$ has height at least $i + 1$, given the past. All the rest uses only the counts $\nu_i$ and $\eta_i$, @eq:bins-nu-eta and @lem:bins-domination. So it suffices to prove @eq:bins-step for the new rule.

Let $L_t$ and $R_t$ be the two choices of ball $t$, and let $X_t = (L_t, R_t)$. The tie rule is fixed, so the bin of ball $t$ is a function of $X_1, \dots, X_t$, and $X_t$ is independent of $X_1, \dots, X_{t-1}$. Ball $t$ has height at least $i + 1$ exactly when both $L_t$ and $R_t$ have load at least $i$, whatever the tie rule does. Let $\nu^L$ and $\nu^R$ be the numbers of bins with load at least $i$ in the two halves after $t - 1$ balls. Then $\nu^L + \nu^R = \nu_i(t-1)$, and, given the past, the probability of this event is
$$ \begin{aligned} \frac{\nu^L}{n/2} \cdot \frac{\nu^R}{n/2} &= \frac{4\nu^L\nu^R}{n^2} \\ &\le \frac{4}{n^2}\Bigl(\frac{\nu^L + \nu^R}{2}\Bigr)^{2} = \Bigl(\frac{\nu_i(t-1)}{n}\Bigr)^{2} . \end{aligned} $$
So, as before, $\mathbb{P}(Y_t = 1 \mid X_1, \dots, X_{t-1}) \le (b/n)^2$, and @eq:bins-step holds. The rest of the proof gives @eq:bins-two-choices for this rule.
:::

::: solution exr:bins-abku-lower
Step 1. Write $\gamma_i = n\,2^{-a_i}$. The rule $\gamma_{i+1} = \gamma_i^2/(2^{i+3}n)$ becomes $a_{i+1} = 2a_i + i + 3$, with $a_0 = 0$. The formula $a_i = 4 \cdot 2^i - i - 4$ holds for $i = 0$, and
$$ 2(4 \cdot 2^i - i - 4) + i + 3 = 4 \cdot 2^{i+1} - (i + 1) - 4 . $$
So it holds for all $i$ by induction. Also $a_i \ge 0$, so $\gamma_{i+1}/\gamma_i = 2^{-(a_i + i + 3)} \le \frac{1}{8}$.

Step 2. Let the two chosen bins have the loads $u \le v$ before ball $t$ arrives. If $u \ge i$ and not both loads are at least $i + 1$, then $u = i$. The ball goes into a chosen bin with the least load $u = i$, so its height is $i + 1$, whatever the tie rule does. Now let $t$ be a ball of the phase $i$, so $t - 1 \ge t_i$. The counts never decrease, so on $F_i$ we have $\nu_i(t-1) \ge \gamma_i$. The two choices are independent of the past. So, given the past, on $F_i$ and when $\nu_{i+1}(t-1) < \gamma_{i+1}$,
$$ \begin{aligned} \mathbb{P}\bigl(h(t) = i + 1 \bigm| \text{past}\bigr) &\ge \Bigl(\frac{\gamma_i}{n}\Bigr)^{2} - \Bigl(\frac{\gamma_{i+1}}{n}\Bigr)^{2} \\ &\ge \frac{63}{64}\Bigl(\frac{\gamma_i}{n}\Bigr)^{2} \ge q_i . \end{aligned} $$

Step 3. Let $X_t = (I_{t,1}, I_{t,2}, C_t)$, as before @eq:bins-step. For each ball $t$ of the phase $i$, let $Z_t = 1$ when $F_i$ fails, or $h(t) = i + 1$, or $\nu_{i+1}(t-1) \ge \gamma_{i+1}$, and $Z_t = 0$ otherwise. Then $Z_t$ is a function of $X_1, \dots, X_t$. Given the past, the first and the third case are fixed, and in those cases $Z_t = 1$ surely. In the remaining case step 2 applies. So $\mathbb{P}(Z_t = 1 \mid \text{past}) \ge q_i$ always.

Assume that $F_i$ holds and $\sum_t Z_t \ge \gamma_{i+1}$, but $\nu_{i+1}(t_{i+1}) < \gamma_{i+1}$. Then $\nu_{i+1}(t-1) < \gamma_{i+1}$ for every ball $t$ of the phase, so $Z_t = 1$ means $h(t) = i + 1$. A bin receives at most one ball of height exactly $i + 1$, so these balls lie in distinct bins, and each of these bins has load at least $i + 1$ at the time $t_{i+1}$. So $\nu_{i+1}(t_{i+1}) \ge \sum_t Z_t \ge \gamma_{i+1}$, which is false. Hence $F_i$ and $\sum_t Z_t \ge \gamma_{i+1}$ imply $F_{i+1}$.

Let $N_i = n/2^{i+1}$. Apply @lem:bins-domination to the indicators $1 - Z_t$ of the $N_i$ balls of the phase, with $p = 1 - q_i$. For its first variable take the vector $(X_1, \dots, X_{t_i + 1})$, and then $X_{t_i + 2}, \dots, X_{t_{i+1}}$. The hypothesis for the first ball holds on average over the past, since it holds given each past. For each integer $s$ the lemma gives $\mathbb{P}(\sum_t Z_t \le s) \le \mathbb{P}(\operatorname{Bin}(N_i, q_i) \le s)$.

Step 4. The mean is $N_i q_i = (n/2^{i+1}) \cdot \gamma_i^2/(2n^2) = \gamma_i^2/(2^{i+2}n) = 2\gamma_{i+1}$. By step 3 and part 3 of @cor:bins-chernoff-forms with $\delta = \frac{1}{2}$,
$$ \begin{aligned} \mathbb{P}(F_i \setminus F_{i+1}) &\le \mathbb{P}\Bigl(\sum_t Z_t < \gamma_{i+1}\Bigr) \le \mathbb{P}\bigl(\operatorname{Bin}(N_i, q_i) \le \gamma_{i+1}\bigr) \\ &\le e^{-\frac{1}{4} \cdot 2\gamma_{i+1}/2} = e^{-\gamma_{i+1}/4} . \end{aligned} $$

Step 5. The $\gamma_i$ decrease to $0$ and $\gamma_0 = n \ge 8\ln n$, so $i_1$ exists, and $\gamma_i \ge 8\ln n$ for all $i \le i_1$. Since $\gamma_{i_1} > 8$, we have $a_{i_1} < \log_2 n - 3$. Also $a_i \ge 2^i$ and $a_i \ge i$ for $i \ge 1$. So $i_1 + 1 \le \log_2 n$, the phases $0, \dots, i_1 - 1$ have integer lengths, and $t_{i_1} \le n$. Also $2^{i_1} \le \log_2 n$, so $i_1 \le \log_2\log_2 n$.

The event $F_0$ always holds, since $\nu_0(0) = n$. For $i < i_1$ step 4 gives $\mathbb{P}(F_i \setminus F_{i+1}) \le e^{-2\ln n} = n^{-2}$, so $\mathbb{P}(\text{not } F_{i_1}) \le i_1/n^2 \le \log_2\log_2 n/n^2$. On $F_{i_1}$ some bin has load at least $i_1$ after $t_{i_1}$ balls, so the maximum load is at least $i_1$ at the end.

It remains to bound $i_1$ from below. Let $A = \log_2(n/(8\ln n))$. Since $a_i \le 4 \cdot 2^i$, every $i$ with $4 \cdot 2^i \le A$ has $\gamma_i \ge 8\ln n$. So $i_1 \ge \lfloor \log_2 A \rfloor - 2 \ge \log_2 A - 3$. For $n \ge 2^{13}$ we have $\sqrt{n} \ge 8\ln n$: at $n = 2^{13}$ the two sides are $90.5$ and $72.1$, and $\sqrt{n}/\ln n$ increases for $n \ge e^2$. So $n/(8\ln n) \ge \sqrt{n}$, $A \ge \frac{1}{2}\log_2 n$ and $\log_2 A \ge \log_2\log_2 n - 1$. Hence $i_1 \ge \log_2\log_2 n - 4$, and the maximum load is at least $\log_2\log_2 n - 4$ with probability at least $1 - \log_2\log_2 n/n^2$.
:::

::: solution exr:bins-lean
Mathlib has the lemma `Real.one_sub_div_pow_le_exp_neg`, which says $(1 - t/n)^n \le e^{-t}$ for a natural number $n$ and a real $t \le n$. With $t = 1$ it gives the claim.

```lean
import Mathlib.Tactic

theorem one_sub_inv_pow_le (n : ℕ) (hn : 1 ≤ n) :
    (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-1) := by
  have h : (1 : ℝ) ≤ n := by exact_mod_cast hn
  exact Real.one_sub_div_pow_le_exp_neg h
```

A proof from $x + 1 \le e^x$ follows the solution of @exr:bins-one-minus-x. It uses `Real.add_one_le_exp` for the bound $1 - x \le e^{-x}$, `pow_le_pow_left₀` to raise both sides to the power $n$, and `Real.exp_nat_mul` for $(e^{-1/n})^n = e^{-1}$.

```lean
theorem one_sub_inv_pow_le' (n : ℕ) (hn : 1 ≤ n) :
    (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-1) := by
  have h : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have key : ∀ x : ℝ, 1 - x ≤ Real.exp (-x) := fun x => by
    have := Real.add_one_le_exp (-x)
    linarith
  have h0 : 0 ≤ 1 - 1 / (n : ℝ) := by
    rw [sub_nonneg, div_le_one (by linarith)]
    exact h
  calc (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-(1 / (n : ℝ))) ^ n :=
        pow_le_pow_left₀ h0 (key _) n
    _ = Real.exp (-1) := by
        rw [← Real.exp_nat_mul]
        congr 1
        field_simp
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
