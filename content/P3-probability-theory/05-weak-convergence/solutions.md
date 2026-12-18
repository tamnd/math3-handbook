---
title: Solutions
---

## Check yourself

::: answer chk:wconv-histograms
1. Yes. The normal distribution function $\Phi$ is continuous at $0$, so $\mathbb{P}(X_n \le 0) \to \Phi(0) = \frac12$. Also $\mathbb{P}(X_n < 0) = \mathbb{P}(X_n \le 0) - \mathbb{P}(X_n = 0)$, and the atom at $0$ has the mass of the central binomial term, about $0.7979/\sqrt{n}$. So $\mathbb{P}(X_n < 0) \to \frac12$ as well.
2. $\mu_n \Rightarrow \delta_0$, since $\int f \, d\mu_n$ is an average of $f$ over $[0, 1/n]$ and tends to $f(0)$ for continuous $f$. Here $\mu_n(\{0\}) = 0$ for each $n$, while $\delta_0(\{0\}) = 1$.
3. The convergence $F_n(x_i) \to F(x_i)$ is only known at the points of $D$. At a point of discontinuity of $F$ it can fail, as $\delta_{1/n}$ shows at $0$.
:::

::: answer chk:wconv-portmanteau
1. $F = \{0\}$. Each $\mu_s$ has a density, so $\mu_s(\{0\}) = 0$, while $\delta_0(\{0\}) = 1$.
2. The Poisson law gives a positive mass to each integer $k \ge 0$ and nothing elsewhere. So $(a, b]$ is a continuity set if and only if neither $a$ nor $b$ is an integer $k \ge 0$.
3. The functions $f_k$ of @eq:wconv-fk decrease to $\mathbf{1}_F$ only for closed $F$. For a point $x$ of $\overline{F} \setminus F$, $d(x, F) = 0$ and $f_k(x) = 1$ for each $k$, so the limit is $\mathbf{1}_{\overline{F}}$.
:::

::: answer chk:wconv-mapping
1. Yes. The function $h(x) = 1/x$, with any value at $0$, is continuous off $D_h = \{0\}$, and $\mathbb{P}(Z = 0) = 0$. So $1/X_n \Rightarrow 1/Z$.
2. No. The function $\lfloor x \rfloor$ is not continuous at the integers, and $X$ puts its whole mass on $0$ and $1$. The conclusion can fail: for $X_n = X - 1/n$, $\lfloor X_n \rfloor = X - 1$ for each $n$, which does not tend in law to $\lfloor X \rfloor = X$.
3. The function $h(x) = \max(x, 0)$ is continuous on $\mathbb{R}$, so @thm:wconv-mapping applies with $D_h = \emptyset$.
:::

::: answer chk:wconv-helly
1. $F_n(x) = (x + n)/(2n)$ for $|x| \le n$, so $F_n(x) \to \frac12$ for each $x$, and $G = \frac12$. Then $G(\infty) - G(-\infty) = 0$: the whole mass escapes, half of it to each side.
2. Along the even $n$, $\mu_n = \delta_n$ and $F_n(x) \to 0$ for each $x$. Along the odd $n$, $\mu_n = \delta_{-n}$ and $F_n(x) \to 1$. Both limits are defective, with all the mass lost to the right and to the left.
3. In Step 3, for the lower bound: a point $y < x$ with $G(y) > G(x) - \varepsilon$ exists because $G$ is continuous from the left at $x$. The upper bound uses only the right continuity, which holds everywhere.
:::

::: answer chk:wconv-prokhorov
1. Yes for $\lambda \le 5$: by Markov's inequality, $\mathbb{P}(N > a) \le \lambda / a \le 5/a$ for a Poisson variable $N$ with the mean $\lambda$. No for all $\lambda$: by Chebyshev's inequality, for $\lambda > a$, $\mathbb{P}(N \le a) \le \mathbb{P}(|N - \lambda| \ge \lambda - a) \le \lambda / (\lambda - a)^2$, which tends to $0$ as $\lambda \to \infty$. So no interval $[-a, a]$ holds most of the mass of all the laws.
2. By Chebyshev's inequality, $\mathbb{P}(|X_n| > a) \le \mathbb{E}[X_n^2]/a^2 \le C/a^2$ with $C = \sup_n \mathbb{E}[X_n^2]$, and this tends to $0$ as $a \to \infty$ uniformly in $n$.
3. The closed set form of the portmanteau theorem is used in the compact space $Q$, so the set $\iota(F \cap K_m)$ must be closed in $Q$. The image of a compact set is compact, hence closed. The image $\iota(F \cap S_0)$ is closed only in $\iota(S_0)$, which need not be closed in $Q$.
:::

::: answer chk:wconv-skorokhod
1. $F_n^{-1}(u) = 1/n$ and $F^{-1}(u) = 0$ for each $u \in (0, 1)$. So $X_n$ is the constant $1/n$ and $X$ is the constant $0$, and $X_n \to X$ everywhere.
2. $F_n^{-1}(u) = \lceil nu \rceil / n$, the smallest point $k/n$ with $k/n \ge u$. So $0 \le F_n^{-1}(u) - u < 1/n$ for each $u$.
3. No. Let $X_n = n$ with the probability $1/n$ and $X_n = 0$ otherwise, as in @ex:wconv-mean-abs. Then $\mathbb{E}|X_n| = 1$ for each $n$ and $X_n \Rightarrow 0$, but $\mathbb{E}[X_n] = 1$ does not tend to $0$. A bound on the first moments does not give uniform integrability.
:::

::: answer chk:wconv-slutsky
1. $X_n Y_n + Y_n \Rightarrow Z + 1$, the normal law $N(1, 1)$, by @thm:wconv-slutsky with $Y_n \to 1$.
2. The Kolmogorov distance is $1$, reached at each $x \in [0, 0.3)$. The Lévy distance is $0.3$, as computed after @def:wconv-levy-distance.
3. The law $\delta_c$ is concentrated at one point, and convergence in law to a constant implies convergence in probability by @thm:pexp-modes, part 6. With form (4) of @thm:wconv-portmanteau: $\liminf_n \mathbb{P}(|Y_n - c| < \varepsilon) \ge \delta_c((c - \varepsilon, c + \varepsilon)) = 1$.
:::

## Exercises

::: solution exr:wconv-uniform-grid
1. $F_n(x) = \lfloor nx \rfloor / n$ for $0 \le x \le 1$, with $F_n(x) = 0$ for $x < 0$ and $F_n(x) = 1$ for $x > 1$. Since $nx - 1 < \lfloor nx \rfloor \le nx$, we get $x - 1/n < F_n(x) \le x$.
2. The distribution function of $U$ is continuous, and $F_n(x) \to F(x)$ for each $x$, so $X_n \Rightarrow U$ by @prop:wconv-cdf. But $\mathbb{P}(X_n \in \mathbb{Q}) = 1$ and $\mathbb{P}(U \in \mathbb{Q}) = 0$. There is no contradiction: the closure of $\mathbb{Q}$ is $\mathbb{R}$ and its interior is empty, so $\partial \mathbb{Q} = \mathbb{R}$ has the mass $1$, and $\mathbb{Q}$ is not a continuity set of the uniform law.
:::

::: solution exr:wconv-dirac
Let $\delta_{x_n} \Rightarrow \delta_x$, and let $\varepsilon > 0$. The function $f(y) = \max(0, 1 - d(y, x)/\varepsilon)$ is bounded and continuous, with $f(x) = 1$ and $f(y) = 0$ when $d(y, x) \ge \varepsilon$. Then $f(x_n) = \int f \, d\delta_{x_n} \to \int f \, d\delta_x = 1$. So $f(x_n) > 0$ for all large $n$, which means $d(x_n, x) < \varepsilon$. Hence $x_n \to x$.
:::

::: solution exr:wconv-normal-tight
Write a law of the family as the law of $m + sZ$ with $Z$ standard normal. For $a > M$,
$$ \mathbb{P}(|m + sZ| > a) \le \mathbb{P}(s |Z| > a - M) \le \mathbb{P}\big(|Z| > (a - M)/s_0\big) . $$
Since $\mathbb{P}(|Z| > 2.5758) = 0.01$, the interval $[-a, a]$ with $a = M + 2.5758 \, s_0$ holds at least $0.99$ of each law. The family $N(0, s^2)$, $s > 0$, is not tight: for each $a$, $N(0, s^2)([-a, a]) = 2\Phi(a/s) - 1 \to 0$ as $s \to \infty$.
:::

::: solution exr:wconv-closed-open
1. Let $V$ be uniform on $(0, 1)$. Then $\mu_n$ is the law of $V/n$, and $\mathbb{E}[f(V/n)] \to f(0)$ for $f \in C_b(\mathbb{R})$ by dominated convergence (@thm:mct-dominated).
2. $F = \{0\}$ is closed, with $\mu_n(F) = 0 < 1 = \delta_0(F)$. $G = (0, 1)$ is open, with $\mu_n(G) = 1 > 0 = \delta_0(G)$ for each $n$.
3. The boundaries are $\{-1, 1\}$, $\{0, 1\}$, $\{0, 2\}$ and $\{1/2\}$. So $(-1, 1)$ and $\{1/2\}$ are continuity sets of $\delta_0$, and $[0, 1]$ and $(0, 2)$ are not. For $(-1, 1)$ and $\{1/2\}$ the masses converge, to $1$ and to $0$. For $[0, 1]$ they also converge, $1 \to 1$, although the set is not a continuity set. For $(0, 2)$ they do not: $\mu_n((0, 2)) = 1$ and $\delta_0((0, 2)) = 0$.
:::

::: solution exr:wconv-discontinuity-set
1. Let $x \in D_h$. There are $\varepsilon > 0$ and points $y_j \to x$ with $d'(h(y_j), h(x)) \ge \varepsilon$. Take $k$ with $1/k \le \varepsilon$. For each $\delta > 0$ the points $y = y_j$ for a large $j$ and $z = x$ show that $x \in A_k$. Conversely, let $h$ be continuous at $x$ and $k \ge 1$. Choose $\delta$ with $d'(h(y), h(x)) < 1/(2k)$ when $d(y, x) < \delta$. Then $d'(h(y), h(z)) < 1/k$ for all $y, z$ in the ball of the radius $\delta$ about $x$, so $x \notin A_k$.
2. Let $x \notin A_k$. There is $\delta > 0$ such that $d'(h(y), h(z)) < 1/k$ for all $y, z$ with $d(x, y) < \delta$ and $d(x, z) < \delta$. Let $d(x', x) < \delta/2$. The ball of the radius $\delta/2$ about $x'$ lies in the ball of the radius $\delta$ about $x$, so $x' \notin A_k$. The complement of $A_k$ is open. So $D_h$ is a countable union of closed sets, and it is a Borel set. The argument did not use any measurability of $h$.
:::

::: solution exr:wconv-shrinking-family
1. With $Z$ standard normal, $N(0, 1/n)([-a, a])^c$ has the mass $\mathbb{P}(|Z| > a\sqrt{n}) \le \mathbb{P}(|Z| > a)$, which tends to $0$ as $a \to \infty$ uniformly in $n$.
2. Let $\mu_j = N(0, 1/n_j)$ be a sequence of the family that converges weakly to a law $\nu$. If $n_j \to \infty$, then $\nu = \delta_0$, as in @ex:wconv-shrinking-normal. Otherwise some value $m$ appears as $n_j$ for infinitely many $j$, and along those $j$ the law is $N(0, 1/m)$, so $\nu = N(0, 1/m)$ by the uniqueness of the limit. So the limits are the laws of the family and $\delta_0$. The law $\delta_0$ is not in the family, since each law of the family has a density and $\delta_0(\{0\}) = 1$.
3. The family is tight, so it is relatively compact by @thm:wconv-prokhorov. It is not closed, since $\delta_0$ is a limit of laws of the family and is not in it.
:::

::: solution exr:wconv-wald
1. By the weak law (@thm:weak-law), $\hat p_n \to p$ in probability. The function $g(t) = \sqrt{t(1-t)}$ is continuous at $p$: given $\varepsilon > 0$, choose $\delta > 0$ with $|g(t) - g(p)| < \varepsilon$ when $|t - p| < \delta$. Then $\mathbb{P}(|g(\hat p_n) - g(p)| \ge \varepsilon) \le \mathbb{P}(|\hat p_n - p| \ge \delta) \to 0$.
2. By @thm:de-moivre-laplace, $X_n = \sqrt{n} \, (\hat p_n - p) \Rightarrow \sqrt{p(1-p)} \, Z$. With $Y_n = \sqrt{\hat p_n (1 - \hat p_n)} \to c = \sqrt{p(1-p)} \ne 0$ in probability, @thm:wconv-slutsky gives $X_n / Y_n \Rightarrow \sqrt{p(1-p)} \, Z / c = Z$. The value of the quotient on $\{Y_n = 0\}$ does not matter, since the line $\{y = 0\}$ has the mass $0$ under the law of $(X, c)$.
3. By the central limit theorem $Y_n \Rightarrow N(0, \frac14)$. Let $Y_n' = -Y_n$. Since $N(0, \frac14)$ is symmetric, $Y_n' \Rightarrow N(0, \frac14)$ as well. But $Y_n / Y_n' = -1$ wherever $Y_n \ne 0$, and $\mathbb{P}(Y_n = 0) \to 0$, so $Y_n / Y_n' \Rightarrow \delta_{-1}$. @thm:wconv-slutsky needs the denominator to tend in probability to a constant. Here it tends in law to a law that is not a point mass, and the joint law of the pair is not determined by the two limits.
:::

::: solution exr:wconv-delta-method
1. Write $\hat\theta_n - \theta = n^{-1/2} \cdot \sqrt{n} \, (\hat\theta_n - \theta)$. By @thm:wconv-slutsky, with the constants $n^{-1/2} \to 0$, the product tends in law to $0$. Convergence in law to a constant is convergence in probability (@thm:pexp-modes, part 6).
2. Let $r(t) = (g(t) - g(\theta))/(t - \theta) - g'(\theta)$ for $t \ne \theta$ and $r(\theta) = 0$. Then $r$ is continuous at $\theta$, by the definition of the derivative. As in part 1 of @exr:wconv-wald, $r(\hat\theta_n) \to 0$ in probability.
3. $\sqrt{n} \, (g(\hat\theta_n) - g(\theta)) = \big(g'(\theta) + r(\hat\theta_n)\big) \cdot \sqrt{n} \, (\hat\theta_n - \theta)$. The first factor tends in probability to $g'(\theta)$, and the second tends in law to $N(0, \sigma^2)$. By @thm:wconv-slutsky the product tends in law to $g'(\theta) \, W$ with $W \sim N(0, \sigma^2)$, which is $N(0, g'(\theta)^2 \sigma^2)$.
4. The exponential law with the mean $\theta$ has the variance $\theta^2$, so $\sqrt{n} \, (\bar X_n - \theta) \Rightarrow N(0, \theta^2)$ by @thm:clt. With $g(t) = 1/t$ and $g'(\theta) = -1/\theta^2$, the limit is $N(0, \theta^2/\theta^4) = N(0, 1/\theta^2)$.
:::

::: solution exr:wconv-quantile-gap
Here $F_n^{-1}(u) = \lceil nu \rceil / n$ and $F^{-1}(u) = u$. On each interval $((k-1)/n, k/n]$ the gap is $k/n - u$, with the integral $\int_0^{1/n} v \, dv = 1/(2n^2)$. The $n$ intervals give $\mathbb{E}|X_n - X| = 1/(2n)$. On the other side, $F(x) - F_n(x) = x - \lfloor nx \rfloor / n$ on $[0, 1]$ and $0$ outside, and the same computation gives $\int |F_n(x) - F(x)| \, dx = 1/(2n)$.
:::

::: solution exr:wconv-wasserstein
Let $R_1 = \{(x, u) \in \mathbb{R} \times (0, 1) : G(x) < u \le F(x)\}$. By the switching rule, $u \le F(x)$ if and only if $F^{-1}(u) \le x$, and $G(x) < u$ if and only if $x < G^{-1}(u)$. So
$$ R_1 = \{(x, u) : F^{-1}(u) \le x < G^{-1}(u)\} . $$
In the same way $R_2 = \{F(x) < u \le G(x)\} = \{G^{-1}(u) \le x < F^{-1}(u)\}$. The sets $R_1$ and $R_2$ are disjoint Borel sets. For a fixed $x$, the section of $R_1 \cup R_2$ is an interval of the length $|F(x) - G(x)|$. For a fixed $u$, it is an interval of the length $|F^{-1}(u) - G^{-1}(u)|$. By Tonelli's theorem (@thm:fub-tonelli), both integrals equal the area of $R_1 \cup R_2$. The finite means make the area finite, but the identity holds in $[0, \infty]$ in any case.
:::

::: solution exr:wconv-semicontinuous
1. Adding a constant changes both sides by the same amount, so let $f \ge 0$. By @prop:fub-tail-formula, $\int f \, d\mu_n = \int_0^\infty \mu_n(f > t) \, dt$. Each set $\{f > t\}$ is open, so $\liminf_n \mu_n(f > t) \ge \mu(f > t)$ by form (4) of @thm:wconv-portmanteau. By Fatou's lemma (@thm:mct-fatou) for the integral in $t$,
$$ \liminf_n \int f \, d\mu_n \ge \int_0^\infty \liminf_n \mu_n(f > t) \, dt \ge \int_0^\infty \mu(f > t) \, dt = \int f \, d\mu . $$
2. For a closed set $F$, the function $-\mathbf{1}_F$ is lower semicontinuous: $\{-\mathbf{1}_F > t\}$ is $S$, $S \setminus F$ or $\emptyset$. It is bounded from below, and part 1 gives $\liminf_n (-\mu_n(F)) \ge -\mu(F)$, which is form (3). The function $|x|$ is continuous and nonnegative, so part 1 gives $\liminf_n \mathbb{E}|X_n| \ge \mathbb{E}|X|$, which is @eq:wconv-fatou.
:::

::: solution exr:wconv-helly-compact
1. The map $x \mapsto \arctan x$, with $\pm\infty \mapsto \pm\pi/2$, is an isometry of $\bar{\mathbb{R}}$ onto $[-\pi/2, \pi/2]$, so $\bar{\mathbb{R}}$ is a compact metric space. Each family of laws on it is tight with $K = \bar{\mathbb{R}}$, so it is relatively compact by part 1 of @thm:wconv-prokhorov.
2. View the law $\mu_n$ of $F_n$ as a law on $\bar{\mathbb{R}}$ with no mass at $\pm\infty$. By part 1, a subsequence converges weakly on $\bar{\mathbb{R}}$ to a law $\nu$. Let $G(x) = \nu([-\infty, x])$ for $x \in \mathbb{R}$. It is nondecreasing and right continuous, so it is a defective distribution function. If $G$ is continuous at $x$, then $\nu(\{x\}) = 0$, and $[-\infty, x]$ is a continuity set of $\nu$ with the boundary $\{x\}$. By form (5) of @thm:wconv-portmanteau, $F_{n_k}(x) = \mu_{n_k}([-\infty, x]) \to G(x)$. The measure of $G$ is $\nu$ on $\mathbb{R}$, and the mass lost is $1 - \nu(\mathbb{R}) = \nu(\{-\infty, \infty\})$.
:::

::: solution exr:wconv-prokhorov-real
Let $\mu_{n_k} \Rightarrow \mu$. Fix $m$. For $n_k \ge m$, $(-m, m) \subseteq [-n_k, n_k]$, so $\mu_{n_k}((-m, m)) \le 1 - \varepsilon$. The set $(-m, m)$ is open, so by form (4) of @thm:wconv-portmanteau,
$$ \mu((-m, m)) \le \liminf_k \mu_{n_k}((-m, m)) \le 1 - \varepsilon . $$
Let $m \to \infty$. Then $\mu(\mathbb{R}) \le 1 - \varepsilon < 1$, which is impossible for a law. So $\mathcal{F}$ is tight.
:::

::: solution exr:wconv-levy-metric
1. The condition of @eq:wconv-levy only gets weaker as $\varepsilon$ grows, so it holds for each $\varepsilon > L(F, G)$. Symmetry was shown after @def:wconv-levy-distance. If $L(F, G) = 0$, then $G(x) \le F(x + \varepsilon) + \varepsilon$ for each $\varepsilon > 0$, and right continuity gives $G(x) \le F(x)$. By symmetry $F(x) \le G(x)$, so $F = G$. For the triangle inequality, let the condition hold with $\varepsilon_1$ for $(F, G)$ and with $\varepsilon_2$ for $(G, H)$. Then
$$ H(x) \le G(x + \varepsilon_2) + \varepsilon_2 \le F(x + \varepsilon_1 + \varepsilon_2) + \varepsilon_1 + \varepsilon_2 , $$
and in the same way $H(x) \ge F(x - \varepsilon_1 - \varepsilon_2) - \varepsilon_1 - \varepsilon_2$. So $L(F, H) \le \varepsilon_1 + \varepsilon_2$, and letting $\varepsilon_1 \downarrow L(F, G)$ and $\varepsilon_2 \downarrow L(G, H)$ gives $L(F, H) \le L(F, G) + L(G, H)$.
2. The continuity points of $F$ are dense, so the points $x_i$ exist. By @prop:wconv-cdf, choose $N$ with $|F_n(x_i) - F(x_i)| < \varepsilon$ for all $i$ and all $n \ge N$. Let $n \ge N$. For $x_{i-1} \le x \le x_i$, we have $x_i < x + \varepsilon$ and $x_{i-1} > x - \varepsilon$, so
$$ F(x - \varepsilon) - \varepsilon \le F(x_{i-1}) - \varepsilon < F_n(x_{i-1}) \le F_n(x) \le F_n(x_i) < F(x_i) + \varepsilon \le F(x + \varepsilon) + \varepsilon . $$
For $x < x_0$, $F_n(x) \le F_n(x_0) < F(x_0) + \varepsilon < 2\varepsilon$ and $F(x - \varepsilon) - \varepsilon < 0$. For $x > x_k$, $F_n(x) \ge F_n(x_k) > F(x_k) - \varepsilon > 1 - 2\varepsilon$ and $F(x + \varepsilon) + \varepsilon > 1$. In all cases the condition of @eq:wconv-levy holds with $2\varepsilon$, so $L(F_n, F) \le 2\varepsilon$.
:::

::: solution exr:wconv-prokhorov-1956
Prokhorov works with the laws on a complete separable metric space and introduces the metric of @def:wconv-levy-prokhorov, under which these laws form again a complete separable metric space. His criterion for a family to be relatively compact is the condition of @def:wconv-tight: for each $\varepsilon$ a compact set that holds all but $\varepsilon$ of each law. He proves both directions, as in @thm:wconv-prokhorov. This chapter did not prove that the metric makes the space of laws complete and separable (part 3 of @prop:wconv-metric). The paper then applies the criterion to random processes in the spaces $C[0, 1]$ and $D[0, 1]$, which P4 takes up with Donsker's theorem.
:::

::: solution exr:wconv-skorokhod-1956
Skorokhod states that if laws on a complete separable metric space converge weakly, then there are random elements on the unit interval with these laws that converge almost surely, as in @thm:wconv-skorokhod. His processes have paths with jumps, such as the paths of a Poisson process. Two such paths with a jump at nearby times $t$ and $t + h$ have the uniform distance equal to the height of the jump, however small $h$ is. So under the uniform distance, paths that look alike are far apart, and the space is not separable. Skorokhod allows a small deformation of the time axis before comparing the paths, so that the two jumps can be matched. This leads to the topology on $D[0, 1]$ that carries his name.
:::

::: solution exr:wconv-distance-compute
The Go test `TestDistances` of `examples/P3/weakconv` prints:

| $n$ | $10$ | $100$ | $1000$ | $10^4$ |
| --- | --- | --- | --- | --- |
| $K_n$, $p = 0.1$ | $0.23610$ | $0.08316$ | $0.02660$ | $0.00842$ |
| $L_n$, $p = 0.1$ | $0.16900$ | $0.05945$ | $0.01901$ | $0.00602$ |

At $n = 10^4$ the products are $\sqrt{n} \, K_n = 0.8421$ and $\sqrt{n} \, L_n = 0.6020$. For $p = 0.1$, $\rho = pq(p^2 + q^2) = 0.0738$ and $\sigma^3 = (0.09)^{3/2} = 0.027$, so the Berry-Esseen bound is $0.4748 \cdot 2.733 / \sqrt{n} = 1.298/\sqrt{n}$. The true distance is about $65\%$ of the bound.

The products for $p = 0.5$, $0.3$ and $0.1$ are $0.3989$, $0.4933$ and $0.8421$. They grow as $p$ moves away from $\frac12$, since the jumps of the size about $\phi(0)/\sqrt{npq}$ get larger and the law gets more skewed. All three agree to within $0.0001$ with $\phi(0) (3 + q - p) / (6\sqrt{pq})$, where $\phi(0) = 1/\sqrt{2\pi}$ is the standard normal density at $0$. The part $\phi(0)/(2\sqrt{pq})$ is half of the central jump, and the part $\phi(0)(q - p)/(6\sqrt{pq})$ comes from the skewness. The ratio $L_n / K_n$ is close to $0.715$ in all three cases.
:::

::: solution exr:wconv-lean
The statement is the lemma itself, so one line closes it:

```lean
open MeasureTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] [TopologicalSpace Ω] [OpensMeasurableSpace Ω]
    [HasOuterApproxClosed Ω] {μ : ProbabilityMeasure Ω} {μs : ℕ → ProbabilityMeasure Ω}
    (hμ : Tendsto μs atTop (𝓝 μ)) {F : Set Ω} (hF : IsClosed F) :
    limsup (fun n ↦ (μs n : Measure Ω) F) atTop ≤ (μ : Measure Ω) F :=
  ProbabilityMeasure.limsup_measure_closed_le_of_tendsto hμ hF
```

The open set form (4) is `ProbabilityMeasure.le_liminf_measure_open_of_tendsto hμ hG` for an open set `G` with `hG : IsOpen G`. Mathlib proves the closed set form in the same way as @thm:wconv-portmanteau: it approximates $\mathbf{1}_F$ from above by bounded continuous functions, which is what the class `HasOuterApproxClosed` provides. Every metric space is in this class.
:::
