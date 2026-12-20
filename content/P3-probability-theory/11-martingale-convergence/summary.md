---
title: Summary
---

- Pólya's urn has a martingale fraction of red balls, and the fraction converges on each run to a random limit with a beta law (@prop:mconv-polya).
- A path that does not converge crosses an interval with rational end points infinitely often. The upcrossing inequality bounds the mean number of upcrossings of a submartingale (@thm:mconv-upcrossing).
- A submartingale bounded in $L^1$ converges almost surely to an integrable limit (@thm:mconv-doob), and so does each nonnegative supermartingale (@prop:mconv-supermartingale). The convergence need not hold in $L^1$ (@prop:mconv-not-l1). A branching process with $m \le 1$ and $p_1 < 1$ dies out, and $Z_n / m^n$ converges (@prop:mconv-branching).
- For a martingale, uniform integrability, convergence in $L^1$ and closure by an integrable variable are equivalent (@thm:mconv-ui). Bounded in $L^p$ with $p > 1$ gives convergence in $L^p$ (@prop:mconv-lp). Optional stopping holds when the stopped martingale is uniformly integrable (@prop:mconv-ui-stopping).
- $\mathbb{E}[X \mid \mathcal{F}_n] \to \mathbb{E}[X \mid \mathcal{F}_\infty]$ almost surely and in $L^1$ (@thm:mconv-levy-upward). Dyadic averages of an integrable function converge to it (@prop:mconv-dyadic), and $\mathbb{P}(A \mid \mathcal{F}_n) \to 1_A$ (@prop:mconv-levy-01), which contains Kolmogorov's 0-1 law.
- A backward martingale converges with no condition (@thm:mconv-backward), and this gives the strong law for i.i.d. variables with a finite mean, also in $L^1$ (@prop:mconv-slln).
- A product of independent nonnegative factors of mean $1$ is uniformly integrable or tends to $0$, by the product of the means of the square roots (@thm:mconv-kakutani). So two product laws with equivalent factors are equivalent or singular (@prop:mconv-kakutani-measures), and densities are limits of ratios on finite partitions (@prop:mconv-radon-nikodym).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R_n$ | the number of red balls in Pólya's urn | @sec:mconv-polya |
| $B_n$ | the number of blue balls in Pólya's urn | @sec:mconv-zero-one |
| $M_n$ | the fraction of red balls in Pólya's urn | @sec:mconv-polya |
| $\beta_{r,b}$ | the beta density with the parameters $r$ and $b$ | @sec:mconv-polya |
| $\Theta$ | the random bias whose law is $\beta_{r,b}$ | @sec:mconv-polya |
| $U_n[a, b]$ | the number of upcrossings of $[a, b]$ by time $n$ | @sec:mconv-upcrossings |
| $\sigma_j$, $\tau_j$ | the times at which the $j$-th trade starts and ends | @sec:mconv-upcrossings |
| $H_k$, $(H \cdot X)_n$ | the holding at time $k$ and the gain of the trades | @sec:mconv-upcrossings |
| $X_\infty$ | the almost sure limit of a martingale | @sec:mconv-doob |
| $\mathcal{F}_\infty$ | the σ-algebra $\sigma\big(\bigcup_n \mathcal{F}_n\big)$ | @sec:mconv-levy-upward |
| $\mathcal{G}_n$ | a decreasing sequence of σ-algebras | @sec:mconv-backward |
| $\mathcal{G}_\infty$ | the intersection of the σ-algebras $\mathcal{G}_n$ | @sec:mconv-backward |
| $\mathcal{D}_n$ | the σ-algebra of the dyadic intervals of length $2^{-n}$ | @sec:mconv-levy-upward |
| $Z_n$, $m$ | the size of a branching process and the mean number of children | @sec:mconv-doob |
| $W_n$ | the normed branching process $Z_n / m^n$ | @sec:mconv-doob |
| $L_n$ | the likelihood ratio of the first $n$ coordinates | @sec:mconv-likelihood |
| $\xi_k$ | independent factors $\ge 0$ of mean $1$, as $g_k(X_k)$ | @sec:mconv-likelihood |
| $\rho_k$ | the mean $\mathbb{E}\sqrt{\xi_k}$, or $\int \sqrt{g_k} \, d\mu_k$ | @sec:mconv-likelihood |
