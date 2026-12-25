---
title: Martingales bounded in L²
---

Chapter 2 builds the stochastic integral as an isometry into a space of martingales. This section makes that space a Hilbert space and computes its norm with the bracket.

Let $M$ be a continuous martingale with $\sup_t \mathbb{E}[M_t^2] < \infty$. Since $\mathbb{E}[M_t^+] \le (\mathbb{E}[M_t^2])^{1/2}$, @prop:ctm-convergence gives a limit $M_\infty = \lim_{t \to \infty} M_t$ almost surely. Doob's inequality (@prop:ctm-doob) gives $\mathbb{E}[\sup_{s \le t} M_s^2] \le 4 \, \mathbb{E}[M_t^2]$, and by monotone convergence
$$ \mathbb{E}\Big[\sup_{t \ge 0} M_t^2\Big] \le 4 \sup_t \mathbb{E}[M_t^2] < \infty . $$ {#eq:qvs-doob-infinity}
So $M_t \to M_\infty$ also in $L^2$, by dominated convergence, and $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$, since conditional expectation is continuous on $L^2$. As $M^2$ is a submartingale, $\mathbb{E}[M_t^2]$ increases to $\mathbb{E}[M_\infty^2]$.

::: definition def:qvs-h2 (Martingales bounded in L²)
The **space of martingales bounded in L²** is the space $\mathbb{H}^2$ of the continuous martingales $M$ with $M_0 = 0$ and $\sup_t \mathbb{E}[M_t^2] < \infty$, with the inner product and the norm
$$ (M, N)_{\mathbb{H}^2} = \mathbb{E}[M_\infty N_\infty] , \qquad \lVert M \rVert_{\mathbb{H}^2} = \big(\mathbb{E}[M_\infty^2]\big)^{1/2} . $$ {#eq:qvs-h2-norm}
:::

If $\lVert M \rVert_{\mathbb{H}^2} = 0$, then $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t] = 0$ for each $t$, and $M = 0$ by continuity. So @eq:qvs-h2-norm is an inner product.

::: theorem thm:qvs-h2-complete (The space is complete)
$\mathbb{H}^2$ is a Hilbert space.
:::

::: proof
Let $(M^n)$ be a Cauchy sequence in $\mathbb{H}^2$. By @eq:qvs-doob-infinity applied to $M^n - M^m$,
$$ \mathbb{E}\Big[\sup_t \lvert M^n_t - M^m_t \rvert^2\Big] \le 4 \, \lVert M^n - M^m \rVert_{\mathbb{H}^2}^2 \to 0 . $$
As in Step 1 of the proof of @thm:qvs-bracket, a subsequence $M^{n_k}$ converges almost surely uniformly on $[0, \infty)$ to a continuous adapted process $M$ with $M_0 = 0$, and by Fatou's lemma $\mathbb{E}[\sup_t \lvert M^n_t - M_t \rvert^2] \to 0$ as $n \to \infty$. Hence $M^n_t \to M_t$ in $L^2$ for each $t$. Passing to the limit in $\mathbb{E}[M^n_t \mid \mathcal{F}_s] = M^n_s$ shows that $M$ is a martingale. Since $\sup_t \lvert M_t \rvert \le \sup_t \lvert M_t - M^n_t \rvert + \sup_t \lvert M^n_t \rvert$, which is in $L^2$, $M$ is bounded in $L^2$, so $M \in \mathbb{H}^2$. Finally $M^n_\infty - M_\infty = \lim_t (M^n_t - M_t)$, so
$$ \lVert M^n - M \rVert_{\mathbb{H}^2}^2 \le \mathbb{E}\Big[\sup_t \lvert M^n_t - M_t \rvert^2\Big] \to 0 . $$
:::

The norm of $\mathbb{H}^2$ is the size of the end value. The next proposition reads it from the bracket, which is how Chapter 2 computes it.

::: proposition prop:qvs-h2-bracket (The norm and the bracket)
Let $M$ be a continuous local martingale with $M_0 \in L^2$. Then $M$ is a martingale bounded in $L^2$ if and only if $\mathbb{E}[\langle M \rangle_\infty] < \infty$. In that case $M - M_0 \in \mathbb{H}^2$, $\mathbb{E}[M_t^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_t]$ for each $t$, and
$$ \mathbb{E}[M_\infty^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_\infty] . $$ {#eq:qvs-h2-bracket}
:::

::: proof
Let $N = M - M_0$, and let $T_n$ be the times of @lem:qvs-reduce. By part 3 of @thm:qvs-bracket and the remark after its proof, $(N^{T_n})^2 - \langle M \rangle^{T_n}$ is a martingale with the start $0$, so
$$ \mathbb{E}\big[N_{T_n \wedge t}^2\big] = \mathbb{E}\big[\langle M \rangle_{T_n \wedge t}\big] . $$ {#eq:qvs-stopped-energy}
Let $\mathbb{E}[\langle M \rangle_\infty] < \infty$. Doob's inequality for the martingale $N^{T_n}$ and @eq:qvs-stopped-energy give $\mathbb{E}[\sup_{s \le t} N_{T_n \wedge s}^2] \le 4 \, \mathbb{E}[\langle M \rangle_\infty]$. Letting $n \to \infty$ and then $t \to \infty$, by monotone convergence, $Y = \sup_s \lvert N_s \rvert$ is in $L^2$. Now $\mathbb{E}[N_{T_n \wedge t} \mid \mathcal{F}_s] = N_{T_n \wedge s}$, and all these variables are bounded by $Y$, so conditional dominated convergence (@prop:cexp-convergence) makes $N$ a martingale. It is bounded in $L^2$ by $Y$, so $N \in \mathbb{H}^2$. In @eq:qvs-stopped-energy the left side tends to $\mathbb{E}[N_t^2]$ by dominated convergence and the right side to $\mathbb{E}[\langle M \rangle_t]$ by monotone convergence.

Conversely, let $M$ be a martingale bounded in $L^2$. Then so is $N$, and by optional stopping $N_{T_n \wedge t} = \mathbb{E}[N_t \mid \mathcal{F}_{T_n \wedge t}]$, so the conditional Jensen inequality and @eq:qvs-stopped-energy give $\mathbb{E}[\langle M \rangle_{T_n \wedge t}] \le \mathbb{E}[N_t^2] \le \sup_s \mathbb{E}[N_s^2]$. By monotone convergence $\mathbb{E}[\langle M \rangle_\infty] < \infty$.

In both cases $\mathbb{E}[N_t^2] = \mathbb{E}[\langle M \rangle_t]$. Since $\mathbb{E}[M_0 N_t] = \mathbb{E}\big[M_0 \, \mathbb{E}[N_t \mid \mathcal{F}_0]\big] = 0$, we get $\mathbb{E}[M_t^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_t]$, and @eq:qvs-h2-bracket follows as $t \to \infty$.
:::

For $M \in \mathbb{H}^2$ this reads $\lVert M \rVert_{\mathbb{H}^2}^2 = \mathbb{E}[\langle M \rangle_\infty]$. A Brownian motion is not in $\mathbb{H}^2$, since $\mathbb{E}[B_t^2] = t$ is unbounded, but a stopped one can be.

::: example ex:qvs-exit-h2 (Brownian motion stopped at the exit time)
Let $\tau = \inf\{t \ge 0 : \lvert B_t \rvert = 1\}$, the exit time of $(-1, 1)$, a stopping time by @prop:ctm-hitting-times. By @lem:qvs-stopped, $B^\tau$ is a continuous martingale, and it is bounded by $1$, so $B^\tau \in \mathbb{H}^2$. Also $(B^2 - t)^\tau = (B^\tau)^2 - \tau \wedge t$ is a martingale, so by uniqueness in @thm:qvs-bracket
$$ \langle B^\tau \rangle_t = \tau \wedge t , \qquad \langle B^\tau \rangle_\infty = \tau . $$
By @prop:qvs-h2-bracket, $\mathbb{E}[\tau \wedge t] = \mathbb{E}[B_{\tau \wedge t}^2] \le 1$, so $\mathbb{E}[\tau] \le 1$ by monotone convergence and $\tau < \infty$ almost surely. Then $\lvert B_\tau \rvert = 1$, and @eq:qvs-h2-bracket gives
$$ \mathbb{E}[\langle B^\tau \rangle_\infty] = \mathbb{E}[\tau] = \mathbb{E}[B_\tau^2] = 1 , $$
so $\lVert B^\tau \rVert_{\mathbb{H}^2} = 1$. This is the mean exit time $1$ that the program of P4, Chapter 12 found by simulation for $a = b = 1$ (@alg:ctm-exit).
:::

::: check chk:qvs-h2
1. Is the process $(B_{t \wedge 1})_{t \ge 0}$, a Brownian motion stopped at time $1$, in $\mathbb{H}^2$? If so, find its norm.
2. Let $\tau_a$ be the exit time of $(-a, a)$. Find $\mathbb{E}[\tau_a]$ and $\lVert B^{\tau_a} \rVert_{\mathbb{H}^2}$.
:::
