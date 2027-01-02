---
title: The central limit theorem for chains
---

Harris's theorem gives the rate at which the law of $X_n$ approaches $\pi$. This section gives the size of the error of the chain average, through the Poisson equation of @sec:drmc-poisson and the martingale central limit theorem of @sec:drmc-martingale-clt.

::: definition def:drmc-asymptotic-variance (Asymptotic variance) {lean="none: not in Mathlib; Mathlib has no asymptotic variance of a chain"}
Let $\pi$ be an invariant probability of $P$ and let $f$ be measurable with $\pi(f^2) < \infty$. Under $\mathbb{P}_\pi$, put $\gamma_k = \operatorname{Cov}(f(X_0), f(X_k))$. If $\sum_{k \ge 1} |\gamma_k| < \infty$, the **asymptotic variance** of $f$ is
$$ \sigma^2_\infty(f) = \gamma_0 + 2 \sum_{k \ge 1} \gamma_k . $$
:::

This is the [[asymptotic-variance-chain|asymptotic variance of a chain average]]. Under $\mathbb{P}_\pi$ the chain is stationary, and
$$ \operatorname{Var}\Bigl( \frac{1}{\sqrt n} \sum_{k=0}^{n-1} f(X_k) \Bigr) = \gamma_0 + 2 \sum_{k=1}^{n-1} \Bigl( 1 - \frac{k}{n} \Bigr) \gamma_k \to \sigma^2_\infty(f) $$
by dominated convergence for series. So $\sigma^2_\infty(f)$ is the limit of $n$ times the variance of the chain average. By @eq:drmc-variance-series and the remark after it, $\sigma^2_\infty(f) = \pi(g^2 - (Pg)^2)$ under the hypotheses of @prop:drmc-poisson-solution with $\theta \le 1/2$.

::: theorem thm:drmc-chain-clt (Central limit theorem for geometrically ergodic chains) {lean="none: not in Mathlib; Mathlib has no central limit theorem for Markov chains"}
Let $P$ satisfy the geometric drift condition with $V$, $\gamma \in (0, 1)$ and $K > 0$, let every level set of $V$ be small, and let $\pi$ be the invariant probability. Let $f$ be measurable with $|f| \le c(1 + V^{1/4})$ for a constant $c \ge 0$, and let $\mu$ be a law with $\mu(V) < \infty$. Then under $\mathbb{P}_\mu$,
$$ \frac{1}{\sqrt n} \sum_{k=0}^{n-1} \bigl( f(X_k) - \pi(f) \bigr) \Rightarrow \mathcal{N}\bigl( 0, \sigma^2_\infty(f) \bigr) , \qquad \sigma^2_\infty(f) = \pi\bigl( g^2 - (Pg)^2 \bigr) , $$ {#eq:drmc-chain-clt}
where $g$ is the solution of the Poisson equation of @prop:drmc-poisson-solution.
:::

::: proof
*Plan.* (i) The Poisson equation writes the sum as a sum of martingale differences $\xi_k = g(X_k) - Pg(X_{k-1})$ plus two boundary terms. (ii) The boundary terms are bounded in $L^1$, so they vanish after the division by $\sqrt n$. (iii) The conditional variances are $h(X_{k-1})$ with $h = Pg^2 - (Pg)^2$, and their average tends to $\pi(h)$ in $L^2$ by the geometric rate for $V^{1/2}$. (iv) Lindeberg's condition follows from a bound on $\mathbb{E}\xi_k^4$, and @thm:drmc-martingale-clt finishes.

*Tools.* For $k \ge 0$, @eq:drmc-iterated-drift gives $\mathbb{E}_\mu V(X_k) = \mu(P^k V) \le \gamma^k \mu(V) + K/(1 - \gamma) \le B$, with $B = \mu(V) + K/(1 - \gamma)$. Let $\mathcal{F}_k = \sigma(X_0, \ldots, X_k)$. Part 3 of @prop:mkv-kernel-compose gives $\mathbb{E}_\mu[\varphi(X_{k+j}) \mid \mathcal{F}_k] = P^j\varphi(X_k)$ for bounded $\varphi$ and $j \ge 0$. It extends to measurable $\varphi \ge 0$ with $\mathbb{E}_\mu\varphi(X_{k+j}) < \infty$, by part 1 of @prop:cexp-convergence applied to $\varphi \wedge M$, and then by linearity to $\varphi$ with $\mathbb{E}_\mu|\varphi(X_{k+j})| < \infty$.

*Step 1: the decomposition.* By @prop:drmc-poisson-solution with $\theta = 1/4$, $g = \sum_n P^n \bar f$ solves @eq:drmc-poisson and $|g| \le c_1(1 + V^{1/4})$ for a constant $c_1$. Let $\xi_k = g(X_k) - Pg(X_{k-1})$ for $k \ge 1$. Then
$$ \sum_{k=0}^{n-1} \bar f(X_k) = \sum_{k=0}^{n-1} \bigl( g(X_k) - Pg(X_k) \bigr) = \sum_{k=1}^n \xi_k + g(X_0) - g(X_n) . $$
Since $|g(X_k)| \le c_1(1 + V^{1/4}(X_k))$ and $V^{1/4} \le 1 + V$, $\mathbb{E}_\mu|g(X_k)| \le c_1(2 + B)$, and the tool above gives $\mathbb{E}_\mu[g(X_k) \mid \mathcal{F}_{k-1}] = Pg(X_{k-1})$. So $(\xi_k)$ is a martingale difference sequence for $(\mathcal{F}_k)$.

*Step 2: the boundary.* $\mathbb{E}_\mu|g(X_0) - g(X_n)| \le 2c_1(2 + B)$, so $(g(X_0) - g(X_n))/\sqrt n \to 0$ in $L^1$, hence in probability. By @thm:wconv-slutsky it is enough to show $\frac{1}{\sqrt n}\sum_{k \le n} \xi_k \Rightarrow \mathcal{N}(0, \sigma^2_\infty(f))$.

*Step 3: the conditional variances.* Expand the square and use the tool: $v_k = \mathbb{E}_\mu[\xi_k^2 \mid \mathcal{F}_{k-1}] = h(X_{k-1})$ with $h = P(g^2) - (Pg)^2$. Now $g^2 \le 2c_1^2(1 + V^{1/2})$, and by @prop:drmc-sqrt-drift, $PV^{1/2} \le V^{1/2} + K^{1/2}$. So $0 \le h \le P(g^2) \le c_2(1 + W)$ with $W = V^{1/2}$ and $c_2 = 2c_1^2(1 + K^{1/2})$. Since $\pi P = \pi$, $\pi(h) = \pi(g^2) - \pi((Pg)^2)$, and we call this number $\sigma^2$. Let $\bar h = h - \sigma^2$, so that $|\bar h| \le c_3(1 + W)$ with $c_3 = c_2 + \sigma^2$.

As in the proof of @prop:drmc-poisson-solution with $\theta = 1/2$, @cor:drmc-m-step for $W$ gives $m \ge 1$, $\beta > 0$, $\bar\alpha_m < 1$ and a constant $D$ with $|P^j \bar h| \le D r^j (1 + W)$ for $j \ge 0$, where $r = \bar\alpha_m^{1/m}$; here $\bar\alpha_m^{\lfloor j/m \rfloor} \le r^j/\bar\alpha_m$. For $j \ge 1$ the tool and the tower rule give
$$ \bigl| \mathbb{E}_\mu[\bar h(X_k) \bar h(X_{k+j})] \bigr| = \bigl| \mathbb{E}_\mu[\bar h(X_k) P^j \bar h(X_k)] \bigr| \le D r^j c_3 \, \mathbb{E}_\mu\bigl[ (1 + W(X_k))^2 \bigr] \le 2 D r^j c_3 (1 + B) , $$
since $(1 + W)^2 \le 2 + 2W^2 = 2 + 2V$. Also $\mathbb{E}_\mu \bar h(X_k)^2 \le 2c_3^2(1 + B)$. Expand the square of the sum:
$$ \mathbb{E}_\mu\Bigl[ \Bigl( \sum_{k=0}^{n-1} \bar h(X_k) \Bigr)^2 \Bigr] \le 2c_3(1 + B) \Bigl( c_3 + \frac{2Dr}{1 - r} \Bigr) n . $$
Divide by $n^2$. So $\frac1n \sum_{k=1}^n v_k = \frac1n \sum_{k=0}^{n-1} h(X_k) \to \sigma^2$ in $L^2$, hence in probability. This is condition 1 of @thm:drmc-martingale-clt.

*Step 4: Lindeberg's condition.* Since $(a + b)^4 \le 8(a^4 + b^4)$ and $(1 + V^{1/4})^4 \le 8(1 + V)$, we have $g^4 \le 8c_1^4(1 + V)$. By Jensen's inequality for $P(x, \cdot)$ (@thm:cexp-conditional-jensen with the trivial $\sigma$-field), $(Pg)^4 \le P(g^4)$, and $\mathbb{E}_\mu[P(g^4)(X_{k-1})] = \mathbb{E}_\mu g^4(X_k)$ by the tool. Hence
$$ \mathbb{E}_\mu\xi_k^4 \le 8 \bigl( \mathbb{E}_\mu g^4(X_k) + \mathbb{E}_\mu g^4(X_k) \bigr) \le 128 c_1^4 (1 + B) . $$
On $\{|\xi_k| > \varepsilon\sqrt n\}$ we have $\xi_k^2 \le \xi_k^4/(\varepsilon^2 n)$, so
$$ \frac1n \sum_{k=1}^n \mathbb{E}_\mu\bigl[ \xi_k^2 \mathbf{1}_{\{|\xi_k| > \varepsilon\sqrt n\}} \bigr] \le \frac{128 c_1^4 (1 + B)}{\varepsilon^2 n} \to 0 . $$
The left side is the mean of the conditional sum in condition 2 of @thm:drmc-martingale-clt, so that condition holds by Markov's inequality. Also $\mathbb{E}_\mu\xi_k^2 < \infty$, and @thm:drmc-martingale-clt gives $\frac{1}{\sqrt n}\sum_{k \le n} \xi_k \Rightarrow \mathcal{N}(0, \sigma^2)$. Finally $\sigma^2 = \pi(g^2 - (Pg)^2) = \sigma^2_\infty(f)$ by Part 4 of @prop:drmc-poisson-solution and the remark after it.
:::

The hypothesis $|f| \le c(1 + V^{1/4})$ comes from the fourth moments in Step 4. The literature needs only $f^2 \le V$, with a finer bound on the conditional variances. Jones states such a theorem under a geometric drift [@jones2004, Theorem 1], and so do Roberts and Rosenthal [@robertsrosenthal2004, Theorem 28]. Glynn and Meyn prove a functional form with the Poisson equation [@glynnmeyn1996, Theorem 4.2]. On a countable space, P4 proves a central limit theorem with regeneration, with the variance $s^2/\mathbb{E}_x\tau_x^+$ (@thm:renw-chain-clt). When both theorems apply, the two variances agree, since a weak limit is unique.

## Two checks by simulation

*AR(1).* For $f(x) = x$ the bound $|f| \le c(1 + V^{1/4})$ fails for $V = 1 + x^2$, so take $V(x) = 1 + x^4$. Then $PV(x) = 1 + \rho^4 x^4 + 6\rho^2 s^2 x^2 + 3s^4$, and $6\rho^2 s^2 x^2 \le \delta x^4 + 9\rho^4 s^4/\delta$ with $\delta = (1 - \rho^4)/2$. So the drift holds with $\gamma = (1 + \rho^4)/2$ and $K = 1 + 3s^4 + 18\rho^4 s^4/(1 - \rho^4)$. The level sets are intervals, small by @prop:gssc-ar1-small. The theorem gives the variance $(1 + \rho)/(1 - \rho) = 19$ for $\rho = 0.9$. The program ran $10^4$ chains of length $n = 1000$ from $\pi$, with the seed $(2026, 88)$. The sample variance of $\sqrt n$ times the average is $18.81$. The exact variance for $n = 1000$ is $1 + 2\sum_{1 \le k < n}(1 - k/n)\rho^k = 18.82$, and the standard error of the estimate is about $19\sqrt{2/10^4} = 0.27$. @fig:drmc-clt shows the histogram.

*Random walk Metropolis.* For $\pi = \mathcal{N}(0, 1)$ with the uniform step on $[-1, 1]$, @thm:drmc-rwm-geometric gives the hypotheses with $V(x) = e^{|x|/2}$, and $|x| \le 8(1 + e^{|x|/8})$. The grid value of @sec:drmc-poisson is $\sigma^2_\infty = 16.26$. Batch means from ten chains of length $10^6$, with the seeds $(2026, 860)$ to $(2026, 869)$, give $16.33$, and the spread of the ten runs gives the standard error $0.14$. The theory of Section 8.9 gives the standard error $16.26\sqrt{2 \cdot 1000/10^6}/\sqrt{10} = 0.23$; a standard error from $10$ runs is itself uncertain. The difference $0.07$ from the grid value is small against either. Section 8.9 explains this estimate.

::: figure fig:drmc-clt {fig=c13-drmc-clt width=0.85}
Histogram of $\sqrt n$ times the chain average of $f(x) = x$ for AR(1) with $\rho = 0.9$, over $10^4$ chains of length $n = 1000$ started from $\pi$. Solid: the density of $\mathcal{N}(0, 19)$ from @thm:drmc-chain-clt. Dashed: the density of $\mathcal{N}(0, 1)$, which an analysis that treats the draws as independent would use. The histogram is from another run than the check below, drawn by the figure program with its own random numbers; its sample variance is $18.53$.
:::

::: check chk:drmc-chain-clt

1. For the AR(1) chain with $\rho = -0.5$ and $f(x) = x$, what is $\sigma^2_\infty(f)$?
2. In Step 1, why is the boundary term $g(X_0) - g(X_n)$ and not $g(X_0) - g(X_{n-1})$?
3. Which step of the proof fails if $\mu(V) = \infty$?
:::
