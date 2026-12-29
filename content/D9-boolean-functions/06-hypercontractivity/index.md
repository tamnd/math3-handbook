---
title: Hypercontractivity
---

A function of low degree on the cube cannot put its mass on a few points. This chapter makes the claim exact. The fourth moment of a function of degree $k$ is at most $9^k$ times the square of its second moment. The noise operator $T_\rho$ maps the norm $\lVert \cdot \rVert_p$ into the larger norm $\lVert \cdot \rVert_q$ when $\rho^2 \le (p - 1)/(q - 1)$. The proofs work one bit at a time. From them follow tail bounds for polynomials, the expansion of small sets under noise and a bound on the low Fourier weight of a small set. The last use is the theorem of Friedgut, Kalai and Naor on functions with almost all weight at level $1$.

::: figure fig:hypc-region {fig=d9-hypc-region width=0.85}
The pairs $(p, q)$ with $1 < p \le q$ for which $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ holds for all $f$. For each $\rho$ they lie on or below the line $q = 1 + (p - 1)/\rho^2$. The dots mark the pairs $(2, 4)$ and $(\frac{4}{3}, 2)$ of @sec:hypc-two-four, both on the line of $\rho = 1/\sqrt{3}$.
:::

## Goals

After this chapter you can:

- prove the lemma of Bonami, $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$ for $f$ of degree at most $k$, and show that such an $f \ne 0$ has $\lvert f \rvert > \frac{1}{2} \lVert f \rVert_2$ with probability at least $\frac{9}{16} \cdot 9^{-k}$;
- prove the two-point inequality for all $1 < p < q < \infty$, and the hypercontractive inequality $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ on $n$ bits for $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$, and show that the range of $\rho$ is exact;
- bound the norms and the tails of a polynomial of degree $k$, the noise stability of a small set, and its Fourier weight at the levels up to $k$;
- prove that a Boolean function with $W^1[f] \ge 1 - \varepsilon$ agrees with $x_i$ or $-x_i$, for some $i$, except on a set of probability at most $14 \varepsilon$;
- extend the lemma of Bonami to independent coordinates that are not uniform, with the constant $9/\lambda$.

## Prerequisites

You need Chapter 1: the Fourier expansion (@thm:wcub-expansion), Parseval's identity (@thm:wcub-parseval) and the [[fourier-weight|weights]] $W^k[f]$ (@def:wcub-weight). You need the [[fourier-degree|degree]] of Chapter 3 (@def:dsen-degree) and its @lem:dsen-nonzero, and the [[noise-operator|noise operator]] and the noise stability of Chapter 4 (@def:nstb-noise-operator, @prop:nstb-noise-operator, @prop:nstb-stability). @sec:hypc-fkn uses @prop:nstb-robust, the bound of Chapter 4 for voting rules with few circles. From analysis you need the [[lp-norm|$L^p$ norms]] of N6 (@def:lsp-norm), with the inequalities of Hölder (@thm:lsp-holder) and Minkowski (@thm:lsp-minkowski). From N1 you need the binomial series (@thm:binomial-series). From probability you need the inequalities of Markov (@thm:markov-inequality) and of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation).
