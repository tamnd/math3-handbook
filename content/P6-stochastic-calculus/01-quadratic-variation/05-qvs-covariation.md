---
title: Covariation
---

Two processes move together or against each other. The sums of the products of their increments measure this, as the sums of squares measure the motion of one process. Since $xy = \frac14 \big((x + y)^2 - (x - y)^2\big)$, the brackets of $M + N$ and $M - N$ give the limit.

::: definition def:qvs-covariation (Covariation)
Let $M$ and $N$ be continuous local martingales. Their **quadratic covariation** is the process
$$ \langle M, N \rangle = \tfrac14 \big( \langle M + N \rangle - \langle M - N \rangle \big) . $$ {#eq:qvs-polarization}
:::

::: proposition prop:qvs-covariation-properties (Properties of the covariation)
Let $M$ and $N$ be continuous local martingales.

1. $\langle M, N \rangle$ is the only continuous adapted process of finite variation with the value $0$ at time $0$ such that $MN - \langle M, N \rangle$ is a continuous local martingale. If $M$ and $N$ are bounded martingales, then $MN - \langle M, N \rangle$ is a martingale.
2. For each $t$ and partitions $\pi_n$ of $[0, t]$ with mesh tending to $0$, the sums $\sum_k (M_{t_k \wedge s} - M_{t_{k-1} \wedge s})(N_{t_k \wedge s} - N_{t_{k-1} \wedge s})$ along $\pi_n$ tend to $\langle M, N \rangle_s$ in probability, uniformly in $s \le t$.
3. $\langle M, M \rangle = \langle M \rangle$, $\langle M, N \rangle = \langle N, M \rangle$, and $\langle M, N \rangle$ is linear in $M$ for fixed $N$.
:::

::: proof
By polarization, $MN - \langle M, N \rangle = \frac14 \big( (M + N)^2 - \langle M + N \rangle \big) - \frac14 \big( (M - N)^2 - \langle M - N \rangle \big)$, a difference of continuous local martingales, or of martingales in the bounded case (@thm:qvs-bracket). A difference of two increasing processes has finite variation. If $A$ is a second process with the properties of part 1, then $A - \langle M, N \rangle$ is a continuous local martingale of finite variation with the start $0$, so it is $0$ by @thm:qvs-fv-constant. Part 2 follows from the same identity for the increments and @eq:qvs-bracket-limit for $M + N$ and $M - N$. For part 3, symmetry is clear from @eq:qvs-polarization, $\langle M, M \rangle = \frac14 \langle 2M \rangle = \langle M \rangle$ by @exr:qvs-scaling, and linearity follows from part 2, since the sums in part 2 are linear in $M$ and limits in probability are linear (@exr:qvs-polarization).
:::

So $\langle M + N \rangle = \langle M \rangle + 2 \langle M, N \rangle + \langle N \rangle$, and the bracket behaves like a square. The covariation is a process of finite variation, so it defines a signed measure $d\langle M, N \rangle$ on each $[0, t]$ path by path, as in @sec:qvs-finite-variation. We write $\lvert d\langle M, N \rangle \rvert$ for the measure $dV$ of its variation process $V$. The next inequality bounds it by the two brackets, as the Cauchy-Schwarz inequality bounds an inner product.

::: theorem thm:qvs-kunita-watanabe (Kunita-Watanabe inequality)
Let $M$ and $N$ be continuous local martingales, and let $H$ and $K$ be processes whose paths are Borel functions. Then almost surely, for all $t \le \infty$,
$$ \int_0^t \lvert H_s K_s \rvert \, \lvert d\langle M, N \rangle_s \rvert \le \Big( \int_0^t H_s^2 \, d\langle M \rangle_s \Big)^{1/2} \Big( \int_0^t K_s^2 \, d\langle N \rangle_s \Big)^{1/2} . $$ {#eq:qvs-kunita-watanabe}
:::

This is the **Kunita-Watanabe inequality**.

::: proof
For a process $X$ write $X_{s, t} = X_t - X_s$. *Intervals.* For each rational $r$, $\langle M + rN \rangle = \langle M \rangle + 2r \langle M, N \rangle + r^2 \langle N \rangle$ is increasing. So outside one null set, for all rational $r$ and all rational $s < t$,
$$ \langle M \rangle_{s, t} + 2r \langle M, N \rangle_{s, t} + r^2 \langle N \rangle_{s, t} \ge 0 . $$
By continuity in $r$ this holds for all real $r$, so the discriminant of this quadratic in $r$ is not positive: $\lvert \langle M, N \rangle_{s, t} \rvert \le (\langle M \rangle_{s, t})^{1/2} (\langle N \rangle_{s, t})^{1/2}$. By continuity in $s$ and $t$ this holds for all real $s < t$. Fix $\omega$ outside the null set, and let $\mu = \lvert d\langle M, N \rangle \rvert$, $\alpha = d\langle M \rangle$ and $\beta = d\langle N \rangle$. For a partition $s = u_0 < \cdots < u_m = t$, the Cauchy-Schwarz inequality for sums gives
$$ \sum_i \lvert \langle M, N \rangle_{u_{i-1}, u_i} \rvert \le \sum_i \alpha((u_{i-1}, u_i])^{1/2} \beta((u_{i-1}, u_i])^{1/2} \le \alpha((s, t])^{1/2} \beta((s, t])^{1/2} . $$
The supremum over partitions is $\mu((s, t])$, so $\mu(I) \le \alpha(I)^{1/2} \beta(I)^{1/2}$ for each interval $I = (s, t]$.

*Borel sets.* For $\lambda > 0$ this gives $\mu(I) \le \rho(I)$, where $\rho = \frac12 (\lambda \alpha + \lambda^{-1} \beta)$, since $\sqrt{ab} \le \frac12 (\lambda a + \lambda^{-1} b)$. Both sides are additive, so $\mu(A) \le \rho(A)$ for each finite disjoint union $A$ of such intervals. The measure $\rho$ is the Lebesgue-Stieltjes measure of the continuous increasing function $\frac12 (\lambda \langle M \rangle + \lambda^{-1} \langle N \rangle)$, and it is finite on bounded intervals. So by part 3 of @thm:omeas-extension, $\rho$ is the extension of its restriction to the algebra of finite disjoint unions of intervals $(a, b]$, and $\rho(E)$ is the outer measure @eq:omeas-induced-outer built from that restriction. Hence, for a Borel set $E \subseteq (0, \infty)$ and $\varepsilon > 0$ there are such unions $A_1, A_2, \ldots$ that cover $E$ with $\sum_j \rho(A_j) \le \rho(E) + \varepsilon$. Then $\mu(E) \le \sum_j \mu(A_j) \le \rho(E) + \varepsilon$, so $\mu(E) \le \frac12 (\lambda \alpha(E) + \lambda^{-1} \beta(E))$ for every $\lambda > 0$. The minimum over $\lambda$ gives $\mu(E) \le \alpha(E)^{1/2} \beta(E)^{1/2}$; when $\alpha(E) = 0$ or $\beta(E) = 0$, let $\lambda \to \infty$ or $\lambda \to 0$.

*Functions.* Let $h = \sum_i c_i \mathbf{1}_{E_i}$ and $k = \sum_i d_i \mathbf{1}_{E_i}$ with disjoint Borel sets $E_i \subseteq (0, t]$ and $c_i, d_i \ge 0$. By the bound on sets and the Cauchy-Schwarz inequality,
$$ \int hk \, d\mu = \sum_i c_i d_i \, \mu(E_i) \le \sum_i c_i \alpha(E_i)^{1/2} \, d_i \beta(E_i)^{1/2} \le \Big( \int h^2 \, d\alpha \Big)^{1/2} \Big( \int k^2 \, d\beta \Big)^{1/2} . $$
Two simple functions can always be written over one family of disjoint sets. Choose simple functions $0 \le h_n \uparrow \lvert H(\omega) \rvert$ and $0 \le k_n \uparrow \lvert K(\omega) \rvert$ on $(0, t]$. By monotone convergence the three integrals converge, which proves @eq:qvs-kunita-watanabe for finite $t$; the point $0$ has measure $0$ for all three measures. Let $t \to \infty$ for $t = \infty$.
:::

With $H = K = 1$ the inequality says that the variation of $\langle M, N \rangle$ on $[0, t]$ is at most $(\langle M \rangle_t \langle N \rangle_t)^{1/2}$.

::: example ex:qvs-correlated (Correlated Brownian motions)
Let $B^1$ and $B^2$ be independent Brownian motions for the filtration: $(B^1, B^2)$ is a Brownian motion in $\mathbb{R}^2$, and $(B^1_t - B^1_s, B^2_t - B^2_s)$ is independent of $\mathcal{F}_s$ for $s < t$. Then $\langle B^1, B^2 \rangle = 0$ (@exr:qvs-independent). For $-1 \le \rho \le 1$ the process $W = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$ has independent Gaussian increments with the variance $(\rho^2 + 1 - \rho^2)(t - s) = t - s$, so it is a Brownian motion, and by linearity
$$ \langle W, B^1 \rangle_t = \rho \langle B^1 \rangle_t + \sqrt{1 - \rho^2} \, \langle B^2, B^1 \rangle_t = \rho t . $$
So the covariation of two Brownian motions can be any $\rho t$ with $\lvert \rho \rvert \le 1$, and the Kunita-Watanabe inequality with $H = K = 1$ says $\lvert \rho \rvert t \le t$. @exr:qvs-correlated asks for the details.
:::

@fig:qvs-covariation shows the case $\rho = 0.6$.

::: figure fig:qvs-covariation {fig=p6-qvs-covariation width=0.95 panels=2}
(a) Two Brownian paths $B^1$ and $W = 0.6 B^1 + 0.8 B^2$ on $[0, 1]$, which tend to move together. (b) The sums of the products of their increments along the partition into $1000$ equal pieces, as a function of $s$, and the covariation $0.6 s$ (dashed).
:::

::: check chk:qvs-covariation
1. Find $\langle B, 3B + 2 \rangle_t$ for a Brownian motion $B$.
2. If $\langle M \rangle_1 = 4$ and $\langle N \rangle_1 = 9$, how large can $\lvert \langle M, N \rangle_1 \rvert$ be?
:::
