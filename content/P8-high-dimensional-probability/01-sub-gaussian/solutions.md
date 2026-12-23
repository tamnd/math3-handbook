---
title: Solutions
---

## Check yourself

::: answer chk:sgv-opening
1. $e^{-2 \cdot 50^2/1000} = e^{-5} \approx 6.7 \cdot 10^{-3}$. The exact value is smaller by a factor of about 8.
2. Its proof uses only the variance of the sum, and this is the same for uncorrelated and for independent tosses. For uncorrelated variables a tail of the order $1/t^2$ is possible, so no better bound can follow.
3. Only for $\lambda = 0$. For $\lambda \ne 0$ the function $e^{\lambda x}|x|^{-4}$ is not integrable at infinity on one side. So no such bound holds.
:::

::: answer chk:sgv-psi2
1. Here $K = 1/\sqrt{5}$. So $\lVert X \rVert_{\psi_2} \le \sqrt{3/5} \approx 0.77$, and $\mathbb{E}[X^4] \le (K\sqrt{4})^4 = \frac{16}{25}$, by the constant for $p \ge 2$ in the proof.
2. For $|\lambda|K \le 1$ the term $\lambda\,\mathbb{E}[X]$ is $\lambda$ and does not vanish. For $\lambda > 0$ it is of the first order, and $K^2\lambda^2$ is of the second.
3. Yes: if $|Y| \le M$, then $|XY| \le M|X|$, so $\lVert XY \rVert_{\psi_2} \le M\lVert X \rVert_{\psi_2}$. The variable $g^3$ is not sub-Gaussian, since $\mathbb{P}(|g^3| \ge t) = \mathbb{P}(|g| \ge t^{1/3})$ falls only like $e^{-t^{2/3}/2}$.
:::

::: answer chk:sgv-examples
1. For $X$ the equation is $\frac{1}{2} + \frac{1}{2}e^{1/s^2} = 2$, so the norm is $1/\sqrt{\log 3} \approx 0.954$. The variable $X - \frac{1}{2}$ is half of a random sign, with the norm $\frac{1}{2\sqrt{\log 2}} \approx 0.601$.
2. Write $X = 3 + 2g$. The norm is at most $3/\sqrt{\log 2} + 2\sqrt{8/3} \approx 6.87$.
3. $\exp(X^2/s^2)$ decreases in $s$ for each value of $X$. The limit is 1 by dominated convergence (@thm:mct-dominated), with the bound $\exp(X^2/K^2)$ for $s \ge K = \lVert X \rVert_{\psi_2}$.
:::

::: answer chk:sgv-sums
1. The sum is Gaussian with variance $n$, so its norm is $\sqrt{8n/3}$. The bound is $\sqrt{\frac{16}{3} \cdot n \cdot \frac{8}{3}}$. It is too large by the factor $\frac{4}{\sqrt{3}} \approx 2.3$.
2. The mean of the product $\prod_i e^{\lambda X_i}$ is the product of the means. For $X_1 = X_2 = \varepsilon$ the square of the norm of the sum is $4\lVert \varepsilon \rVert_{\psi_2}^2$, and the sum of the squares is $2\lVert \varepsilon \rVert_{\psi_2}^2$.
3. $\mathbb{E}|S| \ge (4K)^{-2}|a| = \frac{\log 2}{16}|a| \approx 0.043\,|a|$. The best constant is $0.707$.
:::

::: answer chk:sgv-psi1
1. $X/\mu$ has the exponential law with mean 1, so $\lVert X \rVert_{\psi_1} = 2\mu$. By @lem:sgv-product $\lVert \sqrt{X} \rVert_{\psi_2} = \sqrt{2\mu}$.
2. In $\tau^k \le \tau^2$ for $k \ge 2$, which needs $\tau \le 1$. For the exponential law the moment generating function is infinite for large $\lambda$, so a restriction is necessary.
3. $\lVert gh \rVert_{\psi_1} \le \frac{8}{3}$, so $\mathbb{P}(|gh| \ge t) \le 2e^{-3t/8}$.
:::

::: answer chk:sgv-bernstein
1. $V = 16n$ and $M = 4$, so the change is at $t = 2V/M = 8n$. For $t > 8n$ the term $\frac{t}{2M} = \frac{t}{8}$ is the smaller one.
2. $|a| = 1$ and $\max_i|a_i| = \frac{1}{\sqrt{n}}$. The two terms are equal at $t = 2K\sqrt{n}$, so the bound is Gaussian up to this $t$.
3. Hoeffding gives $e^{-2 \cdot 50^2/(4 \cdot 10^4)} = e^{-1/8} \approx 0.88$. For Bernstein $\sigma^2 = 100$ and $M = 1$, and the bound is $e^{-2500/(2 \cdot 116.7)} \approx 2.2 \cdot 10^{-5}$.
:::

::: answer chk:sgv-bennett
1. $e^{-h(4)} = e^{4 - 5\log 5} \approx 0.017$. The lower bound of the proposition is $0.0029$.
2. $h(u) = \frac{u^2}{2} + O(u^3)$, so $\mu\,h(\frac{t}{\mu}) \approx \frac{t^2}{2\mu}$.
3. $d \ge 6 \cdot 100 \cdot \log 10^6 \approx 8290$.
:::

::: answer chk:sgv-maxima
1. The bound is $2\sqrt{2\log 500} \approx 7.05$. The covariances are not needed.
2. The bound is $N^{1/4}$, which is 10 for $N = 10^4$.
3. $\log N^2 = 2\log N$, so the bound grows only by the factor $\sqrt{2}$.
:::

::: answer chk:sgv-computing
1. The difference has an absolute rounding error of about $10^{-16}$. Relative to $10^{-10}$ only about 6 digits are correct, and a tail below $10^{-16}$ would be lost.
2. By @eq:sgv-three-points with $q = \frac{1}{3}$ and $a = 1$ the norm is $1/\sqrt{\log\frac{5}{2}} \approx 1.045$.
3. The interval has a length of at most 2, and $2 \cdot 2^{-k} \le \frac{1}{2} \cdot 10^{-6}$ holds for $k \ge 22$.
:::

## Exercises

::: solution exr:sgv-constant
$e^{a^2/s^2} \le 2$ holds for $s \ge |a|/\sqrt{\log 2}$, so $\lVert X \rVert_{\psi_2} = |a|/\sqrt{\log 2} \approx 1.20\,|a|$. In the same way $\lVert X \rVert_{\psi_1} = |a|/\log 2 \approx 1.44\,|a|$. All $L^p$ norms are $|a|$. The centred variable is 0, with the norm 0. So a norm can be large only because the mean is large.
:::

::: solution exr:sgv-sixes
The mean is 100, the variance is $600 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{250}{3}$, and $t = 40$.

Chebyshev: $\frac{250}{3 \cdot 1600} \approx 0.052$. It uses the variance only.

Hoeffding: $e^{-2 \cdot 1600/600} = e^{-16/3} \approx 4.8 \cdot 10^{-3}$. It uses independence and the interval $[0, 1]$.

Bernstein: the centred indicators have $|X_i| \le \frac{5}{6}$. The bound is $\exp(-\frac{1600}{2(83.3 + 11.1)}) = e^{-8.47} \approx 2.1 \cdot 10^{-4}$. It uses independence, the bound for the values and the variance. It is better than Hoeffding's bound, because the variance $\frac{5}{36}$ of one indicator is smaller than $\frac{1}{4}$.
:::

::: solution exr:sgv-which
$X$ is sub-Gaussian, so it is also sub-exponential. $X^2$ is sub-exponential with the norm $\frac{8}{3}$ (@lem:sgv-product). It is not sub-Gaussian, because its moment generating function is infinite for $\lambda \ge \frac{1}{2}$, and (4) would give a finite one for $X^2 - 1$. The variable $e^X$ is neither. Its moments are $\mathbb{E}[e^{pX}] = e^{p^2/2}$, so $\lVert e^X \rVert_{L^p} = e^{p/2}$, which is not bounded by a multiple of $p$.
:::

::: solution exr:sgv-best-lambda
The parabola has its minimum at $\lambda_0 = \frac{t}{2V}$. If $\lambda_0 \le \frac{1}{M}$, that is, $t \le \frac{2V}{M}$, the minimum is $-\frac{t^2}{4V}$. If $\lambda_0 > \frac{1}{M}$, the function decreases on the whole interval, and the minimum is $\frac{V}{M^2} - \frac{t}{M}$. This is the tangent of the parabola $-\frac{t^2}{4V}$ at $t = \frac{2V}{M}$. The ratio of the exact exponent to $-\frac{t}{2M}$ is $2 - \frac{2V}{Mt}$. It is 1 at $t = \frac{2V}{M}$ and tends to 2, so the simpler exponent loses at most a factor of 2.
:::

::: solution exr:sgv-tails-moments
By Tonelli's theorem $\mathbb{E}|X|^p = \int_0^\infty pt^{p-1}\,\mathbb{P}(|X| \ge t)\,dt$. With the hypothesis and the substitution $t = K\sqrt{v}$,
$$ \mathbb{E}|X|^p \le 2\int_0^\infty pt^{p-1}e^{-t^2/K^2}\,dt = 2K^p\,\frac{p}{2}\int_0^\infty v^{p/2 - 1}e^{-v}\,dv = 2\,\Gamma\Big(\frac{p}{2} + 1\Big)K^p . $$
We need $\Gamma(x + 1) \le x^x$ for $x \ge 1$. For $1 \le x \le 2$ and $v > 0$ the convexity of $y \mapsto v^y$ gives $v^{x - 1} \le (2 - x) + (x - 1)v$. Multiply by $e^{-v}$ and integrate: $\Gamma(x) \le (2 - x) + (x - 1) = 1$. So $\Gamma(x + 1) = x\,\Gamma(x) \le x \le x^x$. If the claim holds for some $x \ge 1$, then $\Gamma(x + 2) = (x + 1)\Gamma(x + 1) \le (x + 1)x^x \le (x + 1)^{x + 1}$, so it holds for $x + 1$.

For $p \ge 2$ let $x = \frac{p}{2}$. Then $\mathbb{E}|X|^p \le 2(\frac{p}{2})^{p/2}K^p = 2^{1 - p/2}\,p^{p/2}K^p \le (K\sqrt{p})^p$. For $1 \le p < 2$ we use $\lVert X \rVert_{L^p} \le \lVert X \rVert_{L^2} \le K\sqrt{2} \le K\sqrt{2p}$.
:::

::: solution exr:sgv-uniform
With $z = s^{-2}$ the terms of the exponential series are nonnegative, so $\mathbb{E}[e^{zX^2}] = \sum_{k \ge 0} \frac{z^k}{k!}\int_0^1 x^{2k}\,dx = \sum_{k \ge 0} \frac{z^k}{k!\,(2k + 1)}$. The term $k = 0$ is 1, and the sum must be 2. The terms with $k \le 6$ are
$$ \frac{z}{3} + \frac{z^2}{10} + \frac{z^3}{42} + \frac{z^4}{216} + \frac{z^5}{1320} + \frac{z^6}{9360} . $$
At $z = 1.67$ this is $0.9946$, and the full sum is less than $0.9953$, since the next term is less than $0.0005$ and the terms after it fall by a factor of more than 4. At $z = 1.68$ the six terms give $1.0046$. So $1.67 < z < 1.68$ and $0.771 < z^{-1/2} < 0.774$, which gives $\lVert X \rVert_{\psi_2} \approx 0.77$. The program gives $0.7727$. The bound for all variables with $|X| \le 1$ is $1/\sqrt{\log 2} \approx 1.20$, and a random sign attains it.
:::

::: solution exr:sgv-psi1-proof
(3) gives (1). Markov's inequality gives $\mathbb{P}(|X| \ge t) \le e^{-t/K}\,\mathbb{E}\,e^{|X|/K} \le 2e^{-t/K}$.

(1) gives (2). As in @exr:sgv-tails-moments, $\mathbb{E}|X|^p \le 2\int_0^\infty pt^{p-1}e^{-t/K}\,dt = 2\,\Gamma(p + 1)K^p \le 2(Kp)^p$. So $\lVert X \rVert_{L^p} \le 2^{1/p}Kp \le 2Kp$.

(2) gives (3). Let $s = 2eK$. With $k! \ge (k/e)^k$ we get $\mathbb{E}\,e^{|X|/s} \le 1 + \sum_{k \ge 1} (\frac{e}{k})^k(\frac{Kk}{s})^k = 1 + \sum_{k \ge 1} 2^{-k} = 2$.

(1) gives (3). For $s > K$ Tonelli's theorem gives
$$ \mathbb{E}\,e^{|X|/s} = 1 + \int_0^\infty \frac{1}{s}\,e^{u/s}\,\mathbb{P}(|X| \ge u)\,du \le 1 + \frac{2}{s}\int_0^\infty e^{-u(1/K - 1/s)}\,du = 1 + \frac{2K}{s - K} , $$
and this is 2 for $s = 3K$.

(4) gives the mean 0. Since $e^{|X|/K} \le e^{X/K} + e^{-X/K}$, the variable $X$ is integrable. From $1 + \lambda\,\mathbb{E}[X] \le e^{K^2\lambda^2}$ for $|\lambda| \le \frac{1}{K}$ we get $\mathbb{E}[X] = 0$ as in the proof of @thm:sgv-equivalence.

(4) gives (1). Chernoff's bound with $\lambda = \frac{1}{K}$ for $X$ and $-X$ gives $\mathbb{P}(|X| \ge t) \le 2e^{1 - t/K}$. If $t \ge \frac{5}{3}K$, then $1 - \frac{t}{K} \le -\frac{2t}{5K}$, which is (1) with $\frac{5}{2}K$. If $t < \frac{5}{3}K$, then $2e^{-2t/(5K)} > 2e^{-2/3} > 1$, and (1) is trivial.
:::

::: solution exr:sgv-poisson-lower
For $\lambda \ge 0$ we have $\mathbb{E}[e^{-\lambda(X - \mu)}] = \exp(\mu(e^{-\lambda} - 1 + \lambda)) \le e^{\mu\lambda^2/2}$, because $e^{-\lambda} \le 1 - \lambda + \frac{\lambda^2}{2}$ for $\lambda \ge 0$. Chernoff's bound for $\mu - X$ with $\lambda = \frac{t}{\mu}$ gives $\mathbb{P}(\mu - X \ge t) \le e^{\mu\lambda^2/2 - \lambda t} = e^{-t^2/(2\mu)}$. For $\mu = 100$ and $t = 40$ the bound is $e^{-8} \approx 3.4 \cdot 10^{-4}$, about 30 times the exact value. For the upper tail the inequality $e^\lambda \le 1 + \lambda + \frac{\lambda^2}{2}$ is false.
:::

::: solution exr:sgv-nonnegative
For $x \ge 0$ we have $e^{-x} \le 1 - x + \frac{x^2}{2}$. So for $\lambda \ge 0$
$$ \mathbb{E}[e^{-\lambda X_i}] \le 1 - \lambda\,\mathbb{E}[X_i] + \frac{\lambda^2}{2}\,\mathbb{E}[X_i^2] \le \exp\Big(-\lambda\,\mathbb{E}[X_i] + \frac{\lambda^2}{2}\,\mathbb{E}[X_i^2]\Big) . $$
Let $B = \sum_i \mathbb{E}[X_i^2]$. By independence and Chernoff's bound for $-\sum_i X_i$, the probability is at most $e^{\lambda^2B/2 - \lambda t}$. The choice $\lambda = t/B$ gives $e^{-t^2/(2B)}$.

The variables are bounded from below by 0, so the lower tail cannot be long. For the upper tail nothing is assumed except two moments. A variable with the density $3x^{-4}$ on $[1, \infty)$ has a finite second moment and $\mathbb{P}(X \ge t) = t^{-3}$.
:::

::: solution exr:sgv-median-of-means
1. The mean of one block has the mean $\mu$ and the variance $\frac{\sigma^2}{m}$. By Chebyshev's inequality it is bad, that is, farther than $2\sigma/\sqrt{m}$ from $\mu$, with a probability $q \le \frac{1}{4}$. If $\hat\mu > \mu + 2\sigma/\sqrt{m}$, then at least half of the block means are larger than $\mu + 2\sigma/\sqrt{m}$, and all of these are bad. The same holds on the other side. So the number $Z$ of bad blocks is at least $\frac{k}{2}$. The blocks are independent, so $Z$ is a sum of $k$ independent indicators with a mean of at most $\frac{k}{4}$. Hoeffding's inequality (@thm:hoeffding) with $t = \frac{k}{4}$ gives $\mathbb{P}(Z \ge \frac{k}{2}) \le e^{-2(k/4)^2/k} = e^{-k/8}$.
2. Now $e^{-k/8} \le \delta$, and $m = \frac{n}{k}$ gives $2\sigma/\sqrt{m} = 2\sigma\sqrt{k/n}$. This is of the order $\sigma\sqrt{\log(1/\delta)/n}$, as for a Gaussian mean. For the ordinary mean Chebyshev's inequality gives the error $\sigma/\sqrt{n\delta}$. For $\delta = 10^{-6}$ the factor is $2\sqrt{111} \approx 21$ in the first case and 1000 in the second.
:::

::: solution exr:sgv-gaussian-max
Let $L = \sqrt{2\log N}$, $Z_N = \max_{i \le N} g_i$ and $0 < \varepsilon < 1$. By @prop:sgv-maximum $\mathbb{E}[Z_N] \le L$. For the lower bound let $u = (1 - \varepsilon)L$. The density of $g$ decreases on $[u, u + 1]$, so $\mathbb{P}(g \ge u) \ge \frac{1}{\sqrt{2\pi}}e^{-(u + 1)^2/2}$. Since $N = e^{L^2/2}$,
$$ N\,\mathbb{P}(g \ge u) \ge \frac{1}{\sqrt{2\pi}}\exp\Big(\frac{L^2}{2}\big(1 - (1 - \varepsilon)^2\big) - (1 - \varepsilon)L - \frac{1}{2}\Big) \to \infty . $$
By independence $\mathbb{P}(Z_N < u) = (1 - \mathbb{P}(g \ge u))^N \le e^{-N\,\mathbb{P}(g \ge u)} \to 0$. On the event $Z_N < u$ we use $Z_N \ge g_1 \ge -|g_1|$. So
$$ \mathbb{E}[Z_N] \ge u\,\mathbb{P}(Z_N \ge u) - \mathbb{E}|g_1| . $$
Divide by $L$. The lower limit of $\mathbb{E}[Z_N]/L$ is at least $1 - \varepsilon$, and this holds for each $\varepsilon$.
:::

::: solution exr:sgv-khinchin-l1
1. Expand $S^4$. The mean of $\varepsilon_i\varepsilon_j\varepsilon_k\varepsilon_l$ is 0 unless the indices are equal in pairs. All four are equal for the terms $a_i^4$, and there are three ways to form two different pairs. So $\mathbb{E}[S^4] = \sum_i a_i^4 + 3\sum_{i \ne j} a_i^2a_j^2 = 3|a|^4 - 2\sum_i a_i^4 \le 3|a|^4$. Hölder's inequality with the exponents $\frac{3}{2}$ and 3 for $S^2 = |S|^{2/3}\,|S|^{4/3}$ gives $|a|^2 \le (\mathbb{E}|S|)^{2/3}(\mathbb{E}[S^4])^{1/3} \le (\mathbb{E}|S|)^{2/3}\,3^{1/3}|a|^{4/3}$. So $\mathbb{E}|S| \ge |a|/\sqrt{3}$.
2. Let $n = 1$ and $a_1 = 1$. Let $X$ take the values $\pm\delta^{-1/2}$ with probability $\frac{\delta}{2}$ each, and 0 otherwise. Then $\mathbb{E}[X^2] = 1$ and $\mathbb{E}|X| = \sqrt{\delta}$. By @eq:sgv-three-points the norm is $K_\delta = \big(\delta\log(1 + \frac{1}{\delta})\big)^{-1/2}$, which tends to infinity as $\delta \to 0$. So $c(K_\delta) \le \sqrt{\delta} \to 0$. The function $c$ decreases, because a larger $K$ allows more variables, so $c(K) \to 0$. Moreover $c(K_\delta) \le \sqrt{\delta} = K_\delta^{-1}\big(\log(1 + \frac{1}{\delta})\big)^{-1/2}$, which is less than $\frac{1}{K_\delta}$ for small $\delta$. The theorem gives $c(K) \ge \frac{1}{16K^2}$.
:::

::: solution exr:sgv-boosting
1. Let $S$ be the number of right answers. The majority is wrong if $S \le \frac{N}{2}$, that is, if $S$ is below its mean by at least $\delta N$. Hoeffding's inequality gives $e^{-2(\delta N)^2/N} = e^{-2\delta^2N}$. This is at most $\varepsilon$ for $N \ge \frac{1}{2\delta^2}\log\frac{1}{\varepsilon}$. For $\delta = 0.1$ and $\varepsilon = 10^{-6}$ that is $N = 691$. The exact error is then $5.4 \cdot 10^{-8}$.
2. Let $N = 2m + 1$, and let $f(x)$ be the probability that the majority is right if one answer is right with probability $x$. Then $f(x) = \sum_{k > m} \binom{N}{k}x^k(1 - x)^{N - k}$. In the derivative all terms except one cancel in pairs, and $f'(x) = N\binom{2m}{m}\big(x(1 - x)\big)^m \le N\binom{2m}{m}4^{-m}$. Let $w_m = \binom{2m}{m}4^{-m} = \prod_{k=1}^m \frac{2k - 1}{2k}$. Then
$$ (2m + 1)\,w_m^2 = \prod_{k=1}^m \frac{(2k - 1)(2k + 1)}{(2k)^2} \le 1 , $$
so $f'(x) \le N/\sqrt{N} = \sqrt{N}$. By symmetry $f(\frac{1}{2}) = \frac{1}{2}$, and the mean value theorem gives $f(\frac{1}{2} + \delta) \le \frac{1}{2} + \delta\sqrt{N}$. To be right with probability $\frac{3}{4}$, the majority needs $N \ge \frac{1}{16\delta^2}$.
:::

::: solution exr:sgv-sparse-degrees
1. Let $\pi_n = \mathbb{P}(D_1 = k)$. The law of $D_1$ is $\operatorname{Bin}(n - 1, p)$ with mean $\mu$, so
$$ \pi_n = \binom{n - 1}{k}p^k(1 - p)^{n - 1 - k} \to \pi = \frac{\mu^k}{k!}\,e^{-\mu} > 0 . $$
Let $A$ be the event that 1 and 2 are connected. Given $A$ or its complement, the other edges at 1 and at 2 are different edges, so the two numbers of other edges are independent, each with the law $\operatorname{Bin}(n - 2, p)$. Let $\alpha_n$ and $\beta_n$ be the probabilities of $k$ and of $k - 1$ under this law. Then
$$ \mathbb{P}(D_1 = D_2 = k) = (1 - p)\,\alpha_n^2 + p\,\beta_n^2 \to \pi^2 , $$
because $p \to 0$ and $\alpha_n \to \pi$ as above. So $\mathbb{E}[Y] = n\pi_n$ and $\mathbb{E}[Y^2] = n\pi_n + n(n - 1)\,\mathbb{P}(D_1 = D_2 = k)$. Chebyshev's inequality gives
$$ \mathbb{P}(Y = 0) \le \frac{\operatorname{Var}(Y)}{\mathbb{E}[Y]^2} \le \frac{1}{n\pi_n} + \frac{\mathbb{P}(D_1 = D_2 = k)}{\pi_n^2} - 1 \to 0 . $$
2. If $D_1 \ge k$, then some set of $k$ possible edges at the vertex 1 is present. So for $k \ge 1$ the union bound gives $\mathbb{P}(D_1 \ge k) \le \binom{n - 1}{k}p^k \le \frac{\mu^k}{k!} \le \big(\frac{e\mu}{k}\big)^k$, and the probability that some degree is at least $k$ is at most $n\big(\frac{e\mu}{k}\big)^k$. Let $k$ be the least integer above $2\log n/\log\log n$. Then $\log k = (1 + o(1))\log\log n$, so $k\log\frac{k}{e\mu} \ge (2 - o(1))\log n$. The bound is at most $n^{-1 + o(1)}$.
:::

::: solution exr:sgv-kearns-saul
Let $\ell = \log\frac{1 - p}{p} \ne 0$. Then $1 - 2p = \tanh\frac{\ell}{2}$, so $c = c(p) = \frac{1}{4\ell}\tanh\frac{\ell}{2} > 0$. Write $s = \lambda - \ell$. Since $1 - p + pe^\lambda = (1 - p)(1 + e^s)$, with $1 + e^s = 2e^{s/2}\cosh\frac{s}{2}$ and $1 - p = \frac{e^{\ell/2}}{2\cosh(\ell/2)}$, we get
$$ \log\mathbb{E}[e^{\lambda(\xi - p)}] = -\lambda p + \frac{\ell}{2} + \frac{s}{2} + \log\frac{\cosh(s/2)}{\cosh(\ell/2)} = \frac{\lambda}{2}\tanh\frac{\ell}{2} + \log\frac{\cosh(s/2)}{\cosh(\ell/2)} . $$
By the choice of $c$ we have $\frac{\lambda}{2}\tanh\frac{\ell}{2} = 2c\ell\lambda$, and $c\lambda^2 - 2c\ell\lambda = cs^2 - c\ell^2$. So the claim says $G(s) \ge G(\ell)$ for the even function $G(s) = cs^2 - \log\cosh\frac{s}{2}$. For $s > 0$
$$ G'(s) = \frac{s}{2}\Big(4c - \frac{\tanh(s/2)}{s}\Big) . $$
The function $\tanh$ is concave on $[0, \infty)$ with $\tanh 0 = 0$, so $\frac{\tanh(s/2)}{s}$ decreases strictly. It equals $4c$ at $s = |\ell|$. So $G$ decreases on $[0, |\ell|]$ and increases after it, and its minimum is $G(|\ell|) = G(\ell)$. At $s = \ell$, that is, $\lambda = 2\ell$, there is equality, so no smaller constant will do.

For $S$ with the law $\operatorname{Bin}(n, p)$ the usual choice of $\lambda$ gives $\mathbb{P}(S - np \ge t) \le \exp(-\frac{t^2}{4c(p)n})$. For $p = 0.01$ we have $c = 0.0533$, so the exponent of Hoeffding is multiplied by $\frac{0.125}{0.0533} \approx 2.3$. The variance would allow much more: $\frac{1}{2}p(1 - p) \approx 0.005$. But the bound must hold for all $\lambda$, and for large $\lambda$ the rare value 1 decides.
:::

::: solution exr:sgv-best-constant
The products $w_A$ for $A \subseteq \{1, \ldots, n\}$ are orthonormal: $\mathbb{E}[w_Aw_B] = 1$ if $A = B$ and 0 otherwise. There are $2^n$ of them, so they are a basis of the space of functions on $\{-1, 1\}^n$. Write $f = \sum_A \hat f(A)\,w_A$. If $i \in A$, then $w_A(\varepsilon^{(i)}) = -w_A(\varepsilon)$, and otherwise the two are equal. So $Lw_A = |A|\,w_A$, where $|A|$ is the number of elements, and
$$ \mathbb{E}[f\,Lf] = \sum_A |A|\,\hat f(A)^2 . $$
The function $f(\varepsilon) = |\sum_i a_i\varepsilon_i|$ is even, so $\hat f(A) = 0$ if $|A|$ is odd. For the other $A \ne \emptyset$ we have $|A| \ge 2$. Since $\hat f(\emptyset) = \mathbb{E}[f]$,
$$ \mathbb{E}[f\,Lf] \ge 2\sum_{A \ne \emptyset} \hat f(A)^2 = 2\big(\mathbb{E}[f^2] - \mathbb{E}[f]^2\big) . $$
Now we bound $Lf$ from above. With $S = \sum_i a_i\varepsilon_i$ the triangle inequality gives
$$ \sum_{i=1}^n f(\varepsilon^{(i)}) = \sum_{i=1}^n |S - 2a_i\varepsilon_i| \ge |nS - 2S| \ge (n - 2)f(\varepsilon) , $$
so $Lf \le \frac{1}{2}(nf - (n - 2)f) = f$. Since $f \ge 0$, this gives $\mathbb{E}[f\,Lf] \le \mathbb{E}[f^2]$. Together $\mathbb{E}[f^2] \ge 2\,\mathbb{E}[f^2] - 2\,\mathbb{E}[f]^2$, that is, $\mathbb{E}[f]^2 \ge \frac{1}{2}\,\mathbb{E}[f^2] = \frac{1}{2}|a|^2$.

For $a = (1, 1)$ we have $\mathbb{E}|\varepsilon_1 + \varepsilon_2| = 1$ and $|a| = \sqrt{2}$, so there is equality. The proof works without change for vectors $a_i$ in a normed space, and it then gives $\mathbb{E}[\lVert S \rVert^2] \le 2(\mathbb{E}\lVert S \rVert)^2$. Rafał Latała and Krzysztof Oleszkiewicz found it in 1994.
:::

::: solution exr:sgv-ratio
The functions `LogBinomialTail` and `Bennett` with $v = np(1 - p)$, $m = 1 - p$ and $t = k - np$ give:

| $p$ | $z$ | $n = 100$ | $n = 1000$ | $n = 10000$ | $\frac{1}{z\sqrt{2\pi}}$ |
| --- | --- | --- | --- | --- | --- |
| $0.5$ | $2$ | $0.186$ | $0.172$ | $0.170$ | $0.199$ |
| $0.5$ | $4$ | $0.048$ | $0.075$ | $0.089$ | $0.100$ |
| $0.1$ | $2$ | $0.216$ | $0.184$ | $0.173$ | $0.199$ |
| $0.1$ | $4$ | $0.119$ | $0.103$ | $0.097$ | $0.100$ |
| $0.01$ | $2$ | $0.294$ | $0.203$ | $0.184$ | $0.199$ |
| $0.01$ | $4$ | $0.205$ | $0.137$ | $0.110$ | $0.100$ |

For large $n$ both numbers are close to those of a Gaussian variable. There Bennett's bound is near $e^{-z^2/2}$, and the exact tail is near $\mathbb{P}(g \ge z) \approx \frac{1}{z\sqrt{2\pi}}e^{-z^2/2}$, a little below it. So the bound loses a factor of the order $z$, and the exponent is right. For $p = 0.5$, $z = 4$ and $n = 100$ the ratio is smaller, because the exponent itself loses: a fair coin has a lighter tail than a Poisson variable with the same variance. For $p = 0.01$ the law is close to a Poisson law, the exponent is nearly exact, and only the factor in front is lost.
:::

::: solution exr:sgv-lean-sign
The integral over a sum of two measures is the sum of the integrals if the function is integrable for both. For a multiple of a point mass it is the value times the factor.

```lean
@@LEAN@@
```
:::
