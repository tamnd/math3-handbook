---
title: Summary
---

- The information of a cell $A$ is $-\log \mu(A)$, and $H(\xi)$ is its mean. The chain rule is $H(\xi \vee \eta) = H(\xi) + H(\eta \mid \xi)$, and more knowledge gives a smaller conditional entropy.
- $h_\mu(T, \xi) = \lim \frac1n H(\xi_0^{n-1}) = H(\xi \mid \xi_1^\infty)$, and $h_\mu(T)$ is the supremum over the finite partitions. Isomorphic systems have the same entropy.
- A generator attains the supremum. A Bernoulli shift has $H(p)$, and a Markov shift has $-\sum \pi_i P_{ij} \log P_{ij}$.
- $h_\mu(T^k) = k \, h_\mu(T)$, products add, and the natural extension changes nothing.
- For an ergodic system a random word of length $n$ has a probability of about $e^{-nh}$, except with a small probability. About $e^{nh}$ words carry almost all of the mass.
- For expanding interval maps with bounded distortion $h_\mu(T) = \int \log \lvert T' \rvert \, d\mu$.
- $\frac1n \log R_n \to h$ almost everywhere, so one sequence shows the entropy. Estimates from blocks fail when $n > \frac{\log N}{h}$.
- $h(T) = \sup_\mu h_\mu(T)$ for a continuous map of a compact metric space. On an irreducible subshift of finite type the Parry measure is the only one that attains the supremum.

| System | Mixing | Eigenvalues | Entropy |
| --- | --- | --- | --- |
| rotation by an irrational $\alpha$ | no | $e^{2\pi i n \alpha}$ | $0$ |
| doubling map | yes | only $1$ | $\log 2$ |
| Bernoulli shift for $p$ | yes | only $1$ | $H(p)$ |
| cat map | yes | only $1$ | $\log \frac{3 + \sqrt 5}{2}$ |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\xi$, $\eta$, $\zeta$ | finite or countable partitions | @sec:kse-partitions |
| $\xi \vee \eta$ | join of two partitions | @sec:kse-partitions |
| $\sigma(\xi)$ | σ-algebra of the unions of cells of $\xi$ | @sec:kse-partitions |
| $H(\xi)$, $H(p)$ | entropy of a partition, and of a probability vector | @sec:kse-partitions |
| $H(\xi \mid \mathcal{A})$, $H(\xi \mid \eta)$ | conditional entropy | @sec:kse-partitions |
| $I(\xi \mid \mathcal{A})$ | information function | @sec:kse-partitions |
| $\phi$ | $\phi(t) = -t \log t$, with $\phi(0) = 0$ | @sec:kse-partitions |
| $\xi_m^n$ | join of the $T^{-j}\xi$ for $m \le j \le n$; the past of $\xi$ is $\xi_1^\infty$ | @sec:kse-entropy |
| $h_\mu(T, \xi)$, $h_\mu(T)$ | entropy for a partition, and entropy of the system | @sec:kse-entropy |
| $R_n$ | return time of the word of the first $n$ symbols | @sec:kse-returns |
| $\widehat{H}_n$ | entropy of the frequencies of the words of length $n$ | @sec:kse-returns |
| $h(T)$ | topological entropy | @sec:kse-variational |
