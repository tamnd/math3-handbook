---
title: Summary
---

- The free heat and Schrödinger evolutions are the functions $e^{-tH}$ and $e^{-itH}$ of $H = -\Delta$, multipliers of the transform (@eq:ston-free-groups). A Gaussian spreads under $e^{-itH}$ and keeps its norm (@ex:ston-free-gaussian).
- $f(A)$ is bounded exactly when $f$ is $E$-essentially bounded, real functions give self-adjoint operators that compose as $g(f(A)) = (g \circ f)(A)$, and dominated pointwise limits of functions give strong limits (@prop:ston-calculus-rules). The spectrum of $f(A)$ is the $E$-essential range of $f$ (@prop:ston-spectral-mapping).
- For $A \ge 0$, $n$ implicit Euler steps $(1 + \frac tn A)^{-n}$ converge to $e^{-tA}$ in norm, uniformly in $t$ and $A$ (@prop:ston-euler). A multiplier $m(-\Delta)$ is bounded exactly when $m$ is bounded off a Lebesgue null set (@prop:ston-multiplier), and $A^s$ is an integral of heat operators (@prop:ston-fractional).
- A strongly continuous unitary group has a generator, defined by $i A x = \lim_{t \to 0} (U(t) x - x)/t$ (@def:ston-unitary-group, @def:ston-generator). For self-adjoint $A$, $e^{itA}$ is such a group with generator $A$ (@prop:ston-exp). Translations and rotations are examples (@ex:ston-translations, @ex:ston-rotations).
- Stone's theorem: every strongly continuous unitary group is $e^{itA}$ for exactly one self-adjoint $A$, and the resolvent is the Laplace transform of the group (@thm:ston-stone, @eq:ston-resolvent-laplace).
- A dense subspace of $D(A)$ invariant under $e^{itA}$ is a core (@thm:ston-core). So $\mathcal{S}$ is a core for $-\Delta$ and for the generator of the dilations, which scale $-\Delta$ and homogeneous potentials (@prop:ston-dilation).
- Wiener's theorem: the time mean of $|\langle x, e^{-itA} x \rangle|^2$ tends to the sum of the squares of the atoms of $\mu_x$ (@thm:ston-wiener). On $\mathcal{H}_{ac}$ the amplitudes tend to $0$ (@prop:ston-ac-decay).
- The RAGE theorem: a compact operator sees states of $\mathcal{H}_c$ only for a vanishing fraction of the time, and orbits in $\mathcal{H}_{pp}$ are precompact (@thm:ston-rage). A well with one bound state shows both behaviours (@ex:ston-sech-well).
- The Trotter product formula writes $e^{it(A + B)}$ as the strong limit of $(e^{itA/n} e^{itB/n})^n$ when $A + B$ is self-adjoint on $D(A) \cap D(B)$ (@thm:ston-trotter). The error is of order $1/n$, from the commutator, and of order $1/n^2$ for the symmetric product (@eq:ston-lie-error).
- The split step method computes $e^{-itH}$ on a periodic box with the fast Fourier transform, keeps the discrete norm, and has order $1$ or $2$ (@alg:ston-split-step, @eq:ston-lie-strang). Time means over finitely many eigenvalues are sums of sinc terms (@alg:ston-time-mean).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e^{itA}$ | the unitary group of a self-adjoint operator A, the function e^(it lambda) of A | @sec:ston-groups |
| $e^{-tA}$ | the heat semigroup of a positive self-adjoint operator A | @sec:ston-calculus |
| $\mathcal{H}_c$ | the continuous subspace of a self-adjoint operator, the orthogonal complement of H_pp | @sec:ston-rage |
