---
title: Solutions
---

## Check yourself

::: answer chk:ldev-rare
1. $I(0.7) = 0.7 \log 1.4 + 0.3 \log 0.6 = 0.082283$. With $k = 70$, @eq:ldev-coin-bounds gives $e^{-8.2283}/101 = 2.6435 \times 10^{-6} \le \mathbb{P}(S_{100} \ge 70) \le e^{-8.2283} = 2.6699 \times 10^{-4}$. The exact value is $3.9251 \times 10^{-5}$.
2. $n - S_n$ has the same law as $S_n$, so $\mathbb{P}(S_n \le 0.4n) = \mathbb{P}(S_n \ge 0.6n)$, and the limit is $-I(0.6) = -0.020136$. In general $I(1 - x) = I(x)$.
3. $e^{-0.020136 n} < 10^{-6}$ needs $n > \log(10^6)/0.020136 = 686.1$, so $n \ge 687$.
:::

::: answer chk:ldev-legendre
1. $\Lambda(\theta) = \log \cosh \theta$, and $\Lambda'(\theta) = \tanh \theta = x$ gives $\theta = \frac12 \log\frac{1 + x}{1 - x}$ for $\lvert x \rvert < 1$. Then $\cosh \theta = 1/\sqrt{1 - x^2}$, and $I(x) = \theta x - \Lambda(\theta) = \frac x2 \log\frac{1 + x}{1 - x} + \frac12 \log(1 - x^2)$, which is the formula. At $x = 1$, $\theta - \log\cosh\theta = \log 2 - \log(1 + e^{-2\theta})$ increases to $\log 2$ as $\theta \to \infty$, so $I(1) = \log 2$, which is the value of the formula. By symmetry $I(-1) = \log 2$. For $\lvert x \rvert > 1$, $I(x) = \infty$.
2. $\Lambda_Y(\theta) = b\theta + \Lambda_X(a\theta)$. Put $s = a\theta$: $I_Y(y) = \sup_s \big( s\frac{y - b}{a} - \Lambda_X(s) \big) = I_X\big(\frac{y - b}{a}\big)$.
3. No. For the Bernoulli law with $0 < p < 1$, $I(x)$ is finite on $[0, 1]$, with $I(1) = -\log p$, and $I(x) = \infty$ for $x > 1$. So $I$ jumps at $1$. It is lower semicontinuous, as every supremum of continuous functions is.
:::

::: answer chk:ldev-upper
1. $N$ has the law of $S_{100}$ for Poisson variables with the mean $1$. The rate is $I(2) = 2\log 2 - 1 = 0.386294$, so $\mathbb{P}(N \ge 200) \le e^{-38.6294} = 1.6728 \times 10^{-17}$. The exact value is $9.3432 \times 10^{-19}$.
2. The mean is $m = 3.5$. The proof uses $x_+ = 5$, the least point of $F$ above $m$, and $x_- = 2$, the largest point of $F$ below $m$.
3. For $x < m$ and $\theta \ge 0$, Jensen's inequality gives $\Lambda(\theta) \ge \theta m$, so $\theta x - \Lambda(\theta) \le \theta(x - m) \le 0$. The Chernoff bound with $\theta \ge 0$ then gives only $\mathbb{P}(S_n \ge nx) \le 1$. Nothing better is possible, since $\mathbb{P}(S_n \ge nx) \to 1$ by the weak law.
:::

::: answer chk:ldev-tilting
1. $\mu_\theta$ has the density $e^{\theta y} e^{-y} (1 - \theta)$ on $y > 0$, for $\theta < 1$. This is $\operatorname{Exp}(1 - \theta)$, with the mean $1/(1 - \theta)$. The mean $2$ needs $\theta = \frac12$, and the tilted law is $\operatorname{Exp}(\frac12)$.
2. $\mu_\theta$ has the density proportional to $e^{\theta y}$ with respect to $\mu$. Tilting it by $t$ multiplies the density by $e^{ty}$, which gives a density proportional to $e^{(\theta + t)y}$. Both are laws, so the constants agree, and the result is $\mu_{\theta + t}$.
3. $W = e^{-\theta S_n + n\Lambda(\theta)} = e^{-n(0.6\theta - \Lambda(\theta))} = e^{-nI(0.6)}$, since $\theta = \log 1.5$ attains the supremum. For $n = 100$ this is $e^{-2.0136} = 0.13351$.
:::

::: answer chk:ldev-cramer
1. $x = 1$ is the end point $s$. Part 2 gives $\frac1n \log \mathbb{P}(S_n \ge n) \to -I(1) = -\log 2$. Indeed $\mathbb{P}(S_n \ge n) = \mathbb{P}(S_n = n) = 2^{-n}$ exactly.
2. $S_n$ is $N(0, n)$, so $\mathbb{P}(S_n \ge nx) = 1 - \Phi(x\sqrt{n})$. For $z > 0$, $\frac{z}{1 + z^2} \varphi(z) \le 1 - \Phi(z) \le \frac{\varphi(z)}{z}$, with $\varphi(z) = e^{-z^2/2}/\sqrt{2\pi}$. With $z = x\sqrt{n}$, the logs of both bounds are $-nx^2/2 + O(\log n)$. So the limit is $-x^2/2 = -I(x)$.
3. At $x = s$, $g'(\theta) = s - \Lambda'(\theta) > 0$ for every $\theta$, since $\Lambda'(\theta)$ is the mean of $\mu_\theta$, which is less than $s$ unless $X_1 = s$ almost surely. So $g$ has no maximum point, and there is no tilted law with the mean $s$. Step 5 treats this case.
:::

::: answer chk:ldev-sanov
1. $H(\mu \mid \nu) = 0.5 \log\frac{0.5}{0.4} + 0.5 \log\frac{0.5}{0.6} = 0.020411$, a little larger than $H(\nu \mid \mu) = 0.020136$. Relative entropy is not symmetric.
2. $\binom{6}{2} = 15$. The five types with $\nu_1 = 0$ are $(0, \frac j4, \frac{4 - j}4)$ for $j = 0, \ldots, 4$.
3. The law $(\frac{2}{15}, \ldots, \frac{2}{15}, \frac13)$. The faces $1$ to $5$ play the same role, so they should get the same mass, and $\nu_6$ should be as small as $\Gamma$ allows. @exr:ldev-sixes proves this, with the value $0.082287$.
:::

::: answer chk:ldev-uses
1. $e^{-nI(x)}/p - 1 = 3.694$, so the bound is $\sqrt{3.694/10^6} = 0.0019$.
2. $\mathbb{E}[e^{RY_1}] = e^R$, so @eq:ldev-lundberg reads $e^R - 1 = 2R$. Bisection gives $R = 1.256$.
3. $\Lambda$ is convex, with $\Lambda'(0) = \mathbb{E}_0[X_1] = -H(\mu_0 \mid \mu_1)$ and $\Lambda'(1) = \mathbb{E}_1[X_1] = H(\mu_1 \mid \mu_0)$, where $\mathbb{E}_1$ is the expectation under $\mu_1$. The tangents at $0$ and $1$ lie below $\Lambda$, so for $0 \le t \le 1$, $\Lambda(t) \ge -tH(\mu_0 \mid \mu_1) \ge -H(\mu_0 \mid \mu_1)$ and $\Lambda(t) \ge -(1 - t) H(\mu_1 \mid \mu_0) \ge -H(\mu_1 \mid \mu_0)$. So $C = -\min \Lambda$ is at most both.
:::

## Exercises

::: solution exr:ldev-coin-rate
1. $I(0.05) = 0.05 \log\frac{0.05}{0.1} + 0.95 \log\frac{0.95}{0.9} = 0.016707$.
2. $0.05 \le m = 0.1$, so $\mathbb{P}(S_{100} \le 5) \le e^{-1.6707} = 0.18812$. The bound is about $3.3$ times the exact value $0.057577$. The polynomial factor that the bound drops is large for $n = 100$.
:::

::: solution exr:ldev-chernoff-100
1. $\operatorname{Var} S_{100} = 25$, so Chebyshev's inequality gives $\mathbb{P}(S_{100} \ge 60) \le \mathbb{P}(\lvert S_{100} - 50 \rvert \ge 10) \le 25/100 = 0.25$. The Chernoff bound is $e^{-100 I(0.6)} = e^{-2.0136} = 0.13351$. Hoeffding's inequality gives $e^{-2 \cdot 100 \cdot 0.1^2} = e^{-2} = 0.13534$. The exact value is $0.028444$, about $4.7$ times smaller than the Chernoff bound.
2. By @eq:ldev-hoeffding-rate with $a = 0$ and $b = 1$, $I(x) \ge 2(x - \frac12)^2$. So $e^{-nI(x)} \le e^{-2n(x - 1/2)^2}$.
:::

::: solution exr:ldev-poisson-cgf
1. $N$ has the law of $S_{20}$ for Poisson variables with the mean $1$, and $\{N \le 10\} = \{S_{20} \le 0.5 \cdot 20\}$. The rate is $I(0.5) = 0.5 \log 0.5 - 0.5 + 1 = 0.153426$. Part 2 of @thm:ldev-upper gives $\mathbb{P}(N \le 10) \le e^{-3.0685} = 0.04649$.
2. The bound is $4.3$ times the exact value $0.010812$.
:::

::: solution exr:ldev-exponential-rate
1. $\mathbb{E}[e^{\theta X}] = \int_0^\infty e^{(\theta - 1)y} \, dy = 1/(1 - \theta)$ for $\theta < 1$, and it is $\infty$ for $\theta \ge 1$. So $\Lambda(\theta) = -\log(1 - \theta)$ on $D_\Lambda = (-\infty, 1)$. For $x > 0$, $\Lambda'(\theta) = 1/(1 - \theta) = x$ gives $\theta = 1 - 1/x$, and $I(x) = x - 1 - \log x$. For $x \le 0$, $I(x) = \infty$.
2. $0$ is inside $D_\Lambda$ and $2 \ge m = 1$, so part 1 of @thm:ldev-upper gives $\mathbb{P}(S_n \ge 2n) \le e^{-nI(2)}$, with $I(2) = 1 - \log 2 = 0.306853$.
3. The arrival $n$ comes after the time $2n$ exactly when at most $n - 1$ arrivals fall in $[0, 2n]$. So $\mathbb{P}(S_n \ge 2n) = \mathbb{P}(N \le n - 1)$ for $N$ Poisson with the mean $2n$. For $n = 10$ this is $0.0049954$ against the bound $0.04649$. For $n = 100$ it is $1.8439 \times 10^{-15}$ against $4.7158 \times 10^{-14}$. The bound for $n = 10$ is the same number as in @exr:ldev-poisson-cgf, since $10 I_{\mathrm{Exp}}(2) = 10(1 - \log 2) = 20 I_{\mathrm{Poisson}}(0.5)$. The two events differ only in whether $N \le 9$ or $N \le 10$.
:::

::: solution exr:ldev-poisson-tilt
1. $\mu_\theta(\{k\}) = e^{\theta k} e^{-\lambda} \frac{\lambda^k}{k!} e^{-\lambda(e^\theta - 1)} = e^{-\lambda e^\theta} \frac{(\lambda e^\theta)^k}{k!}$.
2. By part 1 of @prop:ldev-tilted-mean, $\Lambda'(\theta)$ is the mean of $\mu_\theta$, which is $\lambda e^\theta$. For $x > 0$, $\lambda e^\theta = x$ gives $\theta = \log(x/\lambda)$. Then $I(x) = \theta x - \Lambda(\theta) = x \log(x/\lambda) - (x - \lambda)$.
3. $\mu_\theta(\{1\}) = pe^\theta / (1 - p + pe^\theta)$ and $\mu_\theta(\{0\}) = (1 - p)/(1 - p + pe^\theta)$.
:::

::: solution exr:ldev-rate-zero
1. $\mathbb{E}[X] = c \sum_k k^{-2} = c \pi^2 / 6 = 1.3684$. For $\theta > 0$, the terms $c e^{\theta k} / k^3$ tend to $\infty$, so their sum is $\infty$.
2. Only $\theta \le 0$ count in @eq:ldev-rate. For them, Jensen's inequality gives $\Lambda(\theta) \ge \theta m$, so $\theta x - \Lambda(\theta) \le \theta(x - m) \le 0$ when $x \ge m$. The value at $\theta = 0$ is $0$. So $I(x) = 0$.
3. All $X_i \ge 1 > 0$, so $S_n \ge X_1$, and $\mathbb{P}(S_n \ge nx) \ge \mathbb{P}(X_1 = \lceil nx \rceil) = c / \lceil nx \rceil^3$. This decreases only like a power of $n$, so $\frac1n \log \mathbb{P}(S_n \ge nx) \to 0$ for each $x$. No bound $e^{-na}$ with $a > 0$ can hold. The theorem needs $0$ in the interior of $D_\Lambda$, and here $D_\Lambda = (-\infty, 0]$. One large term is the cheapest way to a large sum.
:::

::: solution exr:ldev-type-count
1. $\binom{10 + 5}{5} = \binom{15}{5} = 3003$.
2. $\mathbb{P}(L_{10} = \nu) = \binom{10}{6} 2^{-10} = 0.20508$. With $H(\nu \mid \mu) = I(0.6) = 0.020136$, the bounds are $e^{-0.20136}/121 = 0.006757$ and $e^{-0.20136} = 0.81762$.
3. A type is fixed by its first $k - 1$ counts, each in $\{0, \ldots, n\}$, so there are at most $(n + 1)^{k - 1}$ types. In the proof of part 3 of @prop:ldev-types-count, $\mathbb{P}^\nu(L_n = \nu)$ is the largest of at most $(n + 1)^{k - 1}$ numbers with the sum $1$. So it is at least $(n + 1)^{-(k - 1)}$, and the lower bound improves to the same power.
:::

::: solution exr:ldev-sixes
1. Split the sum in $H(\nu \mid \mu)$ into the face $6$ and the rest. With $\nu_a = (1 - s)\nu'_a$ and $\mu_a = \frac56 \cdot \frac15$,
$$ \sum_{a \le 5} \nu_a \log\frac{\nu_a}{1/6} = (1 - s) \sum_{a \le 5} \nu'_a \Big( \log\frac{\nu'_a}{1/5} + \log\frac{6(1 - s)}{5} \Big) , $$
which is the claim.
2. By part 1 of @prop:ldev-gibbs, the last term is at least $0$, with equality when $\nu' = \mu'$. So $\inf_\Gamma H = \inf_{s \ge 1/3} J(s)$ with $J(s) = s\log(6s) + (1 - s)\log\frac{6(1 - s)}{5}$. $J$ is the Bernoulli rate with $p = \frac16$, which increases on $[\frac16, 1]$, so the infimum is $J(\frac13) = \frac13 \log 2 + \frac23 \log 0.8 = 0.082287$. On the interior $\{\nu_6 > \frac13\}$ the infimum is the same, since $J$ is continuous. So the two bounds of @thm:ldev-sanov agree.
3. The number of sixes is a sum of $n$ Bernoulli variables with $p = \frac16$, so Cramér's theorem gives the same limit $-J(\frac13)$. This is @thm:ldev-contraction with $f(a) = \mathbf{1}\{a = 6\}$ in place of $a$.
:::

::: solution exr:ldev-hoeffding-weak
1. $I(0.2) = 0.2 \log 2 + 0.8 \log\frac89 = 0.044403$, and $2(0.1)^2 = 0.02$.
2. Cramér's bound is $e^{-4.4403} = 0.011792$, and Hoeffding's bound is $e^{-2} = 0.13534$. The exact value is $0.0019786$. Cramér's bound is smaller than Hoeffding's by the factor $11.5$.
3. $I(p) = I'(p) = 0$ and $I''(p) = 1/\Lambda''(\theta_p) = 1/(p(1 - p))$, by the curvature formula of @sec:ldev-legendre. So $I(x) = (x - p)^2 / (2p(1 - p)) + O((x - p)^3)$, and the ratio tends to $1/(4p(1 - p))$. This is $2.78$ for $p = 0.1$ and $1$ only for $p = \frac12$. Hoeffding's bound uses only the range $[0, 1]$, so it must hold for the largest variance $\frac14$ in that range.
:::

::: solution exr:ldev-geometric
1. $\mathbb{E}[e^{\theta X}] = \sum_k (e^\theta/2)^k = \frac{e^\theta/2}{1 - e^\theta/2}$ for $e^\theta < 2$, and $\infty$ otherwise. So $\Lambda(\theta) = \theta - \log(2 - e^\theta)$ on $D_\Lambda = (-\infty, \log 2)$.
2. The tilted law is geometric with $\mathbb{P}_\theta(X = k) = (1 - q)^{k-1} q$, where $1 - q = e^\theta/2$, and its mean is $1/q$. The mean $4$ needs $q = \frac14$, so $e^\theta = \frac32$. Then $\Lambda(\theta) = \log\frac32 - \log\frac12 = \log 3$, and $I(4) = 4 \log\frac32 - \log 3 = \log\frac{27}{16} = 0.523248$.
3. $T_n > 4n$ means that the first $4n$ tosses contain fewer than $n$ heads. The coin rate gives $4 I_{\mathrm{coin}}(\frac14) = 4\big(\frac14 \log\frac12 + \frac34 \log\frac32\big) = \log\frac{27}{16}$, the same number. By @thm:ldev-cramer for the coin, $\frac1n \log \mathbb{P}(T_n > 4n) \to -4 I_{\mathrm{coin}}(\frac14)$. The geometric law has $D_\Lambda \ne \mathbb{R}$, but @thm:ldev-upper still gives $\mathbb{P}(T_n > 4n) \le e^{-nI(4)}$. So $I(4) \le 4 I_{\mathrm{coin}}(\frac14)$. The reverse inequality comes from the lower bound of @thm:ldev-cramer. Its Step 4 uses only the tilted law at $\theta = \log\frac32$, which lies inside $D_\Lambda$, so it works for the geometric law near $x = 4$. As in part 2 of the theorem, applied to small windows above $4$, it gives $\liminf_n \frac1n \log \mathbb{P}(T_n > 4n) \ge -I(4)$. The threshold $n - 1$ instead of $n$ changes nothing: $\mathbb{P}(S_{4n} = n) = \frac{3n + 1}{n} \mathbb{P}(S_{4n} = n - 1)$, so the two tails differ by a factor of at most $5$. Both numbers are the exponent of the same probabilities, so they must agree, and the Chernoff bound for $T_n$ has the exact exponent. For $n = 10$ the exact value is $3.3977 \times 10^{-4}$, and the bound $e^{-10 I(4)}$ is $0.0053403$.
:::

::: solution exr:ldev-cycles
1. By independence, $\mathbb{E}[e^{\theta K_n}] = \prod_{j \le n} \big(1 + (e^\theta - 1)/j\big) \le \prod_j \exp\big((e^\theta - 1)/j\big)$, since $1 + u \le e^u$.
2. By Markov's inequality, for $\theta \ge 0$, $\mathbb{P}(K_n \ge aH_n) \le \exp\big(-\theta a H_n + (e^\theta - 1)H_n\big)$. The choice $\theta = \log a \ge 0$ gives the claim. The exponent $a \log a - a + 1$ is the rate of the Poisson law with the mean $1$, so $K_n$ deviates at most like a Poisson variable with the mean $H_n$.
3. $H_{1000} = 7.48547$, and $2H_{1000} = 14.97$, so the event is $K_{1000} \ge 15$. The bound is $e^{-7.48547 \cdot 0.386294} = 0.055488$, about $12$ times the exact value $0.0046183$. For $n = 100$ the bound is $0.13481$ and $\mathbb{P}(K_{100} \ge 11) = 0.0059137$. The rate is correct on the scale $H_n$, but $H_n$ grows so slowly that the polynomial factors dominate.
:::

::: solution exr:ldev-window
1. Let $A$ be the window. As in Step 4, $\mathbb{P}(A) \ge e^{-nI(x) - n\lvert\theta\rvert\delta} \, \mathbb{P}_\theta(A)$. Under $\mathbb{P}_\theta$, $S_n$ has the mean $nx$ and the variance $n\Lambda''(\theta)$, so Chebyshev's inequality gives $\mathbb{P}_\theta(A^c) \le n\Lambda''(\theta)/(n\delta)^2$.
2. $\theta = \log 1.5 = 0.405465$ and $\Lambda''(\theta) = 0.6 \cdot 0.4 = 0.24$. The bound is $e^{-100(0.020136 + 0.020273)} (1 - 0.96) = 0.00070328$, against the exact $\mathbb{P}(56 \le S_{100} \le 64) = 0.13387$.
3. The left part of the window, near $S_n = 0.55n$, is far more likely than the part near $0.6n$, since $I(0.55) = 0.005008$ is much smaller than $I(0.6)$. The bound looks only at the centre $0.6n$ and pays the factor $e^{-n\lvert\theta\rvert\delta}$ for the width. For $n = 1000$ the bound is $2.55 \times 10^{-18}$ and the exact value is $6.96 \times 10^{-4}$. In the proof of @thm:ldev-cramer this does not matter, because $\delta \to 0$.
:::

::: solution exr:ldev-gibbs-die
1. $H(\nu \mid \mu) = \sum_a \nu_a \log \nu_a + \sum_a \nu_a \log 6 = -h(\nu) + \log 6$.
2. Maximizing $h$ is minimizing $H(\cdot \mid \mu)$. By @thm:ldev-contraction with $x = 4$, the minimum among the laws with the mean $4$ is attained only at the tilted law $\mu_\theta$ with $\theta = 0.174629$, and its value is $0.043253$. So the largest entropy is $\log 6 - 0.043253 = 1.748506$.
3. With $\mu$ uniform on $A$, $h(\nu) = \log\lvert A \rvert - H(\nu \mid \mu)$. Let $\Lambda(\beta) = \log \sum_a \mu_a e^{\beta f(a)}$. As in Step 4 of the proof of @thm:ldev-cramer, applied to the law of $f$ under $\mu$, there is a $\beta$ with $\Lambda'(\beta) = c$. Then @eq:ldev-gibbs gives $H(\nu \mid \mu) = \beta c - \Lambda(\beta) + H(\nu \mid \mu_\beta)$ for each $\nu$ with $\sum_a \nu_a f(a) = c$. This is smallest, and $h$ largest, only for $\nu = \mu_\beta$, whose masses are proportional to $e^{\beta f(a)}$. In statistical physics, $\mu_\beta$ is the Gibbs law with the inverse temperature $\beta$.
:::

::: solution exr:ldev-sanov-empty-interior
1. $L_n$ takes only rational values, and $1/\sqrt2$ is irrational, so $\mathbb{P}(L_n \in \Gamma_1) = 0$, and $\frac1n \log \mathbb{P}(L_n \in \Gamma_1) = -\infty$. The infimum of $H$ over $\Gamma_1$ is $I(1/\sqrt2) = 0.088425$, which is finite. So the upper bound holds but is not reached. The lower bound $-\inf_{\Gamma_1^\circ} H = -\infty$ is sharp, since the interior is empty.
2. $\mathbb{P}(L_{2m} = (\frac12, \frac12)) = \binom{2m}{m} 4^{-m}$. This is the largest of $2m + 1$ binomial masses with the sum $1$, so it is between $1/(2m + 1)$ and $1$. Then $\frac1{2m} \log$ of it tends to $0$, which is $-H(\mu \mid \mu)$.
3. For a set with an empty interior, the limit can be $-\inf_\Gamma H$, as for $\Gamma_2$, or $-\infty$, as for $\Gamma_1$. Sanov's theorem does not decide between them, and it cannot, since it uses only the infimum.
:::

::: solution exr:ldev-cramer1938
Cramér asks that the moment generating function be finite near $0$, and that the law have a part with a density. His proof uses the tilted law, later called the conjugate distribution. His main theorem compares $\mathbb{P}(S_n > mn + x\sigma\sqrt n)$ with the normal tail $1 - \Phi(x)$ when $x \to \infty$ with $x = o(\sqrt n)$. The ratio is $\exp\big(\frac{x^3}{\sqrt n} \lambda(\frac{x}{\sqrt n})\big)\big(1 + O(\frac{x + 1}{\sqrt n})\big)$, with a power series $\lambda$ now named after him. So the normal approximation holds when $x^3/\sqrt n \to 0$ and fails when $x$ is of the order $n^{1/6}$ or more. For a deviation of the order $n$, the same method gives $\frac1n \log \mathbb{P}(S_n \ge na) \to -I(a)$, which is the limit of @thm:ldev-cramer. His proof tilts the law to the point $x$ and applies a refined central limit theorem to the tilted sum, as in Step 4.
:::

::: solution exr:ldev-sanov1957
Sanov works with the empirical distribution function of a sample of real numbers, and with sets of distribution functions. His rate is $\int \log\frac{dG}{dF} \, dG$, the relative entropy of @def:ldev-relative-entropy, and he proves that the probability of a set is $e^{-n \inf H + o(n)}$ for sets that are regular enough. The finite case is the core of the proof. The values of the empirical distribution function at finitely many points have a multinomial law, and the counting of @prop:ldev-types-count applies to them. A limit over finer and finer sets of points then gives the general rate.
:::

::: solution exr:ldev-tilted-sim
1. With $10^4$ runs, the Go program gives, for $n = 500$: $4.6189 \times 10^{-6}$ (relative error $0.093$), $4.5779 \times 10^{-6}$ ($0.022$), $5.0467 \times 10^{-6}$ ($0.084$) and $3.8146 \times 10^{-8}$ ($0.80$) for $q = 0.55, 0.6, 0.65, 0.7$. For $n = 1000$: $1.5342 \times 10^{-10}$ ($0.38$), $1.3758 \times 10^{-10}$ ($0.026$), $1.9693 \times 10^{-10}$ ($0.35$) and $8.0791 \times 10^{-20}$ ($0.58$).
2. $q = 0.6$ is best for both $n$, and the advantage grows with $n$. As the discussion after @prop:ldev-importance shows, the tilt $q = x$ is the only one for which the relative variance grows less than exponentially. With $q = 0.55$ the hits are those runs that reach $0.6n$, and their weights have a large spread. With $q = 0.65$ most runs hit, but the weight $W$ at $S_n = 0.6n$ is large, and those runs are rare.
3. With $q = 0.7$ and $n = 500$, a run lands near $S_n = 300$ with a probability of about $10^{-5}$. These runs carry almost all of the probability $p$, but none of them occurred in $10^4$ runs. The estimate uses only runs with $S_n$ near $350$, whose weights are tiny. The relative error is estimated from the same runs, so it misses the same rare runs and is far too small. A reported error is reliable only if the runs see the events that matter.
:::

::: solution exr:ldev-lean
The moment generating function of the sum is the power, by independence and the equal laws. Then the Chernoff bound of Mathlib finishes the proof:

```lean
open MeasureTheory ProbabilityTheory Real Finset

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : Measure Ω} [IsProbabilityMeasure μ]
    {X : ℕ → Ω → ℝ} (hmeas : ∀ i, Measurable (X i)) (hindep : iIndepFun X μ)
    (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) (n : ℕ) (x t : ℝ) (ht : 0 ≤ t)
    (hint : Integrable (fun ω ↦ exp (t * ∑ i ∈ range n, X i ω)) μ) :
    μ.real {ω | n * x ≤ ∑ i ∈ range n, X i ω} ≤ exp (-t * (n * x)) * mgf (X 0) μ t ^ n := by
  have hsum : mgf (∑ i ∈ range n, X i) μ t = mgf (X 0) μ t ^ n := by
    rw [hindep.mgf_sum hmeas, Finset.prod_congr rfl
      (fun i _ ↦ mgf_congr_of_identDistrib (X i) (X 0) (hident i) t), prod_const, card_range]
  have h := measure_ge_le_exp_mul_mgf (X := ∑ i ∈ range n, X i) (μ := μ) (n * x) ht
    (by simpa only [Finset.sum_apply] using hint)
  rw [hsum] at h
  simpa only [Finset.sum_apply] using h
```
:::
