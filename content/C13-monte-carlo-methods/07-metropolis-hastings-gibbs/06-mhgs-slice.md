---
title: Slice sampling
---

Data augmentation needs a joint law with simple conditional laws. For any density there is one: the uniform law on the region under its graph. The Gibbs sampler for this law is the slice sampler.

## The slice sampler

Let $f : E \to [0, \infty)$ be measurable with $0 < Z = \int f \, d\lambda < \infty$, and let $\pi = f/Z$. The program needs $f$ only, not $Z$. For $u > 0$, the *slice* at the level $u$ is $S(u) = \{z \in E : f(z) > u\}$. By Markov's inequality, $\lambda(S(u)) \le Z/u < \infty$.

::: definition def:mhgs-slice-sampler (Slice sampler) {lean="none: Mathlib has no slice sampler"}
The **slice sampler** for $f$ makes one step from $x$ with $f(x) > 0$ in two draws:

1. draw $U$ uniform on $(0, f(x))$;
2. draw $X'$ uniform on the slice $S(U)$, that is, from the law $\lambda(\cdot \cap S(U))/\lambda(S(U))$.
:::

The second draw needs $\lambda(S(U)) > 0$. This holds with probability $1$ when $X$ has the law $\pi$, as the proof below shows.

::: proposition prop:mhgs-slice-invariant (The slice sampler is reversible) {lean="none: Mathlib has no slice sampler"}
Let $\psi(x, u) = \mathbf{1}\{0 < u < f(x)\}/Z$ on $E \times (0, \infty)$, with respect to $\lambda \otimes \text{Leb}$. Then $\psi$ is a probability density with the $x$-marginal $\pi$, and the slice sampler is the data augmentation chain for $\pi$ with the augmentation $\psi$. So it is reversible with respect to $\pi$, and $\langle \varphi, P\varphi \rangle_\pi \ge 0$ for all $\varphi \in L^2(\pi)$.
:::

::: proof
By Tonelli's theorem, $\int_0^\infty \psi(x, u) \, du = f(x)/Z = \pi(x)$, so $\psi$ is a probability density with the $x$-marginal $\pi$. Its $u$-marginal is $\psi_U(u) = \lambda(S(u))/Z$. The set of $u$ with $\lambda(S(u)) = 0$ has $\psi_U = 0$, so it carries no mass under $\psi$. By @eq:mhgs-conditional, for $f(x) > 0$ the conditional density of $u$ given $x$ is $\psi(x, u)/\pi(x) = \mathbf{1}\{0 < u < f(x)\}/f(x)$, the uniform law on $(0, f(x))$. For $0 < \lambda(S(u)) < \infty$, the conditional density of $x$ given $u$ is $\psi(x, u)/\psi_U(u) = \mathbf{1}_{S(u)}(x)/\lambda(S(u))$, the uniform law on $S(u)$. So the two draws of @def:mhgs-slice-sampler are the two draws of @def:mhgs-data-augmentation, and @thm:mhgs-two-block gives the rest.
:::

## The exponential law

Let $f(x) = e^{-x}$ on $(0, \infty)$, so $\pi$ is the exponential law with the mean $1$. For $0 < u < 1$, the slice is $S(u) = (0, -\log u)$. From $x$, write $U = e^{-x} V$ with $V$ uniform on $(0, 1)$. Then $-\log U = x + T$ with $T = -\log V$, which has the law $\pi$. So one step is
$$ X' = W \, (x + T) , $$ {#eq:mhgs-slice-exp}
with $W$ uniform on $(0, 1)$ and independent of $T$ (@fig:mhgs-slice shows a step for another density). Hence $\mathbb{E}[X' \mid X = x] = (x + 1)/2$, and by induction $\mathbb{E}[X_k \mid X_0] = 1 + 2^{-k}(X_0 - 1)$. If $X_0$ has the law $\pi$, then $\operatorname{Cov}(X_0, X_k) = 2^{-k} \operatorname{Var}(X_0) = 2^{-k}$. The series of @eq:mhgs-gibbs-variance becomes $1 + 2 \sum_{k \ge 1} 2^{-k} = 3$. A path of $n$ steps is worth about $n/3$ independent draws.

::: figure fig:mhgs-slice {fig=c13-mhgs-slice width=0.85}
One step of the slice sampler for a density with two modes. From the current point $x$, the level $u$ is uniform on $(0, f(x))$. The slice $S(u)$, the thick segments on the axis, has two pieces, and the new point $x'$ is uniform on it. Here $x'$ lies in the other mode.
:::

The program runs $10^6$ steps of @eq:mhgs-slice-exp from $x = 1$ with the seed $(2026, 76)$. With $100$ batch means, the mean is $0.9985$ with a standard error of $0.0016$. The sample autocorrelations at the lags $1$, $2$ and $3$ are $0.497$, $0.248$ and $0.124$, against $0.5$, $0.25$ and $0.125$. Each has a standard error of about $0.002$, by the method of @sec:mhgs-data-augmentation. The batch means estimate of the asymptotic variance is $2.71$, with a standard error of about $0.39$, against $3$.

## Stepping out and shrinkage

In most problems the slice is not an interval that we can compute. Neal gave procedures for one coordinate that need only values of $f$ [@neal2003]. Fix a width $w > 0$ and a whole number $m \ge 1$.

1. *Stepping out.* Place an interval $(L, R)$ of length $w$ at random so that it contains $x$. Split $m - 1$ steps at random into $J$ steps to the left and $K$ to the right. Move $L$ to the left by $w$ while $f(L) > u$ and steps to the left remain, and move $R$ in the same way.
2. *Shrinkage.* Draw $x_1$ uniform on $(L, R)$. If $f(x_1) > u$, take $X' = x_1$. If not, replace $L$ by $x_1$ when $x_1 < x$, and $R$ by $x_1$ when $x_1 > x$, and draw again.

The new point lies in the slice, but it is not uniform on the slice, and it depends on $x$. Neal proves that the pair of procedures is reversible for the uniform law on $S(u)$ [@neal2003, Section 4.3 of the arXiv version]. We do not prove it here. Such a step still gives a $\pi$-reversible chain. Let $R_u$ be a kernel on $S(u)$ that is reversible for the uniform law there. Then $\pi(dx) P(x, dx') = Z^{-1} \int_0^\infty \mathbf{1}_{S(u)}(x) \, \lambda(dx) \, R_u(x, dx') \, du$, and for each $u$ the integrand is a symmetric measure. For the exponential law with $w = 1$, $m = 10$ and the same seed, the program gets the batch means estimate $5.48$ of the asymptotic variance. Its standard error is about $0.78$. This one value is high. Over the $30$ seeds $(2026, 76)$ to $(2026, 105)$, the estimates have the mean $3.96$ and the standard deviation $0.58$, so the mean has the standard error $0.11$. The sample autocorrelations of the path with the seed $(2026, 76)$ at the lags $1$, $2$ and $3$ are $0.598$, $0.360$ and $0.218$, close to $0.6^k$. A geometric decay with the ratio $0.6$ would give the asymptotic variance $(1 + 0.6)/(1 - 0.6) = 4$. The price of a step that needs no formula for the slice is a variance about $1.3$ times the value $3$ of the exact slice sampler. @fig:mhgs-autocorrelation compares the autocorrelations.

::: figure fig:mhgs-autocorrelation {fig=c13-mhgs-autocorrelation width=0.8}
Sample autocorrelations at the lags $0$ to $20$ of three chains with $10^5$ steps each. The filled dots are the Gibbs marginal for the bivariate normal with $\rho = 0.9$, and the hollow dots the exact slice sampler for the exponential law. The triangles are the slice sampler with stepping out and shrinkage. The solid and dashed curves are the exact values $0.81^k$ and $2^{-k}$ of the first two chains.
:::

::: check chk:mhgs-slice

1. For $f(x) = \mathbf{1}_{(0, 1)}(x)$, what does one step of the slice sampler do?
2. For $f(x) = e^{-x^2/2}$ on $\mathbb{R}$, what is the slice $S(u)$ for $0 < u < 1$?
3. Why must the level $u$ be drawn again at each step, and not kept fixed?
:::
