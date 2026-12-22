---
title: "Thresholds, spread families and the proof of the Kahn-Kalai conjecture"
---

Choose each of the $\binom{n}{3}$ triples of $[n]$ with probability $p$, independently. For which $p$ do the chosen triples hold a perfect matching, a set of $n/3$ disjoint triples that cover $[n]$? @fig:kkc-opening shows the answer of a program for $n = 6$, $9$ and $12$. For large $n$ the question is known as Shamir's problem. It stayed open until A. Johansson, J. Kahn and V. Vu found the order of the answer in 2008 [@johanssonkahnvu2008].

::: figure fig:kkc-opening {fig=d4-kkc-opening width=1}
The probability that a random $3$-uniform hypergraph on $n$ vertices has a perfect matching, against the probability $p$ of each triple. For $n = 6$ the curve is the exact formula $1 - (1 - p^2)^{10}$, which crosses $1/2$ at $p = 0.259$. For $n = 9$ and $n = 12$ each curve is the fraction of $20000$ samples (seed 2026) that hold a perfect matching, and it crosses $1/2$ near $p = 0.145$ and $p = 0.090$.
:::

Two easy bounds come from counting. There are $n!/\big(6^{n/3} (n/3)!\big)$ perfect matchings, and each is present with probability $p^{n/3}$. The mean number of them is less than $1$ when $p$ is below about $2e^2/n^2$, and then a perfect matching is unlikely. But each vertex must also lie in a chosen triple. The mean number of vertices in no chosen triple is $n (1 - p)^{\binom{n-1}{2}}$, and it is large until $p$ is about $2 \ln n / n^2$. The second bound is larger by a factor of order $\ln n$, and Johansson, Kahn and Vu proved that it gives the right order.

In 2007 J. Kahn and G. Kalai made a bold guess for all increasing properties [@kahnkalai2007]. The bound from the means of the counts, taken in the best way, is never more than a logarithmic factor below the true threshold. They called this best bound the expectation threshold. In 2022 J. Park and H. T. Pham proved the conjecture with a proof of a few pages [@parkpham2024].

@sec:kkc-opening and @sec:kkc-expectation define the critical probability $p_c(\mathcal{F})$ and the expectation threshold $q(\mathcal{F})$, with $q(\mathcal{F}) \le p_c(\mathcal{F})$. @sec:kkc-conjecture states the conjecture and its fractional form. @sec:kkc-park-pham proves $p_c(\mathcal{F}) \le 16 \, q(\mathcal{F}) \big( \lfloor \log_2 \ell(\mathcal{F}) \rfloor + 1 \big)$, where $\ell(\mathcal{F})$ is the largest size of a minimal element. @sec:kkc-consequences derives the thresholds of Hamilton cycles, of perfect matchings in hypergraphs and of spanning trees up to a constant factor. @sec:kkc-sunflowers treats sunflowers, whose recent bounds use the same idea, and @sec:kkc-open lists what is still open.

## Goals

After this chapter you can:

- compute $\mu_p(\mathcal{F})$ and the critical probability of a small up-set, and find its expectation threshold from its covers;
- prove $q(\mathcal{F}) \le q_f(\mathcal{F}) \le p_c(\mathcal{F})$, and bound $q(\mathcal{F})$ from above by a spread measure;
- prove the theorem of Park and Pham with the counting lemma for fragments, with explicit constants;
- derive upper bounds for the thresholds of Hamilton cycles, of perfect matchings in uniform hypergraphs and of spanning trees of bounded degree;
- prove the bound of Erdős and Rado on sunflowers, and explain the link between sunflowers and spread families;
- check each step of the proof by a program on small families.

## Prerequisites

From F1: the [[power-set|power set]] (@def:power-set). From P1: the union bound (@thm:union-bound) and Markov's inequality (@thm:markov-inequality). From D1: [[perfect-matching|perfect matchings]] (@def:perfect-matching), [[hamiltonian-cycle|Hamilton cycles]] (@def:hamiltonian-cycle), [[spanning-tree|spanning trees]] (@def:spanning-tree) and the coupon collector (@prop:coupon-collector). From Chapter 1: [[uniform-hypergraph|uniform hypergraphs]] (@def:fmm-hypergraph). From Chapter 4: the [[binomial-random-graph|random graph]] $G(n, p)$ (@def:gnp-model), [[monotone-graph-property|increasing properties]] (@def:gnp-monotone, @prop:gnp-monotone-coupling), [[threshold-function|threshold functions]] (@def:gnp-threshold) and the theorem of Bollobás and Thomason (@thm:gnp-bollobas-thomason). From Chapter 8: [[up-set|up-sets]] (@def:corr-up-set) and the product measure $\mu_p$ (@eq:corr-product).
