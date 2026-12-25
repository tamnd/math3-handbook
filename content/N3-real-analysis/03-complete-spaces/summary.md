---
title: Summary
---

- A sequence of a metric space is a Cauchy sequence when its terms come close together: $d(x_m, x_n) < \varepsilon$ for all $m, n \ge N$ (@def:cmpl-cauchy). Each convergent sequence is a Cauchy sequence, and each Cauchy sequence is bounded (@prop:cmpl-cauchy-bounded). Steps that shrink like a geometric sequence give a Cauchy sequence (@prop:cmpl-geometric-steps).
- Whether a sequence is a Cauchy sequence depends on the metric and not only on its open sets. The arctan metric on $\mathbb{R}$ is equivalent to the usual metric, but it has the Cauchy sequence $x_n = n$ without a limit.
- A metric space is complete when each of its Cauchy sequences converges (@def:cmpl-complete). The spaces $\mathbb{R}$ and $\mathbb{R}^m$ are complete, and $\mathbb{Q}$ and $(0, 1)$ are not. A subset of a complete space is complete exactly when it is closed (@thm:cmpl-closed-subspace).
- The space $B(X)$ of bounded functions with the uniform distance is complete (@thm:cmpl-bounded-functions), and so are $C[a, b]$, $\ell^\infty$ and $\ell^2$. The space $C[0, 1]$ with the $L^1$ distance is not complete (@prop:cmpl-l1-incomplete).
- In a complete space, nested nonempty closed sets with diameters that tend to $0$ have exactly one common point (@thm:cmpl-cantor-intersection). Each of the conditions is needed.
- A completion of $X$ is a complete space $\widehat{X}$ with an isometric embedding of $X$ onto a dense subset (@def:cmpl-completion). Each metric space has one, built from classes of Cauchy sequences (@thm:cmpl-completion-exists), and it is unique up to an isometry that fixes $X$.
- A uniformly continuous map from a dense subset into a complete space extends in exactly one way to a continuous map of the whole space (@thm:cmpl-extension). This extends $2^q$ from the rationals to $2^x$ on $\mathbb{R}$.
- The completion of $\mathbb{Q}$ for the usual distance is $\mathbb{R}$, and for the $p$-adic distance it is the field $\mathbb{Q}_p$ of the $p$-adic numbers (@def:cmpl-p-adic-numbers). In $\mathbb{Q}_5$ the number $-1$ has a square root (@prop:cmpl-hensel-five), whose digits @alg:cmpl-hensel computes one at a time.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\widehat{X}$ | the completion of a metric space $X$, a complete space in which $X$ lies densely | @sec:cmpl-completion |
| $[x_n]$ | the class of a Cauchy sequence $(x_n)$, the sequences at distance tending to 0 from it | @sec:cmpl-completion |
| $\mathbb{Q}_p$ | the field of the $p$-adic numbers, the completion of $\mathbb{Q}$ for the $p$-adic distance | @sec:cmpl-reals-padics |
| $\mathbb{Z}_p$ | the ring of the $p$-adic integers, the closed unit ball of $\mathbb{Q}_p$ | @sec:cmpl-reals-padics |
