---
title: Likelihood ratios and Kakutani's theorem
---

Let $X_1, X_2, \ldots$ be independent standard normal under a law $\mathbb{P}$. Under a second law $\mathbb{Q}$, let them be independent with $X_k$ normal with the mean $a_k$ and the variance $1$. The likelihood ratio
$$ L_n = \prod_{k=1}^n \frac{\varphi(X_k - a_k)}{\varphi(X_k)} = \exp\Big( \sum_{k=1}^n \big(a_k X_k - \tfrac12 a_k^2\big) \Big) $$ {#eq:mconv-gauss-ratio}
is a $\mathbb{P}$-martingale with the mean $1$, as in @exr:mart-likelihood, where $\varphi$ is the standard normal density. Under $\mathbb{P}$, $\log L_n$ is normal with the mean $-\frac12 s_n$ and the variance $s_n = \sum_{k \le n} a_k^2$. The Go function `Likelihood` draws $100\,000$ paths under $\mathbb{P}$ for two choices of $(a_k)$.

1. $a_k = 1/k$, seed $7$, $n = 1000$. Here $s_n = 1.6439$. The run gives the mean $-0.8291$ and the variance $1.6323$ of $\log L_n$, against $-0.8220$ and $1.6439$, and the sample mean $0.9885$ of $L_n$, close to $1$.
2. $a_k = \frac12$, seed $8$, $n = 100$. Here $s_n = 25$. The run gives the mean $-12.4934$ and the variance $24.91$ of $\log L_n$, against $-12.5$ and $25$. The sample mean of $L_n$ is $0.2814$, and for $n = 1000$ it is $3.6 \cdot 10^{-30}$.

In the first case $L_n$ settles at a positive random limit with the mean $1$. In the second case $L_n \to 0$, and the mean $1$ sits on paths too rare to draw. @fig:mconv-kakutani shows both. The square root decides which case occurs: $\mathbb{E}\sqrt{L_n} = e^{-s_n/8}$, which is $0.8142$ in the first case and $0.04394$ in the second, against the sample means $0.8103$ and $0.04143$.

::: figure fig:mconv-kakutani {fig=p3-mconv-kakutani width=1.0 panels=2}
Twenty paths of $\log L_n$ under $\mathbb{P}$, from numpy seed $9$. (a) $a_k = 1/k$: each path settles at a finite level. (b) $a_k = \frac12$: the paths follow the line $-n/8$ down, so $L_n \to 0$.
:::

::: theorem thm:mconv-kakutani (Kakutani's theorem on products) {lean="none: this library has not written the proof with the means of the square roots yet"}
Let $\xi_1, \xi_2, \ldots$ be independent with $\xi_k \ge 0$ and $\mathbb{E}[\xi_k] = 1$, let $M_n = \xi_1 \cdots \xi_n$, and let $\rho_k = \mathbb{E}\sqrt{\xi_k}$. Then $M_n \to M_\infty$ almost surely, and:

1. if $\prod_k \rho_k > 0$, then $(M_n)$ is uniformly integrable, $M_n \to M_\infty$ in $L^1$ and $\mathbb{E}[M_\infty] = 1$;
2. if $\prod_k \rho_k = 0$, then $M_\infty = 0$ almost surely.
:::

::: proof
$(M_n)$ is a nonnegative martingale (@prop:mart-examples), so it converges almost surely by @prop:mconv-supermartingale. By Jensen's inequality $\rho_k \le \sqrt{\mathbb{E}[\xi_k]} = 1$, so the products $\prod_{k \le n} \rho_k$ decrease to $\rho = \prod_k \rho_k$. Each $\rho_k > 0$, since $\xi_k \ge 0$ and $\mathbb{E}[\xi_k] = 1$, so $\xi_k$ is not almost surely $0$. Let $N_n = \prod_{k \le n} \sqrt{\xi_k} / \rho_k$. This is a nonnegative martingale by part 3 of @prop:mart-examples, with $\mathbb{E}[N_n^2] = \prod_{k \le n} \rho_k^{-2}$.

1. Now $\mathbb{E}[N_n^2] \le \rho^{-2}$, so by @prop:mconv-lp, $\mathbb{E}[\sup_n N_n^2] \le 4 \rho^{-2}$. Since $M_n = N_n^2 \prod_{k \le n} \rho_k^2 \le N_n^2$, the family $(M_n)$ is dominated by an integrable variable, and it is uniformly integrable (@prop:pexp-bounded-lp-ui). @thm:mconv-ui gives the convergence in $L^1$, so $\mathbb{E}[M_\infty] = \lim_n \mathbb{E}[M_n] = 1$.
2. $N_n$ converges almost surely to a finite limit by @prop:mconv-supermartingale. So $\sqrt{M_n} = N_n \prod_{k \le n} \rho_k \to 0$ almost surely.
:::

For the Gaussian ratios, $\xi_k = \varphi(X_k - a_k)/\varphi(X_k)$, and completing the square gives
$$ \rho_k = \int \sqrt{\varphi(x - a_k) \, \varphi(x)} \, dx = e^{-a_k^2 / 8} . $$
So $\prod_k \rho_k > 0$ exactly when $\sum_k a_k^2 < \infty$. The theorem then says what the two laws $\mathbb{P}$ and $\mathbb{Q}$ of the whole sequence have to do with each other.

::: proposition prop:mconv-kakutani-measures (Product laws are equivalent or singular) {lean="none: the proof needs the theorem of Kakutani, which this library has not proved yet"}
Let $\mathbb{P}$ and $\mathbb{Q}$ be two laws on $\mathbb{R}^{\mathbb{N}}$ under which the coordinates $X_k$ are independent, with the laws $\mu_k$ under $\mathbb{P}$ and $\nu_k$ under $\mathbb{Q}$. Suppose that $\nu_k = g_k \, \mu_k$ with a density $g_k > 0$, and let $\rho_k = \int \sqrt{g_k} \, d\mu_k$ and $L_n = \prod_{k \le n} g_k(X_k)$.

1. If $\prod_k \rho_k > 0$, then $\mathbb{Q} \ll \mathbb{P}$, with the density $L_\infty = \lim_n L_n$.
2. If $\prod_k \rho_k = 0$, then $\mathbb{Q} \perp \mathbb{P}$.
:::

::: proof
Let $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$. Under $\mathbb{P}$, the factors $\xi_k = g_k(X_k)$ are independent with $\mathbb{E}[\xi_k] = 1$ and $\mathbb{E}\sqrt{\xi_k} = \rho_k$. For $A \in \mathcal{F}_n$, $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[L_n ; A]$, since both sides are the product law of the first $n$ coordinates. This identity also makes $(L_n)$ a martingale for $(\mathcal{F}_n)$ under $\mathbb{P}$, since $\mathbb{E}_{\mathbb{P}}[L_{n+1} ; A] = \mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[L_n ; A]$ for $A \in \mathcal{F}_n$.

1. By @thm:mconv-kakutani, $L_n \to L_\infty$ in $L^1(\mathbb{P})$, so $L_n = \mathbb{E}_{\mathbb{P}}[L_\infty \mid \mathcal{F}_n]$ by @thm:mconv-ui. So $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[L_\infty ; A]$ for $A$ in the π-system $\bigcup_n \mathcal{F}_n$. Both sides are probability measures in $A$, so they agree on the product σ-algebra (N6, @thm:salg-pi-lambda).
2. By @thm:mconv-kakutani, $L_n \to 0$ $\mathbb{P}$-almost surely. Under $\mathbb{Q}$, the factors $1/g_k(X_k)$ are independent with the mean $\int g_k^{-1} \, d\nu_k = 1$ and $\int g_k^{-1/2} \, d\nu_k = \rho_k$. So $1/L_n \to 0$ $\mathbb{Q}$-almost surely, by the theorem again. The event $\{L_n \to 0\}$ has the probability $1$ under $\mathbb{P}$ and $0$ under $\mathbb{Q}$.
:::

This is **Kakutani's dichotomy** [@kakutani1948]: two product laws with equivalent factors are either equivalent or singular, with nothing between. For the Gaussian shifts, $\mathbb{Q} \ll \mathbb{P}$ when $\sum_k a_k^2 < \infty$, and then also $\mathbb{P} \ll \mathbb{Q}$ by symmetry. When $\sum_k a_k^2 = \infty$, the two laws live on disjoint sets of sequences, and a test that sees the whole sequence tells them apart with no error. In the first case no test can do so, however long the sequence.

## The Radon-Nikodym theorem by martingales

The density $L_\infty$ of case 1 is a limit of densities on finite σ-algebras. The same idea proves the Radon-Nikodym theorem (N6, @thm:radn-radon-nikodym) when the σ-algebra is generated by a sequence of finite partitions, as the Borel σ-algebra of $[0, 1)$ is by the dyadic intervals.

::: proposition prop:mconv-radon-nikodym (Radon-Nikodym by martingales) {lean="none: Mathlib has the theorem of Radon and Nikodym, but this library has not written the proof by martingales on finite partitions yet"}
Let $\mathbb{P}$ and $\mathbb{Q}$ be probability measures on $(\Omega, \mathcal{F})$ with $\mathbb{Q} \ll \mathbb{P}$. Let $\mathcal{F} = \sigma\big(\bigcup_n \mathcal{F}_n\big)$, where $\mathcal{F}_n$ is generated by a finite partition $\pi_n$ and $\pi_{n+1}$ refines $\pi_n$. Let $X_n = \mathbb{Q}(A)/\mathbb{P}(A)$ on each block $A \in \pi_n$ with $\mathbb{P}(A) > 0$, and $X_n = 0$ on the other blocks. Then $X_n$ converges $\mathbb{P}$-almost surely and in $L^1(\mathbb{P})$ to a limit $X_\infty$, and $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[X_\infty ; A]$ for each $A \in \mathcal{F}$.
:::

::: proof
For a block $A \in \pi_n$, $\mathbb{E}_{\mathbb{P}}[X_n ; A] = \mathbb{Q}(A)$. This holds also when $\mathbb{P}(A) = 0$, since then $\mathbb{Q}(A) = 0$. Each $A \in \mathcal{F}_n$ is a finite union of blocks, so $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[X_n ; A]$ for $A \in \mathcal{F}_n$. For $A \in \mathcal{F}_n \subseteq \mathcal{F}_{n+1}$ this gives $\mathbb{E}[X_{n+1} ; A] = \mathbb{E}[X_n ; A]$, so $(X_n)$ is a $\mathbb{P}$-martingale.

Let $\varepsilon > 0$, and take $\delta$ from N6, @thm:radn-epsilon-delta, so that $\mathbb{P}(A) < \delta$ gives $\mathbb{Q}(A) < \varepsilon$. By Markov's inequality, $\mathbb{P}(X_n > K) \le \mathbb{E}[X_n] / K = 1/K$. For $K > 1/\delta$, the event $\{X_n > K\}$ is in $\mathcal{F}_n$, so $\mathbb{E}[X_n ; X_n > K] = \mathbb{Q}(X_n > K) < \varepsilon$ for each $n$. So $(X_n)$ is uniformly integrable. By @thm:mconv-ui, it converges almost surely and in $L^1$, and $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$. So $\mathbb{Q}(A) = \mathbb{E}_{\mathbb{P}}[X_\infty ; A]$ on the π-system $\bigcup_n \mathcal{F}_n$, and the π-λ theorem (N6, @thm:salg-pi-lambda) extends this to $\mathcal{F}$.
:::

The proof computes the density: $X_n$ is a ratio of two numbers, and the theorem says that these ratios converge. For $\mathbb{P}$ the Lebesgue measure on $[0, 1)$ and dyadic partitions, $X_n$ is the slope of the distribution function of $\mathbb{Q}$ over a dyadic interval.

::: check chk:mconv-likelihood
1. Find $\rho_k$ for $\mu_k$ a fair coin on $\{0, 1\}$ and $\nu_k$ a coin with $\nu_k(\{1\}) = \frac12 + \varepsilon_k$.
2. Let $\mu_k = \nu_k$ for each $k$. What are $L_n$ and $L_\infty$?
3. In case 2 of @thm:mconv-kakutani, the mean of $M_n$ is $1$ for each $n$. Why does this not contradict $M_\infty = 0$?
:::
