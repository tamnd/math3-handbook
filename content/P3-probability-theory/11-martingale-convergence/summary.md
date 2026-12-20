---
title: Summary
---

- Pólya's urn has a martingale fraction of red balls, and the fraction converges on each run to a random limit with a beta law (@prop:mconv-polya).
- A path that does not converge crosses an interval with rational end points infinitely often. The upcrossing inequality bounds the mean number of upcrossings of a submartingale (@thm:mconv-upcrossing).
- A submartingale bounded in $L^1$ converges almost surely to an integrable limit (@thm:mconv-doob), and so does each nonnegative supermartingale (@prop:mconv-supermartingale). The convergence need not hold in $L^1$ (@prop:mconv-not-l1). A critical branching process dies out, and $Z_n / m^n$ converges (@prop:mconv-branching).
- For a martingale, uniform integrability, convergence in $L^1$ and closure by an integrable variable are equivalent (@thm:mconv-ui). Bounded in $L^p$ with $p > 1$ gives convergence in $L^p$ (@prop:mconv-lp). Optional stopping holds when the stopped martingale is uniformly integrable (@prop:mconv-ui-stopping).
- $\mathbb{E}[X \mid \mathcal{F}_n] \to \mathbb{E}[X \mid \mathcal{F}_\infty]$ almost surely and in $L^1$ (@thm:mconv-levy-upward). Dyadic averages of an integrable function converge to it (@prop:mconv-dyadic), and $\mathbb{P}(A \mid \mathcal{F}_n) \to 1_A$ (@prop:mconv-levy-01), which contains Kolmogorov's 0-1 law.
- A backward martingale converges with no condition (@thm:mconv-backward), and this gives the strong law for i.i.d. variables with a finite mean, also in $L^1$ (@prop:mconv-slln).
- A product of independent nonnegative factors of mean $1$ is uniformly integrable or tends to $0$, by the product of the means of the square roots (@thm:mconv-kakutani). So two product laws with equivalent factors are equivalent or singular (@prop:mconv-kakutani-measures), and densities are limits of ratios on finite partitions (@prop:mconv-radon-nikodym).

## Symbols

| symbol | meaning |
| --- | --- |
| $R_n$, $B_n$, $M_n$ | the red and blue counts and the red fraction of Pólya's urn |
| $\beta_{r,b}$ | the beta density with the parameters $r$ and $b$ |
| $U_n[a, b]$ | the number of upcrossings of $[a, b]$ by time $n$ |
| $X_\infty$ | the almost sure limit of a martingale |
| $\mathcal{F}_\infty$ | the σ-algebra $\sigma\big(\bigcup_n \mathcal{F}_n\big)$ |
| $\mathcal{G}_\infty$ | the intersection $\bigcap_n \mathcal{G}_n$ of a decreasing sequence |
| $\mathcal{D}_n$ | the σ-algebra of the dyadic intervals of length $2^{-n}$ |
| $W_n$ | the normed branching process $Z_n / m^n$ |
| $L_n$ | the likelihood ratio of the first $n$ coordinates |
| $\rho_k$ | the mean $\mathbb{E}\sqrt{\xi_k}$, or $\int \sqrt{g_k} \, d\mu_k$ |
