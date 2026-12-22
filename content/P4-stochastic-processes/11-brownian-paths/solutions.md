---
title: Solutions
---

## Check yourself

::: answer chk:bpth-opening
1. The law of $\lvert Z \rvert$ with $Z \sim N(0, 1)$, since $M(1) = \lvert B_1 - B_0 \rvert$.
2. With $c = T$, the largest increment over $h$ in $[0, T]$ has the law of $\sqrt T \, M(h/T)$.
3. It runs over a larger set of times.
:::

::: answer chk:bpth-blumenthal
1. $\{B_1 > 0\}$ has the probability $\frac12$, so by @thm:bpth-blumenthal it is not in $\mathcal{F}_{0+}$. For continuous paths the second event is in $\mathcal{F}_{0+}$, since the path up to any $\delta > 0$ decides it. The event for $-B$ is disjoint from it and has the same probability. So the probability is at most $\frac12$, and by the theorem it is $0$.
2. The values between the zeros tend to $0$ as $t \downarrow 0$. Many zeros near $0$ and a small path fit together.
3. On this event $B_1 = 0$ for a continuous path, so the probability is $0$. The future of $B$ after the time $1$, seen from $B_1$, does not contain $B_1$ itself. So $\mathcal{F}_{1+}$ is not independent of itself, and for example $\{B_1 > 0\} \in \mathcal{F}_{1+}$ has the probability $\frac12$.
:::

::: answer chk:bpth-modulus
1. $g(10^{-6}) = \sqrt{2 \cdot 10^{-6} \cdot 13.816} \approx 0.00526$, about $5.3$ times as large as $10^{-3}$.
2. For such a path $M(h) / \sqrt h = (M(h)/g(h)) \sqrt{2 \log(1/h)} \to \infty$, so $\lvert B_t - B_s \rvert \le C \lvert t - s \rvert^{1/2}$ fails for each $C$.
3. Step 3 uses the independence. Step 1 adds probabilities and needs only the law of each increment. Step 2 uses the continuity to go from the grid to all times, and Step 4 uses Step 2.
:::

::: answer chk:bpth-lil
1. $\psi(10^6) \approx 2292$, and the standard deviation is $1000$.
2. It bounds $B_{q^{n-1}}$ from below, by the upper bound for $-B$.
3. The first is $0$, since $\psi(t) / \sqrt{t \log t} \to 0$. The second is $\infty$, since $\psi(t) / \sqrt t \to \infty$.
:::

::: answer chk:bpth-nowhere
1. Yes, almost surely. The maximum is not attained at $0$ or $1$, by the first part of the proof of @prop:bpth-local-maxima. If it were attained at $s < t$ inside, choose rational $a < s < b < c < t < d$ in $[0, 1]$. Then $M_{a,b} = M_{c,d}$, which almost surely does not happen.
2. Let $X \sim N(0, \sigma^2)$ and $Y$ be independent. Then $\mathbb{P}(X + Y = x)$ is the mean of $\mathbb{P}(X = x - y)$ over the law of $Y$, and each of these is $0$.
3. The minimum of $B$ is attained once, by the first answer for $-B$. The minimum of $\lvert B \rvert$ is $0$, and by @cor:bpth-zeros-near-zero it is attained infinitely many times.
:::

::: answer chk:bpth-increase
1. No: right before a strict local minimum the values are larger. For $f(t) = (t - 1)^3$ the time $1$ is a point of increase, since $f$ increases.
2. Also $1$, since $-S$ has the law of $S$.
3. If $S_1 > 0$, both $k = 0$ and $k = 1$ are points of increase. If $S_1 < 0$, none is. Each case has the probability $\frac12$, so the mean is $1$.
:::

::: answer chk:bpth-zeros
1. Yes. By @thm:bpth-lil the path takes values above and below $1$ at arbitrarily large times, and $\mathbb{P}(B_t = 1) = 0$ for each $t$.
2. $\frac1\pi \arctan 1 = \frac14$ and $\frac1\pi \arctan \sqrt 3 = \frac13$.
3. Yes, if the path has the same sign at both ends and touches or crosses $0$ in between. So each count is at most the number of the grid intervals with a zero.
:::

::: answer chk:bpth-variation
1. It is $\sqrt{2/\pi} \cdot 2 \approx 1.596$.
2. The sum of the squares is at most the largest absolute increment times the sum of the absolute increments. The first factor tends to $0$ by continuity. If the variation were finite, the sum of the squares would tend to $0$ and not to $t$.
3. $\mathbb{E}[L_n] = 0$, since $\Delta_k$ has the mean $0$ and is independent of $B_{t_{k-1}}$. $\mathbb{E}[R_n] = \mathbb{E}[L_n] + \sum_k \mathbb{E}[\Delta_k^2] = t$.
:::

## Exercises

::: solution exr:bpth-time-change
1. For $0 < s \le t$ the covariance is $st \min(\frac1s, \frac1t) = s = \min(s, t)$. The path of $W$ on $[0, 1]$ depends on the values $B_u$ with $u \ge 1$ only.
2. Let $s \le t$. The function $t / (1 - t)$ increases, so the covariance is $(1 - s)(1 - t) \frac{s}{1 - s} = s (1 - t) = \min(s, t) - st$. With $u = t/(1 - t)$ we have $1 - t = 1/(1 + u)$, so $X_t = B_u / (1 + u)$. As $t \uparrow 1$, $u \to \infty$, and $B_u / u \to 0$ almost surely by P3, @prop:brown-lln.
3. For $s \le t$ it is $e^{-(s + t)/2} e^s = e^{-(t - s)/2}$.
:::

::: solution exr:bpth-level-sets
1. As in the proof of @prop:bpth-zero-set, the map $(t, \omega) \mapsto B_t(\omega)$ is measurable. By Tonelli's theorem the expected measure is $\int_0^\infty \mathbb{P}(B_t = a) \, dt = 0$, since the integrand is $0$ for $t > 0$.
2. The density of $B_t$ is at most $1/\sqrt{2 \pi t}$, so $\mathbb{P}(\lvert B_t \rvert \le \varepsilon) \le 2\varepsilon / \sqrt{2 \pi t}$. By Tonelli's theorem the expected measure is at most $\frac{2 \varepsilon}{\sqrt{2\pi}} \int_0^1 t^{-1/2} \, dt = \frac{4 \varepsilon}{\sqrt{2\pi}}$.
:::

::: solution exr:bpth-absolute-increments
1. The increments are $\sqrt{h_k} \, Z_k$ with independent $Z_k \sim N(0, 1)$. Now $\mathbb{E} \lvert Z_k \rvert = \sqrt{2/\pi}$ and $\operatorname{Var} \lvert Z_k \rvert = 1 - \frac2\pi$. So the means add up to $\sqrt{2/\pi} \sum_k \sqrt{h_k}$ and the variances to $(1 - \frac2\pi) \sum_k h_k = (1 - \frac2\pi) t$.
2. By the Cauchy-Schwarz inequality $\sum_k \sqrt{h_k} \le \sqrt{n \sum_k h_k} = \sqrt{nt}$, with equality for equal lengths only.
3. The mean is $\sqrt{2/\pi} \cdot 2^{10} \approx 817.0$, and the standard deviation is $\sqrt{1 - 2/\pi} \approx 0.603$.
:::

::: solution exr:bpth-germ-past
Let $W_t = B_{s+t} - B_s$ and $D = \mathbf{1}_A - \mathbb{P}(A \mid \mathcal{F}_s)$. Let $C \in \mathcal{F}_s$ and $C' \in \sigma(W)$. The event $A \cap C$ is in $\mathcal{F}_{s+}$, and by @prop:bpth-markov it is independent of $C'$. So
$$ \mathbb{P}(A \cap C \cap C') = \mathbb{P}(A \cap C) \, \mathbb{P}(C') = \mathbb{E}\big[\mathbb{P}(A \mid \mathcal{F}_s) \mathbf{1}_C\big] \, \mathbb{P}(C') = \mathbb{E}\big[\mathbb{P}(A \mid \mathcal{F}_s) \mathbf{1}_C \mathbf{1}_{C'}\big] , $$
and $\mathbb{E}[D \, \mathbf{1}_{C \cap C'}] = 0$. The events $C \cap C'$ form a π-system that contains $\Omega$ and generates $\sigma(B_t : t \ge 0)$. The events $G$ with $\mathbb{E}[D \, \mathbf{1}_G] = 0$ form a λ-system, so they contain all of $\sigma(B_t : t \ge 0)$. The variable $D$ is measurable for this σ-algebra, so $D = 0$ almost surely. Put $A' = \{\mathbb{P}(A \mid \mathcal{F}_s) = 1\} \in \mathcal{F}_s$. Almost surely $\mathbf{1}_A = \mathbb{P}(A \mid \mathcal{F}_s) = \mathbf{1}_{A'}$.

The event of @ex:bpth-instant has the probability $1$, by @cor:bpth-zeros-near-zero for $W$. So $A' = \Omega$ will do.
:::

::: solution exr:bpth-sqrt-crossings
1. By @ex:bpth-sqrt for $B$ and for $-B$, almost surely the upper limit of $B_t / \sqrt t$ as $t \downarrow 0$ is $\infty$ and the lower limit is $-\infty$. Fix such a continuous path. On $(0, \varepsilon)$ the function $B_t / \sqrt t$ is continuous, not bounded above and not bounded below. By the intermediate value theorem it takes every real value $c$.
2. If $\alpha \ge \frac12$, then $B_t / t^\alpha = t^{1/2 - \alpha} B_t / \sqrt t$, and the factor is at least $1$ for $t \le 1$. So the limits are again $\pm \infty$, and the answer is the same. If $\alpha < \frac12$, then $B_t / t^\alpha \to 0$ almost surely by @cor:bpth-local-lil. So almost surely the equation has solutions in every $(0, \varepsilon)$ for $c = 0$ only.
:::

::: solution exr:bpth-add-function
1. Let $B + f$ be monotone on an interval $I = [a, b]$, $a < b$. On $I$ the path is $B = (B + f) - f$, a monotone function minus a difference of two increasing ones. Each of these has a derivative at almost every time (N6, @thm:ldiff-monotone), so the path has a derivative at some time. By P3, @thm:brown-nowhere-differentiable, this has the probability $0$.
2. An interval of positive length contains one with rational ends, so it is enough to look at a fixed $I = [a, b]$. Let $A$ be the event that $B_u + f(u)$ is increasing over the rational $u \in I$, and let $A'$ be the same event for the independent copy $B'$. On $A \cap A'$ the difference $B - B'$ is a difference of two increasing functions on the rational times of $I$. So its sums of absolute increments over partitions with rational times are bounded, and by continuity its variation on $I$ is finite. But $(B - B') / \sqrt 2$ is a Brownian motion, and almost surely it has infinite variation on $I$. So $0 = \mathbb{P}(A \cap A') = \mathbb{P}(A)^2$. The decreasing case is the increasing one for $-B$ and $-f$.
:::

::: solution exr:bpth-exceptional-set
1. Let $L_s(\omega)$ be the upper limit at $s$. By continuity it is the limit over $n$ of the suprema over the rational $h \in (0, \frac1n)$. Each quotient is measurable in $(s, \omega)$, by the proof of @prop:bpth-zero-set, and so is $L$. By Tonelli's theorem the expected measure of $E$ is $\int_0^\infty \mathbb{P}(L_s \ne 1) \, ds = 0$. At each local maximum $s$ we have $L_s \le 0$, so $E$ contains the times of the local maxima, which are almost surely dense by @prop:bpth-local-maxima.
2. It is $1$ almost surely. Let $R_u = B_s - B_{s - u}$ for $u \le s$ and $R_u = B_u$ for $u > s$. The two parts agree at $u = s$ up to $B_0 = 0$, so $R$ is continuous. For $u \le s < v$ the covariance is $s - (s - u) = u$, and for $u, v \le s$ it is $\min(u, v)$, as in the proof of @prop:bpth-local-maxima. So $R$ is a Brownian motion, and @cor:bpth-local-lil applies to it at the time $0$.
:::

::: solution exr:bpth-p-variation
For $t$ a multiple of $2^{-m}$ and $n \ge m$, the normalized sum has $2^n t$ independent terms $2^{-n} \lvert Z \rvert^p$. Its mean is $t \, \mathbb{E} \lvert Z \rvert^p$, and its variance is $2^{-n} t \operatorname{Var} \lvert Z \rvert^p$. By Chebyshev's inequality and the first Borel-Cantelli lemma it tends to its mean almost surely, for all dyadic $t$ at once. Since $V^p_n(t)$ increases in $t$, the limit for all $t$ follows as in @prop:bpth-infinite-variation.

So $V^p_n(1)$ behaves like $2^{n(1 - p/2)} \, \mathbb{E} \lvert Z \rvert^p$. Almost surely it tends to $\infty$ for $p < 2$, to $1$ for $p = 2$, and to $0$ for $p > 2$.
:::

::: solution exr:bpth-tail
1. Let $W_0 = 0$ and $W_t = t B_{1/t}$ for $t > 0$. This is a Brownian motion, and almost surely $W_t \to 0$ as $t \downarrow 0$. Remove the null event where this fails from $\Omega$. For $t > 0$ the variables $B_u$, $u \ge t$, and $W_v$, $0 < v \le \frac1t$, determine each other. So $\mathcal{T}$ is the germ σ-algebra $\mathcal{F}_{0+}$ of $W$, and @thm:bpth-blumenthal applies.
2. Let $c > 0$. The event $\{B_n > c \sqrt n \text{ for infinitely many } n\}$ is in $\mathcal{T}$. Its probability is at least $\limsup_n \mathbb{P}(B_n > c \sqrt n) = \mathbb{P}(Z > c) > 0$, so it is $1$. Take $c = 1, 2, \ldots$ The same for $-B$ gives negative values at arbitrarily large times, and between the signs lie zeros.
3. Yes: for each $t$ the numbers $n < t$ do not matter. By the argument of part 2 with $c = 0$ the probability is $1$.
:::

::: solution exr:bpth-modulus-intervals
1. Let $l = b - a$. The process $W_u = l^{-1/2} (B_{a + lu} - B_a)$ is a Brownian motion, and $\omega_{a,b}(h) = \sqrt l \, \omega^W(h/l)$, where $\omega^W$ belongs to $W$ on $[0, 1]$. By @thm:bpth-levy-modulus, $\omega^W(h/l) / g(h/l) \to 1$ almost surely. And $\sqrt l \, g(h/l) / g(h) = \sqrt{\log(l/h) / \log(1/h)} \to 1$.
2. Almost surely part 1 holds for all rational $0 \le a < b$. Let $0 \le a < b$ be real. Choose rational $a' < b'$ in $[a, b]$, and rational $a'' < b''$ with $0 \le a'' \le a$ and $b'' \ge b$. Then $\omega_{a',b'} \le \omega_{a,b} \le \omega_{a'',b''}$, and both bounds divided by $g$ tend to $1$.
3. No. For fixed $h$ the increments over $[kh, (k+1)h]$, $k = 0, 1, \ldots$, are independent with one normal law, so they are almost surely unbounded. Almost surely the supremum is infinite for each $h = \frac1n$.
:::

::: solution exr:bpth-lil-plane
1. For a unit vector $v$ the process $\langle v, B \rangle$ is Gaussian with the covariance $\min(s, t)$ and continuous paths, so it is a Brownian motion. With $v = (1, 0, \ldots, 0)$, @thm:bpth-lil gives the lower bound, since $\lvert B_t \rvert \ge B^1_t$. For the upper bound let $0 < \eta < 1$. The unit sphere is compact, so there is a finite set $F$ of unit vectors such that each unit vector $x$ has a $v \in F$ with $\lvert x - v \rvert \le \eta$. Then $\langle v, x \rangle = 1 - \frac12 \lvert x - v \rvert^2 \ge 1 - \frac12 \eta^2$. So $\lvert B_t \rvert \le (1 - \frac12 \eta^2)^{-1} \max_{v \in F} \langle v, B_t \rangle$. Almost surely the law holds for the finitely many $v \in F$, so the upper limit is at most $(1 - \frac12 \eta^2)^{-1}$. Take $\eta = \frac1k$, $k = 2, 3, \ldots$
2. Almost surely part 1 holds, and the claim holds for all $v$ in a countable dense set of unit vectors. Let $u$ be a unit vector and $v$ in this set with $\lvert u - v \rvert \le \eta$. Then $\lvert \langle u, B_t \rangle - \langle v, B_t \rangle \rvert \le \eta \lvert B_t \rvert$, so the two upper limits differ by at most $\eta$. Let $\eta \to 0$.
:::

::: solution exr:bpth-distinct-maxima
1. By the proof of @prop:bpth-local-maxima, almost surely $M_{a,b} \ne M_{c,d}$ for all rational $a < b < c < d$. Let $s < t$ be local maxima. Choose rational $a < s < b < c < t < d$ such that $B \le B_s$ on $[a, b]$ and $B \le B_t$ on $[c, d]$. Then $B_s = M_{a,b} \ne M_{c,d} = B_t$.
2. For rational $0 < a < b$ we have $M_{a,b} = B_a + (M_{a,b} - B_a)$, a sum of two independent variables. The first one has a normal law, so $\mathbb{P}(M_{a,b} = 0) = 0$. Almost surely this holds for all rational $0 < a < b$, and each local maximum is such an $M_{a,b}$. For the minima take $-B$.
3. If the path were at least $0$ in a neighbourhood of a zero $t > 0$, then $t$ would be a local minimum with the value $0$. If it were at most $0$ there, $t$ would be a local maximum with the value $0$. Both contradict part 2.
:::

::: solution exr:bpth-dvoretzky1961
1. By symmetry $u_n$ is the probability that the maximum of $S_0, \ldots, S_n$ is $0$. By P3, @thm:brown-walk-reflection, it is $\mathbb{P}(S_n = 0) + \mathbb{P}(S_n = 1)$. For $n = 2m$ this is $\binom{2m}{m} 4^{-m}$. For $n = 2m - 1$ it is $\binom{2m-1}{m} 2^{-(2m-1)} = \binom{2m}{m} 4^{-m}$, so $u_{2m-1} = u_{2m}$. By P1, @lem:markov-central-binomial, $\frac{1}{2 \sqrt m} \le u_{2m} \le \frac{1}{\sqrt{2m + 1}}$. Both cases satisfy the bounds, and $u_0 = 1$ does too.
2. For $n = 1$ the difference of the two sides is $\frac14 (f(1) - f(-1)) (g(1) - g(-1)) \ge 0$. For $n > 1$ fix the last sign. By induction $\mathbb{E}[fg \mid x_n] \ge \mathbb{E}[f \mid x_n] \, \mathbb{E}[g \mid x_n]$. The two factors are increasing functions of $x_n$, and the case $n = 1$ finishes the step. The events $\{S_j \ge 0 \text{ for } j \le l\}$ and $\{S_l - S_j \ge 0 \text{ for } j \le l\}$ are increasing in the steps. Both have the probability $u_l$, the second one by reading the steps backwards. Their intersection is the event in question.
3. Let $K$ be the number of the points of increase of $S_0, \ldots, S_{2n}$. As in @lem:bpth-one-on-average, $k$ is one with the probability $u_k u_{2n-k}$. So
$$ \mathbb{E}[K] \le \sum_{k=0}^{2n} \frac{1}{\sqrt{(k+1)(2n-k+1)}} \le \frac{2}{\sqrt{n+1}} \sum_{k=0}^{n} \frac{1}{\sqrt{k+1}} \le 4 . $$
Let $F$ be the first point of increase, and $k \le n$. The event $\{F = k\}$ says that $S_i \le S_k$ for $i \le k$, that no $i < k$ is a point of increase of $S_0, \ldots, S_k$, and that $S_j \ge S_k$ for $j \ge k$. The first two conditions define an event $D_k$ of the first $k$ steps, and the last one has the probability $u_{2n-k}$. Let $0 \le m \le n$. If $D_k$ occurs, if the walk stays between $S_k$ and $S_{k+m}$ from $k$ to $k + m$, and if it stays at or above $S_{k+m}$ afterwards, then $F = k$ and $k + m$ is a point of increase. By part 2 this has a probability of at least
$$ \mathbb{P}(D_k) \, u_m^2 \, u_{2n-k-m} \ge \mathbb{P}(D_k) \, u_m^2 \, u_{2n-k} = \mathbb{P}(F = k) \, u_m^2 . $$
Sum over $k \le n$ and $m \le n$. This gives $\mathbb{E}[K] \ge p_n \sum_{m=0}^{n} u_m^2 \ge \frac{p_n}{2} \sum_{m=0}^{n} \frac{1}{m+1} \ge \frac{p_n}{2} \log n$. So $p_n \le 8 / \log n$.
4. Let $H$ be the event that some $t \in (0, \frac13]$ has $B_u \le B_t$ for $u \in [0, t]$ and $B_v \ge B_t$ for $v \in [t, 1]$. We show that $H$ lies in a null event. Let $n \ge 2$ and $r = \sqrt{5/(12 n)}$, and let $S_m = B_{T_m}/r$. By scaling, $T_m$ has the law of $r^2$ times a sum of $m$ independent copies of the exit time from $(-1, 1)$, which has the mean $1$ by P3, @prop:brown-exit. By the law of large numbers $T_n \to \frac{5}{12}$ and $T_{2n} \to \frac56$ in probability as $n \to \infty$. So $T_n > \frac13$ and $T_{2n} < 1$ with a probability that tends to $1$.

Let these two inequalities and $H$ hold, and put $x = B_t / r$. Let $m$ be the last index with $T_m \le t$, so $m < n$. Then $S_j \le x$ for $j \le m$ and $S_j \ge x$ for $m < j \le 2n$. In particular $S_m \le x \le S_{m+1} = S_m + 1$. If $x < S_m + 1$, then the whole numbers $S_j$, $j \le m$, are at most $S_m$, and the later ones are at least $x \ge S_m$. So $m$ is a point of increase of $S_0, \ldots, S_{2n}$. If $x = S_m + 1$, then $m + 1$ is one. In both cases there is a point of increase at an index of at most $n$. So $H$ lies in an event with a probability of at most $p_n + \mathbb{P}(T_n \le \frac13) + \mathbb{P}(T_{2n} \ge 1)$, which tends to $0$.

For rational $0 \le q < q'$ the shift and the scaling carry this over to $[q, q']$: almost surely no $t \in (q, q + \frac13 (q' - q)]$ has $B_u \le B_t$ on $[q, t]$ and $B_v \ge B_t$ on $[t, q']$. If $t$ is a point of increase of the path with $\varepsilon$, choose rational $q' \in (t, t + \varepsilon)$ and then rational $q \in (t - \varepsilon, t)$ so close to $t$ that $t - q \le \frac13 (q' - q)$. This is such a time $t$. There are countably many pairs $(q, q')$, so almost surely the path has no point of increase.
:::

::: solution exr:bpth-levy1948
1. Let $x_n = \lambda \sqrt{2 n \log 2}$ and $q_n = 2 \, \mathbb{P}(Z \ge x_n)$. For large $n$, $N_n$ is a sum of $\lvert J \rvert 2^n$ independent indicators with the mean $q_n$. By @lem:bpth-tails, $2^{-n \lambda^2} / (\sqrt{2\pi} \, x_n) \le q_n \le 2^{-n \lambda^2}$. So $\frac1n \log_2 \mathbb{E}[N_n] \to 1 - \lambda^2 > 0$. The variance of $N_n$ is at most $\mathbb{E}[N_n]$, and Chebyshev's inequality gives $\mathbb{P}(\lvert N_n - \mathbb{E} N_n \rvert > \frac12 \mathbb{E} N_n) \le 4 / \mathbb{E}[N_n]$. This has a finite sum. So almost surely $\frac12 \mathbb{E} N_n \le N_n \le \frac32 \mathbb{E} N_n$ for all large $n$, which gives the limit.
2. Almost surely, $N_n \to \infty$ for all dyadic $J$ and all $\lambda = 1 - \frac1i$, $i = 2, 3, \ldots$ Fix such a continuous path for which @thm:bpth-levy-modulus holds too, and an open interval $I \subseteq [0, 1]$. Let $J_1 \subseteq I$ be a closed dyadic interval on which $g(t'' - t')$ increases with $t'' - t'$. Given $J_i$, there is a step $[a_i, b_i] \subseteq J_i$ of a level at least $i$ with $\lvert B_{b_i} - B_{a_i} \rvert \ge (1 - \frac{1}{i+1}) g(b_i - a_i)$. By continuity there is a closed dyadic interval $J_{i+1} \subseteq [a_i, b_i)$ with $\lvert B_{b_i} - B_s \rvert \ge (1 - \frac2{i+1}) g(b_i - a_i)$ for all $s \in J_{i+1}$. Let $t$ be in all $J_i$ and $h_i = b_i - t$. Then $0 < h_i \le b_i - a_i \to 0$, and $\lvert B_{t + h_i} - B_t \rvert \ge (1 - \frac{2}{i+1}) g(h_i)$. So the upper limit at $t$ is at least $1$, and by @thm:bpth-levy-modulus it is at most $1$. Each open interval contains such a $t$, so these times are dense.
3. Here $g(h) / \sqrt{2 h \log \log(1/h)} = \sqrt{\log(1/h) / \log \log (1/h)} \to \infty$. So at these times $\lvert B_{t+h} - B_t \rvert / \sqrt{2 h \log \log(1/h)}$ is unbounded, and the law of @cor:bpth-local-lil fails there. The set of these times is almost surely a null set, by the argument of @exr:bpth-exceptional-set for both limits.
:::

::: solution exr:bpth-compute
1. For the five paths of @fig:bpth-modulus, from the numpy seeds $1$ to $5$, some of the quotients are:

| seed | $k = 4$ | $k = 8$ | $k = 12$ | $k = 16$ | $k = 20$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $1.041$ | $1.166$ | $1.047$ | $1.064$ | $0.957$ |
| $2$ | $1.248$ | $1.048$ | $1.019$ | $0.981$ | $1.063$ |
| $3$ | $0.950$ | $1.144$ | $1.187$ | $0.994$ | $1.066$ |
| $4$ | $1.424$ | $1.138$ | $1.115$ | $1.010$ | $0.876$ |
| $5$ | $1.324$ | $1.021$ | $0.968$ | $1.016$ | $0.915$ |

2. For $k = 20$ the maximum is over $2^{20}$ independent steps, and $g(h)/\sqrt h = \sqrt{40 \log 2} = 5.2655$. The probability is $1 - (1 - \mathbb{P}(\lvert Z \rvert > 5.2655))^{2^{20}} = 0.136$. In the table two of the five paths exceed $1$.
:::

::: solution exr:bpth-lean
The first statement is the lemma of Mathlib. The second one is the case $c = \frac19$, where $c^{-1/2} = 3$.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) (c : ℝ≥0) (hc : c ≠ 0) :
    IsBrownianReal (fun t ω ↦ (√c)⁻¹ * B (c * t) ω) P :=
  hB.smul hc

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (fun t ω ↦ 3 * B (t / 9) ω) P := by
  have h := hB.smul (c := 1 / 9) (by norm_num)
  have h3 : √((1 / 9 : ℝ≥0) : ℝ) = 3⁻¹ := by
    rw [Real.sqrt_eq_iff_mul_self_eq] <;> norm_num
  convert h using 4 with t ω
  · rw [h3, inv_inv]
  · rw [one_div, div_eq_inv_mul]
```
:::

::: solution exr:bpth-median
1. Let $q_n = \mathbb{P}(\lvert Z_1 \rvert > m_n)$. Then $(1 - q_n)^n = \frac12$, so $q_n = 1 - 2^{-1/n}$ and $n q_n \to \log 2$.
2. We have $m_n \to \infty$, and by @lem:bpth-tails $q_n = \sqrt{2/\pi} \; m_n^{-1} e^{-m_n^2/2} (1 + o(1))$. Take logarithms in part 1: $\frac12 m_n^2 + \log m_n = \log n + O(1)$. So $m_n^2 \sim 2 \log n$ and $\log m_n = \frac12 \log \log n + O(1)$. Insert this to get $m_n^2 = 2 \log n - \log \log n + O(1)$. Divide by $2 \log n$ and take the root.
3. For $n = 2^{20}$ we have $\log n = 13.863$ and $\log \log n = 2.629$, so the formula without the last term gives $0.953$. The exact quotient is $0.944$. The difference $0.009$ is smaller than $1 / \log n = 0.072$.
:::

::: solution exr:bpth-sparse-lil
1. Let $\varepsilon > 0$. By @lem:bpth-tails, $\mathbb{P}(B_{t_n} > (1 + \varepsilon) \sqrt{2 t_n \log n}) \le n^{-(1 + \varepsilon)^2}$ for large $n$. The first Borel-Cantelli lemma shows that the upper limit is almost surely at most $1$, and the same holds for $-B$. For the lower bound let $D_n = B_{t_n} - B_{t_{n-1}}$. These are independent with the variances $t_n (1 - \theta_n)$, where $\theta_n = t_{n-1}/t_n = 2^{-2^{n-1}} \to 0$. By @lem:bpth-tails, $\mathbb{P}(D_n \ge \sqrt{2 (1 - \theta_n) t_n \log n}) \ge c / (n \sqrt{\log n})$ for a constant $c > 0$ and large $n$. This has an infinite sum, so almost surely the event occurs infinitely often. By the bound for $-B$, almost surely $B_{t_{n-1}} \ge -2 \sqrt{2 t_{n-1} \log n} = -2 \sqrt{\theta_n} \sqrt{2 t_n \log n}$ for large $n$. Add the two.
2. We have $\log \log t_n = n \log 2 + \log \log 2$, so $\sqrt{\log n / \log \log t_n} \to 0$. By part 1 for $B$ and $-B$ the quotient tends to $0$ almost surely. The theorem is about all large times. The path gets near $\psi(t)$ at random times between the $t_n$, and the sparse sequence almost surely misses them from some $n$ on.
:::
