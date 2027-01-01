---
title: "Canonical paths and the matching chain"
---

Chapter 10 turned a good sampler into a good counter. This chapter builds the sampler for matchings. It is a Markov chain that adds, deletes and slides one edge at a time, and the hard part is to prove that it mixes in polynomial time. Couplings, the tool of Chapter 9, give no good bound here. We use a new tool, the method of canonical paths.

::: figure fig:canp-cube {fig=d15-canp-cube width=0.9}
Left: the cube $\{0, 1\}^3$, where a route fixes the bits from left to right. Each of the $12$ edges carries the routes of $4$ ordered pairs in each direction. Right: the $4$ routes that use the directed edge from $000$ to $010$. They start at $000$ or $100$ and end at $010$ or $011$.
:::

The idea fits in one picture. Choose a route between each pair of states, and count how many routes use each transition of the chain. If no transition carries too many routes, then the chain has no narrow pass, and it mixes fast. The Dirichlet form of the chain turns this count into a bound on the spectral gap. For the chain on matchings, a clever encoding bounds the count: each route through a transition is named by one matching. The same method proves that the chain of Broder on perfect and near-perfect matchings mixes fast when the near-perfect matchings are not too many. This holds for dense bipartite graphs, and it fails for a chain of hexagons. Chapter 12 repairs this failure.

## Goals

After this chapter you can:

- write the spectral gap of a reversible chain as the least ratio of its Dirichlet form to the variance, and turn the gap of a lazy chain into a bound on its mixing time;
- choose canonical paths for a chain, compute their congestion, and prove that the inverse gap is at most the congestion times the length of the longest path;
- define the monomer-dimer model and the chain of Jerrum and Sinclair, and prove that the chain is reversible;
- prove that this chain mixes in time polynomial in the size of the graph and the activity, with an injective encoding of the canonical paths;
- count the matchings of any graph approximately, with a sequence of activities and the product estimator;
- state and prove the bound for the chain of Broder in terms of the ratio of near-perfect to perfect matchings, and count the perfect matchings of dense bipartite graphs;
- give a bipartite graph for which this ratio grows exponentially.

## Prerequisites

From P4 Chapter 4 you need [[lazy-chain|lazy chains]] (@def:mixt-lazy), the [[mixing-time|mixing time]] (@def:mixt-mixing-time), the [[spectral-gap-chain|spectral gap]] and the [[relaxation-time|relaxation time]] (@def:mixt-spectral-gap, @def:mixt-relaxation-time, @lem:mixt-eigenvalues-range, @thm:mixt-spectral-bounds), and the [[chain-conductance|conductance]] with Cheeger's inequality (@def:mixt-conductance, @thm:mixt-cheeger). From P1 Chapter 12 you need [[reversible-chain|reversible chains]] and detailed balance (@prop:detailed-balance-stationary), and P1 Chapter 13 proves that a [[metropolis-chain|Metropolis chain]], used in Chapter 9, has the right stationary law (@thm:metropolis-stationary). A1 Chapter 12 gives the spectral theorem (@thm:spectral-real) and the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh). D1 Chapter 12 gives [[matching|matchings]], [[perfect-matching|perfect matchings]] and Hall's theorem (@thm:hall), and D12 Chapter 9 proves Hall's theorem with flows (@prop:flw-hall). From Chapter 10 you need the [[product-estimator|product estimator]] (@thm:cntg-product-estimator) and the [[median-trick|median trick]] (@prop:bins-median-trick). Each algorithm of this chapter is a [[monte-carlo-algorithm|Monte Carlo algorithm]] in the sense of Chapter 1. D14 Chapter 7 defines the permanent and approximation schemes in the language of complexity, and we define again what we use.
