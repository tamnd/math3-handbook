---
title: A compact set of functions
---

The proof of Loewner's theorem studies all positive operator monotone functions on $(0, \infty)$ at once, as the points of one set. This section defines the set, proves bounds for its members and shows that it is compact for the convergence at each point. At the end we approximate each member by smooth members. Throughout, the functions live on $(0, \infty)$.

## The set $\mathcal{K}$

::: definition def:mmon-normalized (The set $\mathcal{K}$) {lean="none: Mathlib has no operator monotone functions as a class"}
We write $\mathcal{K}$ for the set of the operator monotone functions $f : (0, \infty) \to (0, \infty)$ with $f(1) = 1$.
:::

If $f : (0, \infty) \to (0, \infty)$ is operator monotone, then $f/f(1)$ lies in $\mathcal{K}$ by part 1 of @lem:mmon-rules. So $\mathcal{K}$ holds all positive operator monotone functions up to a positive factor. The set $\mathcal{K}$ is convex: if $f, g \in \mathcal{K}$ and $0 \le s \le 1$, then $(1 - s)f + sg$ is operator monotone by part 1 of @lem:mmon-rules, it is positive, and its value at $1$ is $1$.

::: example ex:mmon-members (Members of $\mathcal{K}$)
The constant $1$ and the function $t$ lie in $\mathcal{K}$. So do $t^r$ for $0 \le r \le 1$ (part 3 of @prop:mmon-examples), $\tfrac12(1 + t)$, and $2t/(1 + t)$, which is $2$ times the function of @ex:psdm-t-over-1-plus-t. For $0 \le \lambda \le 1$ the function
$$ g_\lambda(t) = \frac{t}{\lambda + (1 - \lambda)t} $$
of @sec:mmon-opening lies in $\mathcal{K}$. Its denominator is at least $\min(1, t) > 0$, and $g_\lambda(1) = 1$. For $\lambda = 0$ it is $1$, and for $\lambda = 1$ it is $t$. For $0 < \lambda < 1$ it equals $(1 - \lambda)^{-1}\,t/(t + s)$ with $s = \lambda/(1 - \lambda) > 0$, and this function is operator monotone on $(-s, \infty)$ by part 2 of @prop:mmon-examples and part 1 of @lem:mmon-rules. The function $2t/(1 + t)$ is $g_{1/2}$.
:::

The next lemma is used several times in this section and the next.

::: lemma lem:mmon-zero (A zero of a monotone function) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f : (0, \infty) \to [0, \infty)$ be operator monotone. If $f(t_0) = 0$ for one point $t_0 > 0$, then $f(t) = 0$ for all $t > 0$.
:::

::: proof
The function $f$ is nondecreasing, so $0 \le f(t) \le f(t_0) = 0$ for $0 < t \le t_0$. By part 1 of @thm:mmon-concave with $n = 1$, the function $f$ is concave. Let $t > t_0$ and choose $s$ with $0 < s < t_0$. Then $t_0 = (1 - w)s + wt$ with $w = (t_0 - s)/(t - s)$, and $0 < w < 1$. Concavity gives
$$ 0 = f(t_0) \ge (1 - w)f(s) + wf(t) = wf(t) \ge 0 . $$
So $f(t) = 0$.
:::

## Bounds for the members

::: proposition prop:mmon-normalized-bounds (Bounds for the members of $\mathcal{K}$) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f \in \mathcal{K}$.

1. The function $f$ is continuous, nondecreasing and concave on $(0, \infty)$.
2. The function $f(t)/t$ is nonincreasing on $(0, \infty)$.
3. For all $t > 0$,
$$ \min(1, t) \le f(t) \le \max(1, t) . $$ {#eq:mmon-band}
4. Let $0 < a \le s \le t$. Then $0 \le f(t) - f(s) \le \max(1, 1/a)\,(t - s)$.
5. The function $t/f(t)$ lies in $\mathcal{K}$.
:::

::: proof
Part 1. The function $f$ is monotone of order $1$, so it is nondecreasing. By part 1 of @thm:mmon-concave, $f$ is continuous and operator concave, and concave in the case $n = 1$.

Part 2. Let $0 < s \le t$. Part 1 of @prop:mmon-transpose with $n = 1$, $A = s$ and $B = t$ gives $f(t)/t \le f(s)/s$.

Part 3. Let $t \ge 1$. Then $f(t) \ge f(1) = 1$ by part 1, and $f(t)/t \le f(1)/1 = 1$ by part 2. So $1 \le f(t) \le t$. Let $0 < t \le 1$. Then $f(t) \le f(1) = 1$, and $f(t)/t \ge f(1) = 1$. So $t \le f(t) \le 1$. In both cases this is @eq:mmon-band.

Part 4. The first inequality holds since $f$ is nondecreasing. Put $g(t) = f(t)/t$. By part 2, $g(t) \le g(s)$, so
$$ f(t) - f(s) = tg(t) - sg(s) \le tg(s) - sg(s) = (t - s)\frac{f(s)}{s} . $$
By part 3, $f(s)/s \le \max(1, s)/s = \max(1/s, 1) \le \max(1/a, 1)$.

Part 5. By part 2 of @prop:mmon-transpose, $t/f(t)$ is operator monotone. It is positive, and its value at $1$ is $1/f(1) = 1$.
:::

@fig:mmon-band shows the band @eq:mmon-band and some members of $\mathcal{K}$. All graphs pass through the point $(1, 1)$. On $(0, 1]$ they lie between the lines $t$ and $1$, and on $[1, \infty)$ between the lines $1$ and $t$. The constant $1$ and the function $t$ are the two edges of the band.

::: figure fig:mmon-band {fig=a17-mmon-band width=0.8}
The band $\min(1, t) \le f(t) \le \max(1, t)$ of @eq:mmon-band, shaded, with five members of $\mathcal{K}$ on $[0, 4]$: the functions $g_{3/4}(t) = 4t/(3 + t)$, $g_{1/2}(t) = 2t/(1 + t)$, $\sqrt t$, $\tfrac12(1 + t)$ and $g_{1/4}(t) = 4t/(1 + 3t)$. All of them pass through the point $(1, 1)$. The edges of the band are the members $1$ and $t$.
:::

Part 4 says that the members of $\mathcal{K}$ have a common Lipschitz constant on each interval $[a, \infty)$ with $a > 0$. This uniform bound is what makes $\mathcal{K}$ compact.

## Compactness

::: theorem thm:mmon-compact (Compactness of $\mathcal{K}$) {lean="none: Mathlib has no operator monotone functions as a class"}
1. Let $f_k \in \mathcal{K}$ for $k = 1, 2, 3, \dots$, and let the sequence $(f_k(q))$ converge for each positive rational number $q$. Then $(f_k(t))$ converges for each $t > 0$, and the limit $f(t) = \lim_k f_k(t)$ defines a function $f \in \mathcal{K}$.
2. Each sequence in $\mathcal{K}$ has a subsequence that converges at each point of $(0, \infty)$ to a function in $\mathcal{K}$.
:::

::: proof
Part 1. Let $t > 0$ and $\varepsilon > 0$. Put $a = t/2$ and $L = \max(1, 2/t)$. Choose a rational number $q$ with $q > a$ and $\lvert q - t \rvert < \varepsilon/(3L)$. Both $q$ and $t$ are at least $a$, so part 4 of @prop:mmon-normalized-bounds gives
$$ \lvert f_k(t) - f_k(q) \rvert \le L\lvert t - q \rvert < \varepsilon/3 \qquad \text{for every } k . $$
The sequence $(f_k(q))$ converges, so it is a Cauchy sequence (@prop:cpl-convergent-cauchy). So there is $N$ with $\lvert f_k(q) - f_l(q) \rvert < \varepsilon/3$ for all $k, l \ge N$. For these $k$ and $l$,
$$ \lvert f_k(t) - f_l(t) \rvert \le \lvert f_k(t) - f_k(q) \rvert + \lvert f_k(q) - f_l(q) \rvert + \lvert f_l(q) - f_l(t) \rvert < \varepsilon . $$
So $(f_k(t))$ is a Cauchy sequence, and it converges by @thm:cauchy-criterion.

Let $f(t)$ be the limit. Then $f(1) = 1$. Limits keep the inequalities @eq:mmon-band, so $f(t) \ge \min(1, t) > 0$. For each $n$, the function $f$ is monotone of order $n$ by part 2 of @lem:mmon-rules. So $f \in \mathcal{K}$.

Part 2. Let $(f_k)$ be a sequence in $\mathcal{K}$. The positive rational numbers form a countable set. We list them as $q_1, q_2, q_3, \dots$. By @eq:mmon-band, the sequence $(f_k(q_1))$ lies in the bounded interval $[\min(1, q_1), \max(1, q_1)]$. By @thm:bolzano-weierstrass it has a convergent subsequence. Let $S_1$ be the corresponding subsequence of $(f_k)$. In the same way, $S_1$ has a subsequence $S_2$ along which the values at $q_2$ converge. We continue, and obtain subsequences $S_1 \supseteq S_2 \supseteq S_3 \supseteq \cdots$, such that the values at $q_j$ converge along $S_j$.

Let $h_i$ be the $i$-th term of $S_i$. Then $(h_i)$ is a subsequence of $(f_k)$. For each $j$, the terms $h_j, h_{j + 1}, \dots$ form a subsequence of $S_j$. So $(h_i(q_j))$ converges by @prop:cpl-subsequence-limit. By part 1, $(h_i)$ converges at each point of $(0, \infty)$ to a function in $\mathcal{K}$.
:::

The convergence in @thm:mmon-compact is the convergence at each point. In @sec:mmon-loewner we put $\mathcal{K}$ into the space $\ell^2$ and see it there as a compact convex set in a metric space.

## Smooth members

Loewner's test and Kraus's test of @sec:mmon-derivatives need derivatives. A member of $\mathcal{K}$ has no derivatives a priori, beyond the one-sided derivatives of a concave function. We now approximate it by smooth members of $\mathcal{K}$. The method is an average of the functions $t \mapsto f(te^{-s})$ over small $s$. Each of them is operator monotone, since $t \mapsto e^{-s}t$ is a positive multiple of $t$.

For $\delta > 0$ let
$$ \varphi_\delta(s) = c_\delta(\delta^2 - s^2)^5 \quad (\lvert s \rvert \le \delta), \qquad \varphi_\delta(s) = 0 \quad (\lvert s \rvert > \delta) , $$ {#eq:mmon-bump}
where the number $c_\delta > 0$ makes $\int_{-\delta}^{\delta}\varphi_\delta(s)\,ds = 1$. Then $\varphi_\delta \ge 0$. We need that $\varphi_\delta$ has continuous derivatives of the orders $1$ to $4$ on $\mathbb{R}$. Put $p(s) = (\delta - s)^5(\delta + s)^5$. By the product rule, each derivative of $p$ of order $m \le 4$ is a sum of terms with a factor $(\delta - s)^{5 - i}(\delta + s)^{5 - (m - i)}$, where $0 \le i \le m$. Both exponents are at least $1$, so $p^{(m)}(\pm\delta) = 0$ for $m \le 4$. Now let $m \le 4$, and let $\varphi_\delta$ have the derivative $\varphi_\delta^{(m - 1)}$, equal to $p^{(m - 1)}$ on $[-\delta, \delta]$ and to $0$ outside. At $s = \delta$ the difference quotient of $\varphi_\delta^{(m - 1)}$ is $0$ from the right. From the left it tends to $p^{(m)}(\delta) = 0$. So $\varphi_\delta^{(m)}(\delta) = 0$, and in the same way at $-\delta$. By induction, $\varphi_\delta^{(m)}$ exists for $m \le 4$ and is continuous, since $p^{(m)}(\pm\delta) = 0$. Each $\varphi_\delta^{(m)}$ is bounded, since it is continuous and vanishes outside $[-\delta, \delta]$.

::: lemma lem:mmon-smooth (Smooth members of $\mathcal{K}$) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f \in \mathcal{K}$ and $\delta > 0$, and put
$$ F_\delta(t) = \int_{-\delta}^{\delta} f(te^{-s})\,\varphi_\delta(s)\,ds , \qquad f_\delta(t) = \frac{F_\delta(t)}{F_\delta(1)} \qquad (t > 0) . $$ {#eq:mmon-smoothing}
Then $f_\delta \in \mathcal{K}$, the function $f_\delta$ has a continuous second derivative on $(0, \infty)$, and $f_\delta(t) \to f(t)$ as $\delta \to 0$, for each $t > 0$.
:::

::: proof
Step 1: $f_\delta \in \mathcal{K}$. Fix $s$. The map $t \mapsto e^{-s}t$ sends $(0, \infty)$ onto $(0, \infty)$, so $t \mapsto f(te^{-s})$ is operator monotone on $(0, \infty)$ by part 4 of @lem:mmon-rules. So is $t \mapsto f(te^{-s})\varphi_\delta(s)$, by part 1, since $\varphi_\delta(s) \ge 0$. For fixed $t$ the integrand is continuous in $s$, since $f$ is continuous (part 1 of @prop:mmon-normalized-bounds). By @lem:mmon-integral, $F_\delta$ is operator monotone on $(0, \infty)$. For each $t > 0$ the continuous function $s \mapsto f(te^{-s})$ has a minimum $m_t > 0$ on $[-\delta, \delta]$, so $F_\delta(t) \ge m_t > 0$. So $f_\delta = F_\delta/F_\delta(1)$ lies in $\mathcal{K}$.

Step 2: smoothness. Put $E(u) = f(e^u)$ for $u \in \mathbb{R}$, a continuous function, and $G(x) = F_\delta(e^x)$. The substitution $u = x - s$ (@thm:substitution) gives
$$ G(x) = \int_{-\delta}^{\delta} E(x - s)\,\varphi_\delta(s)\,ds = \int_{x - \delta}^{x + \delta} E(u)\,\varphi_\delta(x - u)\,du . $$
Fix $x_0$, put $J = (x_0 - 1, x_0 + 1)$ and $[a, b] = [x_0 - 1 - \delta, x_0 + 1 + \delta]$. For $x \in J$ the function $u \mapsto \varphi_\delta(x - u)$ vanishes outside $[x - \delta, x + \delta] \subseteq [a, b]$. So for $x \in J$,
$$ G(x) = \int_a^b E(u)\,\varphi_\delta(x - u)\,du . $$
We apply @lem:tech-differentiate-under to $h(x, u) = E(u)\varphi_\delta(x - u)$ on $J \times [a, b]$. For fixed $u$ it is twice differentiable in $x$. The functions $h$ and $\dot h(x, u) = E(u)\varphi_\delta'(x - u)$ are continuous in $u$, and $\lvert \ddot h \rvert \le \max_{[a, b]}\lvert E \rvert \cdot \max\lvert \varphi_\delta'' \rvert$. So $G'(x) = \int_a^b E(u)\varphi_\delta'(x - u)\,du$. The same lemma with $\varphi_\delta'$ and then with $\varphi_\delta''$ in place of $\varphi_\delta$ shows that
$$ G''(x) = \int_a^b E(u)\,\varphi_\delta''(x - u)\,du $$
exists and that $G''$ is differentiable on $J$. Here the lemma uses the bounded derivatives $\varphi_\delta'''$ and $\varphi_\delta^{(4)}$. So $G''$ is continuous on $J$. The point $x_0$ was arbitrary, so $G$ has a continuous second derivative on $\mathbb{R}$. Then $F_\delta(t) = G(\log t)$ has a continuous second derivative on $(0, \infty)$ by the chain rule, and so has $f_\delta$.

Step 3: convergence. Fix $t > 0$. Since $\int_{-\delta}^{\delta}\varphi_\delta = 1$ and $\varphi_\delta \ge 0$,
$$ \lvert F_\delta(t) - f(t) \rvert = \Bigl\lvert \int_{-\delta}^{\delta}\bigl(f(te^{-s}) - f(t)\bigr)\varphi_\delta(s)\,ds \Bigr\rvert \le \max_{\lvert s \rvert \le \delta}\lvert f(te^{-s}) - f(t) \rvert . $$
The function $s \mapsto f(te^{-s})$ is continuous at $s = 0$, so the right side tends to $0$ as $\delta \to 0$. So $F_\delta(t) \to f(t)$, and $F_\delta(1) \to f(1) = 1$. Thus $f_\delta(t) \to f(t)$.
:::

The function $F_\delta$ is an average of the rescaled copies $t \mapsto f(te^{-s})$ of $f$, with the weight $\varphi_\delta(s)$. In the variable $x = \log t$ it is the usual smoothing of $E$ by the smooth bump $\varphi_\delta$. For $f(t) = t$ we get $F_\delta(t) = t\int_{-\delta}^{\delta} e^{-s}\varphi_\delta(s)\,ds$, a positive multiple of $t$, so $f_\delta(t) = t$.

::: check chk:mmon-compact
1. The function $1 + t$ is operator monotone and positive. Which positive multiple of it lies in $\mathcal{K}$?
2. For $f(t) = \sqrt t$ and $0 < a < 1$, find the smallest number $L$ with $\sqrt t - \sqrt s \le L(t - s)$ for all $t \ge s \ge a$. Compare it with the constant $\max(1, 1/a)$ of part 4 of @prop:mmon-normalized-bounds.
3. Check the two inequalities of @eq:mmon-band for $g_{1/4}(t) = 4t/(1 + 3t)$ at $t = 3$ and at $t = \tfrac13$.
:::
