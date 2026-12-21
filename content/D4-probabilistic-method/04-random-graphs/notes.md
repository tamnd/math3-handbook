---
title: Notes
---

## History

E. N. Gilbert defined the binomial model in 1959 and gave the recursion for the probability of connectivity [@gilbert1959]. In the same year P. Erdős and A. Rényi studied the uniform model and found that $G(n, m)$ becomes connected near $m = \frac{1}{2} n \ln n$, with the limit $e^{-e^{-c}}$ in the window [@erdosrenyi1959b]. Their paper of 1960 followed the graph as $m$ grows [@erdosrenyi1960]. It found the thresholds of balanced subgraphs, the Poisson law of the cycles, the small components below $m = n/2$, the giant component above it and the double jump at $m = n/2$. B. Bollobás found the threshold of every fixed subgraph in 1981, with the maximum density $m(H)$ [@bollobas1981]. B. Bollobás and A. Thomason proved in 1987 that every nontrivial monotone property has a threshold [@bollobasthomason1987].

Erdős and Rényi showed in 1963 that the countable random graph is unique up to isomorphism with probability 1 [@erdosrenyi1963]. R. Rado gave the graph of binary digits in 1964 [@rado1964], and the graph has his name. Erdős and Rényi found the threshold of a perfect matching in 1966 [@erdosrenyi1966]. L. Pósa introduced the rotations of a longest path in 1976 and showed that $G(n, C \ln n / n)$ has a Hamilton cycle whp for a constant $C$ [@posa1976]. J. Komlós and E. Szemerédi found the exact threshold of a Hamilton cycle in 1983 [@komlosszemeredi1983].

## Where it goes

Chapter 7 uses the exposure of the edges of $G(n, p)$ one vertex at a time, and proves that the chromatic number of $G(n, p)$ is concentrated. Chapter 8 proves that increasing properties of $G(n, p)$ are positively correlated, with the coupling of @sec:gnp-monotone as a first step. Chapter 9 proves the Poisson limit of @rem:gnp-poisson-copies and finds the clique number of $G(n, 1/2)$. Chapter 12 returns to thresholds: it compares the threshold $p^*$ with the expectation threshold, and proves the conjecture of Kahn and Kalai. D18 Random Graphs treats the critical window near $c = 1$, the hitting times, Hamilton cycles with Pósa's rotations, and the chromatic number in full. D3, Chapter 5 gave the finite space of random graphs, and P1, Chapter 9 gave the branching processes of @sec:gnp-giant.

## Other books

[@bollobas2001] is the classic text, with the evolution, connectivity, matchings and Hamilton cycles, and the hitting time results. [@jansonluczakrucinski2000] treats small subgraphs, Poisson limits and the phase transition in depth. [@friezekaronski2015] is a shorter introduction with the same order of topics as this chapter. [@alon2016] has the thresholds of subgraphs and a chapter on the phase transition of Erdős and Rényi.
