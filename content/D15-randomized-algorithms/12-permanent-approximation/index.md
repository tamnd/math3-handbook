---
title: "Approximating the permanent"
---

The permanent of a square matrix is the determinant without the signs. For a matrix of zeros and ones it counts the perfect matchings of a bipartite graph. No algorithm is known that computes it exactly in polynomial time, and Valiant's theorem explains why. This chapter proves that it can be approximated: for each matrix with entries $\ge 0$ and each $\varepsilon > 0$, a randomized algorithm finds the permanent up to the factor $1 \pm \varepsilon$ in polynomial time. This is the theorem of Jerrum, Sinclair and Vigoda.

::: figure fig:jsv-pipeline {fig=d15-jsv-pipeline width=0.9}
The algorithm of this chapter as a chain of steps. The top row runs once for each phase $i = 1, \dots, T$. It lowers the activities a little, runs the chain with hole weights, and learns new hole weights from the samples. The bottom row uses the chain at all phases again: it samples perfect matchings, forms the product estimator, and takes the median of independent copies.
:::

Chapter 11 ended with an obstacle. The chain of Broder samples perfect and near-perfect matchings, and for some graphs the near-perfect matchings outnumber the perfect ones exponentially. The chain then rarely sees a perfect matching. The repair is simple to state. Give each near-perfect matching a weight that depends on the places of its two holes, and choose the weights so that the perfect matchings again get a fair share. The hard parts are to prove that the new chain mixes fast, and to find the weights without knowing the permanent. Both parts work for the complete bipartite graph $K_{n,n}$, where the start is easy, and a slow change of the activities carries the weights from $K_{n,n}$ to the matrix that we want.

## Goals

After this chapter you can:

- define the permanent, compute it by Ryser's formula, and explain why matrices with entries of both signs are hard;
- define the chain with edge activities and hole weights on the perfect and near-perfect matchings of $K_{n,n}$, and prove that it is reversible;
- define the ideal hole weights, and prove that they give each class of states the same share;
- prove with canonical paths that the chain mixes in polynomial time when the hole weights are within the factor $2$ of the ideal ones;
- learn near-ideal hole weights from samples, and carry them through an annealing schedule from the all-ones matrix to a given matrix;
- state and prove the theorem of Jerrum, Sinclair and Vigoda, and estimate the running time of the algorithm;
- say what is known in 2026 about faster algorithms and about general graphs.

## Prerequisites

From Chapter 11 you need the [[jerrum-sinclair-chain|Jerrum-Sinclair chain]] and its moves (@def:canp-js-chain, @prop:canp-js-reversible), the [[broder-chain|Broder chain]] and [[near-perfect-matching|near-perfect matchings]] (@def:canp-broder-chain, @def:canp-near-perfect), and the obstacle of @prop:canp-exponential-ratio. You need the [[dirichlet-form-chain|Dirichlet form]] and the gap as a minimum (@def:canp-dirichlet-form, @prop:canp-variational), [[canonical-path|canonical paths]] and their [[path-congestion|congestion]] (@def:canp-canonical-path, @def:canp-congestion, @thm:canp-canonical-paths), and the bound on the mixing time of a lazy chain (@eq:canp-lazy-mixing). From Chapter 10 you need approximation schemes and samplers (@def:cntg-fpras, @def:cntg-fpaus), the [[product-estimator|product estimator]] with the median (@thm:cntg-product-estimator, @cor:cntg-median-product), and biased samples (@lem:cntg-biased-ratios). Chapter 2 gives the [[multiplicative-chernoff-bound|Chernoff bounds]] (@cor:bins-chernoff-forms) and the [[median-trick|median trick]] (@prop:bins-median-trick). From P4 Chapter 4 you need [[lazy-chain|lazy chains]] and the [[mixing-time|mixing time]] (@def:mixt-lazy, @def:mixt-mixing-time). P1 gives [[reversible-chain|reversible chains]] (@prop:detailed-balance-stationary), the [[metropolis-chain|Metropolis chain]] (@thm:metropolis-stationary) and the [[total-variation-distance|total variation distance]] (@def:total-variation). D1 Chapter 12 gives [[bipartite-graph|bipartite graphs]] and [[perfect-matching|perfect matchings]], D12 Chapter 9 finds a perfect matching by a flow (@alg:flw-bipartite-matching), and D3 Chapter 10 counts the perfect matchings of planar graphs (@thm:gmx-kasteleyn). Each algorithm of this chapter is a [[monte-carlo-algorithm|Monte Carlo algorithm]] in the sense of Chapter 1. D14 Chapter 7 treats the permanent and the class #P in the language of complexity; we define again what we use.
