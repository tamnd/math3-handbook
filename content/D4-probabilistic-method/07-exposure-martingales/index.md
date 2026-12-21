---
title: Exposure martingales and the bounded differences inequality
---

Draw a random graph $G(n, p)$ with $p = n^{-0.9}$ and color it with as few colors as possible. For $n = 400$ the mean degree is less than 2, and every sample needs 2 or 3 colors. How many values does the chromatic number take as $n$ grows? P3 proved that it stays within about $\sqrt{n}$ of its mean, and here that says nothing. This chapter shows that it takes one of four values with high probability.

::: figure fig:expo-opening {fig=d4-expo-opening width=1}
The law of the chromatic number $\chi$ of $G(n, n^{-0.9})$ for $n = 50, 100, 200, 400$, from 1000 samples for each $n$ (seed 7). Every sample has $\chi = 2$ or $\chi = 3$. The fraction with $\chi = 3$ is 0.629, 0.892, 0.992 and 1.000.
:::

The tool is a martingale that reveals the graph one edge or one vertex at a time. Its steps are bounded when the function changes little under a change of one edge or one vertex. The inequality of Azuma and Hoeffding then gives a tail of the form $e^{-c t^2}$.

## Goals

After this chapter you can:

- build the edge and the vertex exposure martingales of a function of $G(n, p)$ and bound their steps;
- prove the bounded differences inequality and use it for functions of random graphs;
- prove that the chromatic number of $G(n, n^{-\alpha})$ takes one of four values whp when $\alpha > 5/6$;
- bound the independence number of $G(n, 1/2)$ and the neighborhoods of large sets in the cube;
- prove Talagrand's inequality on finite product spaces, and use it for certifiable functions;
- show that the longest increasing subsequence of a random permutation lies within $O(n^{1/4})$ of its median.

## Prerequisites

From P1: [[conditional-expectation|conditional expectation]] (@def:conditional-expectation), [[independent-random-variables|independent random variables]] (@def:independent-random-variables), [[median|medians]] and Markov's inequality (@thm:markov-inequality). Also from P1: the union bound (@thm:union-bound), Hoeffding's lemma (@lem:lln-hoeffding-lemma) and Hoeffding's inequality (@thm:hoeffding). From P3: [[filtration|filtrations]] (@def:mart-filtration), [[martingale|martingales]] (@def:mart-martingale), the Doob martingale of @prop:mart-examples and the [[azuma-hoeffding-inequality|Azuma-Hoeffding inequality]] (@prop:mart-azuma). From N3: the [[hamming-distance|Hamming distance]] (@def:ms-hamming-distance). From N6: the [[product-measure|product measure]] (@def:fub-product-measure) and [[holder-inequality|Hölder's inequality]] (@thm:lsp-holder). From D1: [[chromatic-number|chromatic numbers]] (@def:chromatic-number), [[independent-set|independent sets]] and [[clique|cliques]] (@def:col-clique-independent), the [[longest-increasing-subsequence|longest increasing subsequence]], @thm:erdos-szekeres and @alg:patience-sorting. From Chapter 3: @thm:smm-clique-two-point. From Chapter 4: the [[binomial-random-graph|binomial random graph]] (@def:gnp-model).
