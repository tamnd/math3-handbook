---
title: Variation and stochastic integrals
---

P3 proves that almost surely the path has infinite total variation on every interval (@prop:brown-unbounded-variation). With the independence of the steps we get the exact growth of the sums. For $t \ge 0$ let
$$ V_n(t) = \sum_{1 \le k \le 2^n t} \big\lvert B_{k 2^{-n}} - B_{(k-1) 2^{-n}} \big\rvert . $$

::: proposition prop:bpth-infinite-variation (Growth of the variation sums) {lean="none: the limit of the variation sums needs the strong law along dyadic levels, a long argument that is not in Lean yet"}
Almost surely
$$ 2^{-n/2} \, V_n(t) \to \sqrt{\tfrac{2}{\pi}} \; t \qquad \text{for all } t \ge 0 . $$
In particular, almost surely the path has infinite total variation on every interval of positive length.
:::

::: proof
Let $t$ be a multiple of $2^{-m}$, and $n \ge m$. The $2^n t$ terms of $2^{-n/2} V_n(t)$ are $2^{-n} \lvert Z \rvert$ with independent variables $Z \sim N(0, 1)$. Now $\mathbb{E} \lvert Z \rvert = \sqrt{2/\pi}$ and $\operatorname{Var} \lvert Z \rvert = 1 - \frac2\pi$. So the sum has the mean $\sqrt{2/\pi} \, t$ and the variance $2^{-n} t (1 - \frac2\pi)$. By Chebyshev's inequality it differs from its mean by more than $\varepsilon$ with a probability of at most $2^{-n} t / \varepsilon^2$. These bounds have a finite sum over $n$, and the first Borel-Cantelli lemma gives the limit for this $t$.

Almost surely the limit holds for all dyadic $t$ at once. For any $t \ge 0$ and dyadic $r \le t \le r'$ we have $V_n(r) \le V_n(t) \le V_n(r')$. So all limits of subsequences of $2^{-n/2} V_n(t)$ lie between $\sqrt{2/\pi} \, r$ and $\sqrt{2/\pi} \, r'$. Let $r$ and $r'$ tend to $t$.

An interval contains dyadic times $r < r'$. The sums over the steps from $r$ to $r'$ are $V_n(r') - V_n(r)$, which grows like $2^{n/2} \sqrt{2/\pi} \, (r' - r)$ and is unbounded.
:::

The standard deviation of $V_n(1)$ is $\sqrt{1 - 2/\pi} \approx 0.60$ for every $n$, while the mean grows like $2^{n/2}$. This is why the five curves in @fig:bpth-variation come together.

::: figure fig:bpth-variation {fig=p4-bpth-variation width=1.0 panels=2}
The sums of the absolute increments on $[0, 1]$ for five simulated paths with $2^{20}$ steps, from the numpy seeds $1$ to $5$. (a) $V_n(1)$ on a logarithmic scale against $n$, with the line $\sqrt{2/\pi} \, 2^{n/2}$ dashed. (b) The quotient $2^{-n/2} V_n(1)$. For $n \ge 14$ all values lie between $0.791$ and $0.805$, and the limit is $0.7979$.
:::

What does this mean for integrals? For $f$ continuous and $\alpha$ of bounded variation, the Riemann-Stieltjes integral $\int f \, d\alpha$ of N3 (@def:bv-rs-integral) exists (@thm:bv-rs-exists). It is the limit of the sums $\sum_k f(x_k) (\alpha(t_k) - \alpha(t_{k-1}))$ for every choice of the points $x_k \in [t_{k-1}, t_k]$. The path of $B$ has infinite variation, and the simplest integral already fails.

::: example ex:bpth-stieltjes (The integral of B against B)
Let $t > 0$ and $t_k = k t 2^{-n}$, $0 \le k \le 2^n$, and write $\Delta_k = B_{t_k} - B_{t_{k-1}}$. Compare the sums with the left and the right ends,
$$ L_n = \sum_{k=1}^{2^n} B_{t_{k-1}} \Delta_k , \qquad R_n = \sum_{k=1}^{2^n} B_{t_k} \Delta_k . $$
Their sum is $\sum_k (B_{t_k}^2 - B_{t_{k-1}}^2) = B_t^2$, and their difference is $R_n - L_n = \sum_k \Delta_k^2 \to t$ almost surely (@thm:brown-quadratic-variation). So almost surely
$$ L_n \to \tfrac12 (B_t^2 - t) , \qquad R_n \to \tfrac12 (B_t^2 + t) . $$
The two limits are different, so almost surely $\int_0^t B \, dB$ does not exist as a Riemann-Stieltjes integral. The choice of the point matters, however fine the partition is.
:::

For a function $f$ with a continuous derivative the difficulty disappears. N3 (@thm:bv-parts) integrates by parts, and almost surely $\int_0^t f \, dB = f(t) B_t - \int_0^t B_s f'(s) \, ds$. The trouble starts when $f$ is as rough as $B$. P6 builds the integral of random functions against $B$. It uses the left ends, for which $L_n$ is a martingale in $t$ on the grid, and it replaces the variation by the quadratic variation, which is finite.

::: check chk:bpth-variation
1. Find $\lim_n 2^{-n/2} (V_n(3) - V_n(1))$, almost surely.
2. The path has the finite quadratic variation $t$ on $[0, t]$. Why does this force the variation to be infinite?
3. Compute $\mathbb{E}[L_n]$ and $\mathbb{E}[R_n]$.
:::
