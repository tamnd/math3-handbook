---
title: The first moment method
---

Seven players meet in a round robin, and each game has a winner. Can the results be such that for every two players, some third player beat them both? Then no pair of players can claim to be the best two. @fig:fmm-opening shows such a tournament: player $i$ beats $i + 1$, $i + 2$ and $i + 4$ modulo 7. For three players the answer is harder. Is there a tournament in which every three players are beaten by one other player? Schütte asked this question in 1962. In 1963 Erdős proved that such tournaments exist for every $k$, without building one [@erdos1963].

::: figure fig:fmm-opening {fig=d4-fmm-opening width=0.9}
The tournament on the residues modulo 7 in which $i$ beats $j$ when $j - i$ is $1$, $2$ or $4$. (a) All 21 games, with each arrow from the winner to the loser. (b) Three of the 21 pairs and their common winners: $6$ beats $0$ and $1$, $0$ beats $2$ and $4$, and $2$ beats $3$ and $6$. Every pair has exactly one common winner.
:::

His argument plays all games with fair coins. A fixed set of $k$ players fails when none of the other players beats all $k$ of them. If the expected number of failing sets is less than 1, then some outcome of the coins has no failing set. This is the first moment method: compute the mean of a count, and conclude that the count takes a value at most its mean. The method needs no structure and no luck. It needs a probability space and linearity of expectation.

The chapter applies this one idea to seven problems: tournaments, Ramsey numbers, colorings of hypergraphs, pairs of sets, list colorings, sum-free sets and Hamiltonian paths. It ends with what the mean cannot see.

## Goals

After this chapter you can:

- set up a random object, write a bad count as a sum of indicators, and conclude from a mean below 1 that a good object exists;
- prove that tournaments with property $S_k$ exist, and compute the number of players that the union bound needs;
- prove $m(k) \ge 2^{k-1}$ with a random coloring and $m(k) < k^2 2^k$ with a random hypergraph, and find $m(2)$ and $m(3)$;
- prove Bollobás's theorem on set pairs and the bound $\alpha(G) \ge \sum_v 1/(\deg v + 1)$ with a random order;
- prove that $\operatorname{ch}(K_{n,n}) = (1 + o(1)) \log_2 n$;
- find a sum-free subset of more than a third of any set of nonzero integers;
- prove that some tournament has at least $n!/2^{n-1}$ Hamiltonian paths, and explain why a large mean does not give a positive count.

## Prerequisites

From D1 you need [[indicator-variable|indicator variables]] and [[linearity-of-expectation|linearity of expectation]] on a finite space (@thm:linearity-expectation-finite), the two principles of the [[probabilistic-method|probabilistic method]] (@prop:dp-first-moment) and the large cut (@prop:large-cut). You also need [[ramsey-number|Ramsey numbers]] with Erdős's lower bound (@thm:erdos-lower-bound, @prop:dp-random-graph), and [[sum-free-set|sum-free sets]] (@def:sum-free). From P1 you need the union bound (@thm:union-bound), linearity in general (@thm:linearity-expectation) and Markov's inequality (@thm:markov-inequality). From D3 you need [[tournament|tournaments]] (@def:dig-tournament), [[transitive-tournament|transitive tournaments]] (@def:dig-transitive-tournament, @prop:dig-transitive), Rédei's theorem on [[hamiltonian-path|Hamiltonian paths]] (@thm:dig-redei), [[list-coloring|list colorings]] and the [[choice-number|choice number]] (@thm:lcol-bipartite-not-choosable), the [[caro-wei-bound|Caro-Wei bound]] (@thm:tur-caro-wei) and squares modulo a prime (@prop:srg-squares-mod-p, @exr:srg-minus-one). P3 is not needed here; it returns in Chapter 7.
