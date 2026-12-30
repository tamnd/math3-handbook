---
title: Kernels and invariant measures
---

Let $(E, \mathcal{E})$ be a measurable space, the *state space*. A [[markov-kernel|Markov kernel]] $P$ on $E$ gives a probability $P(x, \cdot)$ on $\mathcal{E}$ for each $x \in E$, and $x \mapsto P(x, B)$ is measurable for each $B \in \mathcal{E}$ (@def:mkv-kernel). A kernel acts on bounded measurable functions by $Pf(x) = \int f(y) \, P(x, dy)$ and on measures by $\mu P(B) = \int P(x, B) \, \mu(dx)$. The kernel $P^n$ is the $n$-fold product, with $P^0(x, \cdot) = \delta_x$. By @prop:mkv-kernel-compose, these operations obey the rules of matrices: $(PQ)f = P(Qf)$, $\mu(PQ) = (\mu P)Q$ and $\int Pf \, d\mu = \int f \, d(\mu P)$.

For an initial law $\mu$, @thm:mkv-ionescu-tulcea gives one probability $\mathbb{P}_\mu$ on the path space $\Omega = E^{\mathbb{N}}$ under which the coordinates $X_0, X_1, \ldots$ form a chain with the kernel $P$ and $X_0 \sim \mu$. This is the [[canonical-markov-chain|canonical chain]] (@def:mkv-canonical). We write $\mathbb{P}_x$ for $\mathbb{P}_{\delta_x}$, and $\mathbb{E}_\mu$, $\mathbb{E}_x$ for the means. Then $X_n$ has the law $\mu P^n$ under $\mathbb{P}_\mu$. The finite-dimensional laws are those of @eq:mkv-fdd.

For a set $A \in \mathcal{E}$ we use the two times of P4. The *hitting time* is $\tau_A = \inf\{n \ge 0 : X_n \in A\}$, and the *return time* is $\tau_A^+ = \inf\{n \ge 1 : X_n \in A\}$. On $\{X_0 \in A\}$ the hitting time is $0$, and the return time is the one that tells us something.

## Invariant measures

::: definition def:gssc-invariant-measure (Invariant measure of a kernel) {lean="none: the counterpart is ProbabilityTheory.Kernel.Invariant, which asks μ.bind κ = μ; no tie yet"}
A σ-finite measure $\pi \ne 0$ on $\mathcal{E}$ is an **invariant measure of the kernel** $P$ if $\pi P = \pi$, that is,
$$ \int P(x, B) \, \pi(dx) = \pi(B) \quad \text{for all } B \in \mathcal{E} . $$
An *invariant probability* is an invariant measure with $\pi(E) = 1$.
:::

On a countable $E$ this is the invariant measure of a chain of P4 (@def:cmc-invariant-measure). If $X_0 \sim \pi$ for an invariant probability $\pi$, then $X_n \sim \pi P^n = \pi$ for every $n$, so the chain is stationary. By @prop:mkv-kernel-compose, $\pi P = \pi$ holds if and only if $\int Pf \, d\pi = \int f \, d\pi$ for every bounded measurable $f$.

In this chapter the letter $\pi$ is an invariant law. The number $3.14159\ldots$ appears only in the factor $\sqrt{2\pi}$ of a normal density.

The chain of @sec:gssc-opening has the kernel $P(x, \cdot) = \mathcal{N}(\rho x, s^2)$ with $s = \sqrt{1 - \rho^2}$ and a fixed $\rho \in (-1, 1)$. We call it the *AR(1) chain*. It is the chain of @ex:mkv-ar1 with the noise scaled by $s$.

::: proposition prop:gssc-ar1-invariant (The invariant law of AR(1)) {lean="none: the AR(1) kernel is not in Mathlib"}
The law $\mathcal{N}(0, 1)$ is invariant for the AR(1) chain. For each $x \in \mathbb{R}$ and $n \ge 0$,
$$ P^n(x, \cdot) = \mathcal{N}\bigl(\rho^n x, \; 1 - \rho^{2n}\bigr) . $$
:::

::: proof
Let $X_0 \sim \mathcal{N}(0, 1)$ and let $Z_1$ be standard normal and independent of $X_0$. Then $X_1 = \rho X_0 + s Z_1$ is normal with the mean $0$ and the variance $\rho^2 + s^2 = 1$. So $\pi P = \pi$ for $\pi = \mathcal{N}(0, 1)$.

For the second claim, start at $X_0 = x$ and use i.i.d. standard normal $Z_1, Z_2, \ldots$. By induction on $n$,
$$ X_n = \rho^n x + s \sum_{k=0}^{n-1} \rho^k Z_{n-k} . $$
A sum of independent normal variables is normal. The mean is $\rho^n x$, and the variance is $s^2 (1 + \rho^2 + \cdots + \rho^{2(n-1)}) = (1 - \rho^2)(1 - \rho^{2n})/(1 - \rho^2) = 1 - \rho^{2n}$.
:::

So the law of $X_n$ tends to $\pi$ from every start, and fast: from $x = 3$ with $\rho = 0.9$, the law at $n = 30$ is $\mathcal{N}(0.1272, 0.9982)$. The proof used the normal laws. For a general kernel we need another route, and Sections 6.3 to 6.7 build it.

## Reversible kernels

Most chains of Monte Carlo are built so that a given $\pi$ is invariant, and the easy way to check this is a symmetry.

::: definition def:gssc-reversible-kernel (Reversible kernel) {lean="none: the counterpart is ProbabilityTheory.Kernel.IsReversible, the equality of ∫⁻ x in A, κ x B ∂π and ∫⁻ x in B, κ x A ∂π; no tie yet"}
A kernel $P$ is *reversible* with respect to a σ-finite measure $\pi$ if the measure $\pi(dx) P(x, dy)$ on $E \times E$ is symmetric:
$$ \int_A P(x, B) \, \pi(dx) = \int_B P(x, A) \, \pi(dx) \quad \text{for all } A, B \in \mathcal{E} . $$
:::

If $X_0 \sim \pi$ for a probability $\pi$, the two sides are $\mathbb{P}(X_0 \in A, X_1 \in B)$ and $\mathbb{P}(X_0 \in B, X_1 \in A)$. So the pair $(X_0, X_1)$ has the law of $(X_1, X_0)$. On a countable space, reversibility is [[detailed-balance|detailed balance]] $\pi(x) P(x, y) = \pi(y) P(y, x)$.

::: proposition prop:gssc-reversible-invariant (Reversible measures are invariant) {lean="none: the counterpart is ProbabilityTheory.Kernel.IsReversible.invariant, for a Markov kernel; no tie yet"}
If $P$ is reversible with respect to $\pi$, then $\pi$ is an invariant measure of $P$.
:::

::: proof
Take $A = E$ in @def:gssc-reversible-kernel. For each $B \in \mathcal{E}$, $\pi P(B) = \int_E P(x, B) \, \pi(dx) = \int_B P(x, E) \, \pi(dx) = \pi(B)$, since $P(x, E) = 1$.
:::

The AR(1) chain is reversible with respect to $\mathcal{N}(0, 1)$: under $\pi(dx) P(x, dy)$ the pair is normal with the means $0$, the variances $1$ and the correlation $\rho$, and this law is symmetric (@exr:gssc-ar1-reversible). The converse of @prop:gssc-reversible-invariant fails. The chain on three points that moves $1 \to 2 \to 3 \to 1$ has the uniform law as an invariant law, but it is not reversible.

::: check chk:gssc-kernels

1. Let $P(x, \cdot) = \mathcal{N}(x/2, 1)$ on $\mathbb{R}$. Which normal law is invariant?
2. In the proof of @prop:gssc-reversible-invariant, where does it matter that $P$ is a Markov kernel and not a sub-Markov kernel with $P(x, E) \le 1$?
3. Find the law of $X_{10}$ for the AR(1) chain with $\rho = 0.9$ and $X_0 = 3$.
:::
