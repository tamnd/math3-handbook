---
title: Solutions
---

## Check yourself

::: answer chk:slaw-random-series
1. $\operatorname{Var}(\varepsilon_k / k^a) = k^{-2a}$, and $\sum_k k^{-2a}$ is finite if and only if $2a > 1$, that is $a > \frac12$.
2. $\mathbb{E}[X_k] = 0$ and $\operatorname{Var}(X_k) = \mathbb{E}[X_k^2] = 2^{2k} \cdot 2^{-k} = 2^k$, so the variances add up to $\infty$. But $\sum_k \mathbb{P}(X_k \ne 0) = \sum_k 2^{-k} = 1 < \infty$, so by @thm:borel-cantelli-first only finitely many $X_k$ are not $0$, almost surely. The series converges almost surely, as @ex:slaw-rare-terms confirms.
3. A tail variable does not change when finitely many terms change. The sum $S$ changes by $2$ when $\varepsilon_1$ changes sign, so it is not a tail variable. The event that the series converges does not change when finitely many terms change. Also, by @thm:indep-kolmogorov-01 a tail variable is almost surely constant, and $S$ has the variance $\pi^2/6$.
:::

::: answer chk:slaw-maximal
1. The first two signs agree with the probability $\frac12$, and then $|S_2| = 2$. Otherwise $S_2 = 0$, and $|S_4| = 2$ if and only if the signs $3$ and $4$ agree, with the probability $\frac12$. So the probability is $\frac12 + \frac14 = \frac34$. Kolmogorov's bound is $4 / 2^2 = 1$.
2. Independence gives $\mathbb{E}[S_k \mathbf{1}_{A_k} (S_n - S_k)] = \mathbb{E}[S_k \mathbf{1}_{A_k}] \, \mathbb{E}[S_n - S_k]$, through @thm:indep-grouping. The mean $0$ makes the second factor $0$, and it gives $\mathbb{E}[S_n^2] = \operatorname{Var}(S_n)$ at the end.
3. Here $|X_k| \le c = 1$, $\lambda = 4$ and $\operatorname{Var}(S_{100}) = 100$, so the bound is $(4 + 1)^2 / 100 = \frac14$.
:::

::: answer chk:slaw-variance-series
1. The variances are $1/(n \log^2 n)$ and $1/(n \log n)$. The first sum is finite and the second is infinite, by the integral test, since $\int dx / (x \log^2 x) = -1/\log x$ and $\int dx / (x \log x) = \log \log x$. By @prop:slaw-rademacher the first series converges almost surely and the second diverges almost surely.
2. A bound on $\mathbb{P}(|S_n - S_m| > \varepsilon)$ controls each $n$ on its own. It gives the convergence in probability, not the convergence of almost every path: a path may leave the band at times that move to infinity. The maximal inequality controls all $k$ between $m$ and $n$ at once, and this gives the Cauchy property of the path.
3. Write $X_n = 1/n + Z_n$ with $Z_n = X_n - 1/n$. The $Z_n$ are independent, with the mean $0$ and $\sum_n \operatorname{Var}(Z_n) = \sum_n 1/n^2 < \infty$, so $\sum_n Z_n$ converges almost surely. Since $\sum_n 1/n = \infty$, the series $\sum_n X_n$ diverges to $\infty$ almost surely.
:::

::: answer chk:slaw-three-series
1. Take $c = 1$. (i) $\sum_n \mathbb{P}(X_n > 1) = \sum_n e^{-n^2} < \infty$. (ii) $0 \le \mathbb{E}[Y_n] \le \mathbb{E}[X_n] = 1/n^2$. (iii) $\operatorname{Var}(Y_n) \le \mathbb{E}[X_n^2] = 2/n^4$. All three converge, so $\sum_n X_n$ converges almost surely. Directly: the $X_n$ are nonnegative and $\mathbb{E}[\sum_n X_n] = \sum_n 1/n^2 < \infty$ by @prop:mct-series, so $\sum_n X_n < \infty$ almost surely.
2. $\mathbb{P}(|X_n| > 2) \le \mathbb{P}(|X_n| > 1)$, so the series (i) for $c = 2$ is at most the series (i) for $c = 1$.
3. Take $c = \frac12$. Then (i) is $\sum_n 1/n^2 < \infty$, and $Y_n = 0$, so (ii) and (iii) are $0$. The series converges almost surely. With the lemma: $\sum_n \mathbb{P}(X_n \ne 0) < \infty$, so by @thm:borel-cantelli-first only finitely many terms are not $0$.
:::

::: answer chk:slaw-kolmogorov
1. $\sum_n (-1)^n / n$ converges, so $\frac1n \sum_{k \le n} (-1)^k \to 0$. This is easy to see directly: the sum is $0$ or $-1$.
2. Yes. $\sum_n \operatorname{Var}(X_n) / n^2 = \sum_n n^{-3/2} < \infty$, so @thm:slaw-kolmogorov applies.
3. Step 2 still works with a fixed level $c$: the variances are at most $c^2$. Step 1 fails. Unless $|X_1| \le c$ almost surely, $\sum_n \mathbb{P}(|X_n| > c) = \infty$, so $X_n \ne Y_n$ infinitely often. The averages of $X_k - Y_k$ do not tend to $0$, and to find their limit one needs the strong law for the unbounded variables $X_k \mathbf{1}\{|X_k| > c\}$, which is what we want to prove. The level $n$ makes $\sum_n \mathbb{P}(|X_n| > n) \le \mathbb{E}[|X_1|]$ finite.
:::

::: answer chk:slaw-converse
1. $\mathbb{E}[X] = \sum_k 2^k \cdot 2^{-k} = \infty$, and $X \ge 0$, so $S_n / n \to \infty$ almost surely.
2. $\mathbb{E}[|X|] = \int_0^\infty \mathbb{P}(|X| > x) \, dx = 1 + \int_1^\infty dx / x = \infty$. By @thm:slaw-converse, $\limsup_n |S_n| / n = \infty$, so $S_n / n$ has no finite limit. It does not tend to $\infty$ or to $-\infty$ either. The event $\{S_n / n \to \infty\}$ does not change under a permutation of finitely many terms, so its probability is $0$ or $1$ by @thm:indep-hewitt-savage. By the symmetry it has the same probability as $\{S_n / n \to -\infty\}$, and the two events are disjoint. So both have the probability $0$.
3. The events $A_n = \{|X_n| > C n\}$ must be independent for @thm:borel-cantelli-second. The common law gives $\mathbb{P}(A_n) = \mathbb{P}(Y > n)$.
:::

::: answer chk:slaw-uses
1. The mean gap is $10$ minutes, and $1000$ hours are $60000$ minutes. By @prop:slaw-renewal about $60000 / 10 = 6000$ buses come.
2. The left limits are needed. With an atom at $0$, a grid point $x_j$ may be $0$, and the bound for $x$ a little below $x_j$ uses $F_n(x_j-)$. The values $F_n(x)$ for $x < 0$ near $0$ are not controlled by $F_n(0)$, which includes the atom.
3. $H = \frac12 \log_2 2 + \frac14 \log_2 4 + \frac14 \log_2 4 = \frac12 + \frac12 + \frac12 = 1.5$ bits per letter.
:::

## Exercises

::: solution exr:slaw-two-variances
1. The terms are independent with the mean $0$, so $\operatorname{Var}(S_n) = \sum_{k \le n} 1/k^2$ and $\operatorname{Var}(T_n) = \sum_{k \le n} 1/k$. For $n = 100$ these are $1.6350$ and $5.1874$.
2. $\operatorname{Var}(S_n) \to \pi^2/6 = 1.6449$, and $\operatorname{Var}(T_n) \to \infty$ like $\log n$. In @fig:slaw-opening the paths of panel (a) keep a bounded spread, and those of panel (b) spread out more and more.
:::

::: solution exr:slaw-maximal-five
1. For $\lambda = 2$: if the first two signs agree, $|S_2| = 2$. Otherwise $S_2 = 0$, and the path reaches $\pm 2$ by step $4$ if the signs $3$ and $4$ agree. If they differ, $S_4 = 0$ and $|S_5| = 1$. So the probability is $\frac12 + \frac14 = \frac34$. For $\lambda = 3$: since $S_k$ has the parity of $k$, the path reaches $\pm 3$ first at $k = 3$ or $k = 5$. At $k = 3$ this needs three equal signs, with the probability $\frac14$. Otherwise the path must be at $\pm 2$ at $k = 4$ and step outwards. The paths with $|S_4| = 2$ that have not reached $\pm 3$ are those with three equal signs among the four but not the first three, which are $6$ of the $16$ paths. Half of them step outwards, so the probability is $\frac14 + \frac{6}{16} \cdot \frac12 = \frac{7}{16} = 0.4375$.
2. The bound is $5/\lambda^2$: $\frac54$ for $\lambda = 2$, which says nothing, and $\frac59 = 0.556$ for $\lambda = 3$, against $0.4375$.
:::

::: solution exr:slaw-power-06
$\sum_n \operatorname{Var}(\varepsilon_n / n^{0.6}) = \sum_n n^{-1.2} < \infty$, so $\sum_n \varepsilon_n / n^{0.6}$ converges almost surely by @thm:slaw-variance-series. For $n^{0.4}$, $\sum_n n^{-0.8} = \infty$, so the series diverges almost surely by @prop:slaw-rademacher.
:::

::: solution exr:slaw-uniform-power
The series converges almost surely if and only if $a > \frac12$. Take $c = 1$. Then $|X_n| \le n^{-a} \le 1$, so $Y_n = X_n$ and (i) is $0$. The law is symmetric, so (ii) is $0$. For (iii), $\operatorname{Var}(X_n) = \frac13 n^{-2a}$, and $\sum_n n^{-2a}$ converges if and only if $a > \frac12$. By @thm:slaw-three-series the series converges almost surely for $a > \frac12$ and diverges almost surely for $a \le \frac12$.
:::

::: solution exr:slaw-biased-signs
1. $\mathbb{E}[X_n] = n^{-a} \big( \frac12 (1 + n^{-b}) - \frac12 (1 - n^{-b}) \big) = n^{-a-b}$, and $\operatorname{Var}(X_n) = n^{-2a} - n^{-2a-2b} = n^{-2a}(1 - n^{-2b})$.
2. Take $c = 1$. Since $|X_n| \le 1$, (i) is $0$ and $Y_n = X_n$. The series (ii) is $\sum_n n^{-a-b}$, which converges if and only if $a + b > 1$. For $n \ge 2$, $1 - 2^{-2b} \le 1 - n^{-2b} \le 1$, so (iii) converges if and only if $\sum_n n^{-2a}$ does, that is $a > \frac12$. By @thm:slaw-three-series the series converges almost surely if and only if both hold.
3. For $a = 0.6$ the series converges if and only if $b > 0.4$.
:::

::: solution exr:slaw-kronecker-weights
1. Take $b_n = n$, which increases to $\infty$, in @lem:slaw-kronecker.
2. Since $1/\log(n+1) \to 0$, the averages tend to $0$, as in the last step of the proof of @lem:slaw-kronecker. But $\sum_n 1/(n \log(n+1))$ diverges by the integral test, since $\int dx / (x \log x) = \log \log x$.
3. Take $x_1 = 1$ and $x_n = 0$ for $n \ge 2$. Then $\sum_n x_n / b_n = 1$ converges, and $\sum_{k \le n} x_k = 1$ for all $n$. The proof uses $b_n \to \infty$ to make the weight $b_K / b_n$ of the first $K$ terms small.
:::

::: solution exr:slaw-renewal-exponential
1. $N_t \ge n$ means that the $n$th replacement comes by the time $t$, that is $T_1 + \cdots + T_n \le t$. The sum has the gamma law of shape $n$, and integration by parts gives
$$ \mathbb{P}(T_1 + \cdots + T_n \le t) = 1 - \sum_{j < n} e^{-t} \frac{t^j}{j!} . $$
So $\mathbb{P}(N_t = n) = \mathbb{P}(N_t \ge n) - \mathbb{P}(N_t \ge n + 1) = e^{-t} t^n / n!$, the Poisson law with the mean $t$.
2. $\mathbb{E}[N_t / t] = 1$ and $\operatorname{Var}(N_t / t) = t / t^2 = 1/t$. The standard deviations are $0.1$, $0.032$, $0.01$ and $0.0032$ at $t = 10^2, \ldots, 10^5$. The deviations $0.2$, $0.054$, $0.019$ and $0.002$ of the simulation are of this size: about $2$, $1.7$, $1.9$ and $0.7$ standard deviations.
3. By @prop:slaw-infinite-mean, $S_n / n \to \infty$ almost surely. As in the proof of @prop:slaw-renewal, $S_{N_t} \le t$, so $t / N_t \ge S_{N_t} / N_t \to \infty$ when $N_t \to \infty$. If $N_t$ stays bounded, then $N_t / t \to 0$ at once.
:::

::: solution exr:slaw-not-necessary
1. $\mathbb{E}[X_n] = n^2 \cdot \frac{1}{2n^2} - n^2 \cdot \frac{1}{2n^2} = 0$, and $\operatorname{Var}(X_n) = n^4 \cdot \frac{1}{n^2} = n^2$. So $\sum_n \operatorname{Var}(X_n) / n^2 = \sum_n 1 = \infty$.
2. $\sum_n \mathbb{P}(X_n \ne 0) = \sum_n 1/n^2 < \infty$, so by @thm:borel-cantelli-first only finitely many $X_n$ are not $0$, almost surely. Then $S_n$ is constant for large $n$, and $S_n / n \to 0$.
:::

::: solution exr:slaw-cauchy-median
1. Let $F$ be the Cauchy distribution function. Its density is positive at $0$, so $F(\varepsilon) > \frac12$. By the strong law for the indicators, the fraction of the $X_k$, $k \le n$, with $X_k \le \varepsilon$ tends to $F(\varepsilon)$ almost surely, so it is more than $\frac12$ for large $n$. If $M_n > \varepsilon$, then at least half of the values are at least $M_n > \varepsilon$, and more than half are at most $\varepsilon$. These two sets are disjoint, which is impossible. So $M_n \le \varepsilon$ for large $n$.
2. In the same way $M_n \ge -\varepsilon$ for large $n$, since $F(-\varepsilon) < \frac12$. Take $\varepsilon = 1/j$ for $j = 1, 2, \ldots$. The proof used only that $F(-\varepsilon) < \frac12 < F(\varepsilon)$ for each $\varepsilon > 0$, which holds since the density is positive near $0$ and the law is symmetric.
:::

::: solution exr:slaw-st-petersburg
1. $\min(X, 2^m) = X$ when $X \le 2^m$ and $2^m$ otherwise. So
$$ \mathbb{E}[\min(X, 2^m)] = \sum_{k \le m} 2^k \cdot 2^{-k} + 2^m \, \mathbb{P}(X > 2^m) = m + 2^m \cdot 2^{-m} = m + 1 . $$
2. The proof of @prop:slaw-infinite-mean with $M = 2^m$ gives $\liminf_n S_n / n \ge \mathbb{E}[\min(X_1, 2^m)] = m + 1$ almost surely.
3. The net gain after $n$ games is $S_n - n f = n (S_n / n - f)$. Choose $m$ with $m + 1 > f + 1$. Then $S_n / n - f > 1$ for large $n$, so the net gain is at least $n$ for large $n$.
:::

::: solution exr:slaw-hajek-renyi
1. Let $\sigma_k^2 = \operatorname{Var}(X_k)$, so that $\mathbb{E}[S_k^2] = \sum_{i \le k} \sigma_i^2$. Let
$$ Z = \sum_{k=m}^{n-1} (c_k^2 - c_{k+1}^2) S_k^2 + c_n^2 S_n^2 \ge 0 . $$
The coefficient of $\sigma_i^2$ in $\mathbb{E}[Z]$ is $c_m^2$ for $i \le m$ and $c_i^2$ for $m < i \le n$, since the sums telescope. So $\mathbb{E}[Z]$ is the right side times $\lambda^2$. Let $\tau$ be the first $j \in \{m, \ldots, n\}$ with $c_j |S_j| \ge \lambda$, and $A_j = \{\tau = j\}$. As in the proof of @thm:slaw-maximal, $\mathbb{E}[S_k^2 \mathbf{1}_{A_j}] \ge \mathbb{E}[S_j^2 \mathbf{1}_{A_j}]$ for $k \ge j$. Since $c_k^2 - c_{k+1}^2 \ge 0$,
$$ \mathbb{E}[Z \mathbf{1}_{A_j}] \ge \Big( \sum_{k=j}^{n-1} (c_k^2 - c_{k+1}^2) + c_n^2 \Big) \mathbb{E}[S_j^2 \mathbf{1}_{A_j}] = c_j^2 \, \mathbb{E}[S_j^2 \mathbf{1}_{A_j}] \ge \lambda^2 \, \mathbb{P}(A_j) . $$
Add over $j$: $\mathbb{E}[Z] \ge \lambda^2 \, \mathbb{P}(\max_{m \le k \le n} c_k |S_k| \ge \lambda)$.
2. With $c_k = 1$ and $m = 1$ the right side is $\sum_{k \le n} \sigma_k^2 / \lambda^2 = \operatorname{Var}(S_n) / \lambda^2$.
3. Apply it to $X_k - \mathbb{E}[X_k]$ with $c_k = 1/k$, and let $n \to \infty$:
$$ \mathbb{P}\Big( \sup_{k \ge m} \frac{|S_k|}{k} \ge \lambda \Big) \le \frac{1}{\lambda^2} \Big( \frac{1}{m^2} \sum_{k \le m} \sigma_k^2 + \sum_{k > m} \frac{\sigma_k^2}{k^2} \Big) . $$
The second term tends to $0$ as $m \to \infty$. For the first, fix $K < m$. Then $\frac{1}{m^2} \sum_{k \le m} \sigma_k^2 \le \frac{1}{m^2} \sum_{k \le K} \sigma_k^2 + \sum_{k > K} \sigma_k^2 / k^2$, which is small for $K$ and then $m$ large. So the probability tends to $0$ as $m \to \infty$. The event $\{\limsup_k |S_k| / k > \lambda\}$ lies in each of these events, so it has the probability $0$, for each $\lambda > 0$.
:::

::: solution exr:slaw-levy-equivalence
1. Let $S$ be the limit in probability. Choose $m_0$ with $\mathbb{P}(|S_n - S| \ge \varepsilon/2) \le \varepsilon/2$ for all $n \ge m_0$. For $m, n \ge m_0$, $\mathbb{P}(|S_n - S_m| \ge \varepsilon) \le \mathbb{P}(|S_n - S| \ge \varepsilon/2) + \mathbb{P}(|S_m - S| \ge \varepsilon/2) \le \varepsilon$.
2. The terms $X_{m+1}, \ldots, X_n$ are independent and symmetric, with the partial sums $S_k - S_m$. By @prop:slaw-levy-inequality, $\mathbb{P}(\max_{m < k \le n} |S_k - S_m| \ge \varepsilon) \le 2 \, \mathbb{P}(|S_n - S_m| \ge \varepsilon) \le 2 \varepsilon$.
3. Let $n \to \infty$. The events increase, so $\mathbb{P}(\sup_{k > m} |S_k - S_m| \ge \varepsilon) \le 2 \varepsilon$. Let $W = \lim_m \sup_{k, l > m} |S_k - S_l|$. Since $|S_k - S_l| \le |S_k - S_m| + |S_l - S_m|$, we get $\mathbb{P}(W \ge 2\varepsilon) \le 2\varepsilon$ for each $\varepsilon > 0$. So $W = 0$ almost surely, the path is a Cauchy sequence, and $S_n$ converges almost surely.
:::

::: solution exr:slaw-marcinkiewicz
Let $b_n = n^{1/p}$ and $Y_n = X_n \mathbf{1}\{|X_n| \le b_n\}$.

Step 1. $\sum_n \mathbb{P}(|X_n| > b_n) = \sum_n \mathbb{P}(|X_1|^p > n) \le \mathbb{E}[|X_1|^p] < \infty$ by @prop:fub-tail-formula. So $X_n = Y_n$ for large $n$, and $\frac{1}{b_n} \sum_{k \le n} (X_k - Y_k) \to 0$ almost surely.

Step 2. For $y \ge 1$, $\sum_{n \ge y} n^{-2/p} \le C y^{1 - 2/p}$ with a constant $C$, since $2/p > 1$. This uses $p < 2$. So, with $y = \max(|X_1|^p, 1)$,
$$ \sum_n \frac{\operatorname{Var}(Y_n)}{b_n^2} \le \mathbb{E}\Big[ X_1^2 \sum_{n \ge y} n^{-2/p} \Big] \le C \, \mathbb{E}\big[ X_1^2 \, y^{1 - 2/p} \big] \le C \, \mathbb{E}[|X_1|^p] + C . $$
By @thm:slaw-variance-series, $\sum_n (Y_n - \mathbb{E}[Y_n]) / b_n$ converges almost surely.

Step 3. Since $\mathbb{E}[X_1] = 0$, $|\mathbb{E}[Y_n]| = |\mathbb{E}[X_1 \mathbf{1}\{|X_1| > b_n\}]| \le \mathbb{E}[|X_1| \mathbf{1}\{|X_1|^p > n\}]$. For $y > 0$, $\sum_{n < y} n^{-1/p} \le y^{1 - 1/p} / (1 - 1/p)$, since $1/p < 1$. This uses $p > 1$. So
$$ \sum_n \frac{|\mathbb{E}[Y_n]|}{b_n} \le \mathbb{E}\Big[ |X_1| \sum_{n < |X_1|^p} n^{-1/p} \Big] \le \frac{\mathbb{E}[|X_1|^p]}{1 - 1/p} < \infty . $$
So $\sum_n Y_n / b_n$ converges almost surely, and @lem:slaw-kronecker gives $\frac{1}{b_n} \sum_{k \le n} Y_k \to 0$. With Step 1, $S_n / n^{1/p} \to 0$ almost surely.
:::

::: solution exr:slaw-glivenko-free
1. Let $F^{-1}(u) = \inf\{x : F(x) \ge u\}$. Since $F$ is increasing and continuous from the right, $F^{-1}(u) \le x$ if and only if $u \le F(x)$. So $\mathbb{P}(X_k \le x) = \mathbb{P}(U_k \le F(x)) = F(x)$.
2. Let $G_n$ be the empirical distribution function of $U_1, \ldots, U_n$. By part 1, $F_n(x) = G_n(F(x))$, so $D_n = \sup_x |G_n(F(x)) - F(x)|$. Since $F$ is continuous, $F(\mathbb{R})$ contains $(0, 1)$. Almost surely no $U_k$ is $0$ or $1$, and then the supremum of $|G_n(u) - u|$ over $(0, 1)$ is the supremum over $[0, 1]$. So $D_n$ equals the distance for the uniform sample, almost surely, and its law does not depend on $F$.
3. For the uniform law, let $x \in [j/m, (j+1)/m]$. Since $G_n$ and $x$ increase,
$$ G_n(j/m) - j/m - 1/m \le G_n(x) - x \le G_n((j+1)/m) - (j+1)/m + 1/m . $$
So $D_n \le \max_{j \le m} |G_n(j/m) - j/m| + 1/m$, and the maximum over $m + 1$ fixed points tends to $0$ almost surely by the strong law. So $\limsup_n D_n \le 1/m$ for each $m$. By part 2 this proves the result for each continuous $F$.
:::

::: solution exr:slaw-kolmogorov-1928
The paper proves two inequalities for independent variables with the mean $0$ and finite variances: the upper bound of @thm:slaw-maximal, and a lower bound for bounded terms of the form of @lem:slaw-lower-maximal. With them it proves the three series theorem: the series converges almost surely if and only if the three series of @thm:slaw-three-series converge, and otherwise it diverges almost surely. The sufficiency is the same as here, through the result of Khinchin and Kolmogorov for series with summable variances [@khinchinkolmogorov1925].

This chapter proves the series theorem as @thm:slaw-three-series. For the necessity it first symmetrizes, with an independent copy, so that the series (ii) plays no role, and uses the lower maximal inequality to show that the series (iii) converges. The series (ii) then follows from @thm:slaw-variance-series.

For the note of 1930 [@kolmogorov1930], put $Z_n = (X_n - \mathbb{E}[X_n]) / n$. The $Z_n$ are independent and centred, with $\sum_n \operatorname{Var}(Z_n) = \sum_n \operatorname{Var}(X_n) / n^2 < \infty$. So $\sum_n Z_n$ converges almost surely, by the sufficiency half of the series theorem (@thm:slaw-variance-series). On each path where it converges, @lem:slaw-kronecker with $b_n = n$ gives $(S_n - \mathbb{E}[S_n]) / n \to 0$. This is @thm:slaw-kolmogorov.
:::

::: solution exr:slaw-khinchin-1924
The paper proves, for Bernoulli trials with the probability $p$ of success and the number $m_n$ of successes in $n$ trials, that $\limsup_n (m_n - np) / \sqrt{2 p (1 - p) n \log \log n} = 1$ almost surely. For fair signs, $S_n = 2 m_n - n$ with $p = \frac12$, and this is @prop:slaw-lil with $\sigma^2 = 1$.

For the upper half let $h(n) = \sqrt{2 n \log \log n}$, which increases for $n \ge 3$. First the tail bound: $\mathbb{E}[e^{t S_n}] = \cosh(t)^n \le e^{n t^2 / 2}$, since $\cosh t = \sum_j t^{2j}/(2j)! \le \sum_j t^{2j} / (2^j j!)$. Markov's inequality with $t = x/n$ gives $\mathbb{P}(S_n \ge x) \le e^{-x^2/(2n)}$.

Fix $\varepsilon > 0$ and $1 < \theta < (1 + \varepsilon)^2$, and let $n_k = \lfloor \theta^k \rfloor$. By @prop:slaw-levy-inequality,
$$ \mathbb{P}\Big( \max_{n \le n_{k+1}} S_n \ge (1 + \varepsilon) h(n_k) \Big) \le 2 \exp\Big( -\frac{(1 + \varepsilon)^2 n_k \log \log n_k}{n_{k+1}} \Big) . $$
Since $n_k / n_{k+1} \to 1/\theta$, the exponent is at least $\gamma \log \log n_k$ for large $k$, with $\gamma = (1 + \varepsilon)^2 / \theta' > 1$ for some $\theta' > \theta$ with $(1+\varepsilon)^2 > \theta'$. So the bound is at most $2 (\log n_k)^{-\gamma}$, which is of the order $k^{-\gamma}$ and summable. By @thm:borel-cantelli-first, for large $k$, $\max_{n \le n_{k+1}} S_n < (1 + \varepsilon) h(n_k)$. For $n_k \le n \le n_{k+1}$ this gives $S_n < (1 + \varepsilon) h(n_k) \le (1 + \varepsilon) h(n)$.
:::

::: solution exr:slaw-table-compute
1. The program prints, for the three series (i), (ii) and (iii):

| $b$ | $N$ | (i) | (ii) | (iii) |
| --- | --- | --- | --- | --- |
| $0.5$ | $10^3$ | $0.3220$ | $2.9906$ | $3.5838$ |
| $0.5$ | $10^6$ | $0.3225$ | $4.2404$ | $4.5241$ |
| $0.3$ | $10^3$ | $0.3220$ | $5.4560$ | $3.4937$ |
| $0.3$ | $10^6$ | $0.3225$ | $15.3845$ | $4.4328$ |

2. The value $n$ exceeds $c = 1$ only for $n \ge 2$, so (i) is $\sum_{n \ge 2} 1/(2n^2) = (\pi^2/6 - 1)/2 = 0.3225$. For $n \ge 2$, $\mathbb{E}[Y_n] = (1 - q_n) n^{-0.6} \cdot \frac12 n^{-b}$, of the order $\frac12 n^{-0.6-b}$. So (ii) converges for $b = 0.5$, with the tail beyond $N$ about $\int_N^\infty \frac12 x^{-1.1} \, dx = 5 N^{-0.1}$. This is $2.51$ at $N = 10^3$ and $1.26$ at $N = 10^6$, and both estimates give the limit $5.50$. For $b = 0.3$ the terms are of the order $\frac12 n^{-0.9}$ and (ii) diverges like $5 N^{0.1}$, which grows by $9.9$ from $N = 10^3$ to $N = 10^6$; the program shows $9.93$. The series (iii) has terms of the order $n^{-1.2}$ and converges for both $b$. So $\sum_n X_n$ converges almost surely for $b = 0.5$ and diverges almost surely for $b = 0.3$.
3. The paths at $n = 10, 10^2, \ldots, 10^6$:

| $b$ | seed | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $0.5$ | $14$ | $1.350$ | $0.962$ | $2.314$ | $2.812$ | $3.550$ | $3.709$ |
| $0.5$ | $15$ | $3.116$ | $2.717$ | $4.906$ | $5.563$ | $5.572$ | $5.637$ |
| $0.5$ | $16$ | $0.801$ | $1.617$ | $2.129$ | $2.320$ | $2.632$ | $2.904$ |
| $0.3$ | $14$ | $2.220$ | $3.276$ | $6.098$ | $8.693$ | $12.206$ | $16.185$ |
| $0.3$ | $15$ | $3.877$ | $4.384$ | $7.840$ | $10.443$ | $13.282$ | $17.095$ |
| $0.3$ | $16$ | $2.120$ | $3.735$ | $5.503$ | $7.738$ | $10.801$ | $14.881$ |

For $b = 0.5$ the steps shrink, and the remaining drift is the tail $1.26$ of (ii). For $b = 0.3$ the paths grow by about $4$ per factor $10$ near the end, and they track the series (ii), which is $15.38$ at $10^6$. The rare values $X_n = n$ appear only a few times, by @thm:borel-cantelli-first, and they shift a path but do not change its trend.
:::

::: solution exr:slaw-lean
```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} {m : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hint : Integrable (fun ω ↦ X 0 ω ^ 2) μ)
    (hindep : iIndepFun X μ) (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) :
    ∀ᵐ ω ∂μ, Tendsto (fun n : ℕ ↦ (n : ℝ)⁻¹ • ∑ i ∈ range n, X i ω ^ 2) atTop
      (𝓝 μ[fun ω ↦ X 0 ω ^ 2]) := by
  have hsq : iIndepFun (fun i ω ↦ X i ω ^ 2) μ :=
    hindep.comp (fun _ x ↦ x ^ 2) (fun _ ↦ measurable_id.pow_const 2)
  exact strong_law_ae (fun i ω ↦ X i ω ^ 2) hint
    (fun i j hij ↦ hsq.indepFun hij)
    (fun i ↦ (hident i).comp (measurable_id.pow_const 2))
```

The squares are the composition of the $X_i$ with the measurable map $x \mapsto x^2$. `iIndepFun.comp` keeps the mutual independence, and `iIndepFun.indepFun` gives the pairwise independence that `strong_law_ae` asks for. `IdentDistrib.comp` gives that each $X_i^2$ has the law of $X_0^2$. The strong law in Mathlib is Etemadi's form (@thm:fub-strong-law), which needs only pairwise independence.
:::
