---
title: What the method cannot reach
---

The method needs a quantity that is easy to compute and does not increase. Some proofs of this volume give none.

## The local lemma

The local lemma of Chapter 5 shows that bad events of limited dependence can all fail together, even when the mean number of bad events is large. A conditional mean of that number is then of no use. The algorithm of Moser and Tardos in Chapter 5 finds a good point by random repairs [@mosertardos2010]. J. Beck gave the first deterministic polynomial algorithm, under a condition much stronger than that of the local lemma [@beck1991]. K. Chandrasekaran, N. Goyal and B. Haeupler made the algorithm of Moser and Tardos deterministic. They applied the method of conditional expectations to the record of its repairs, under a condition a little stronger than that of the local lemma [@chandrasekarangoyalhaeupler2013].

## Spencer's theorem

Spencer's theorem (@thm:dsc-spencer) gives a coloring of $n$ sets on $n$ points with discrepancy of order $\sqrt{n}$. The algorithm of @thm:drnd-set-balancing gets only $\sqrt{2 n \ln(2n)}$. The algorithms of Chapter 10 that reach order $\sqrt{n}$ are random walks (@sec:dsc-algorithms). N. Bansal and J. Spencer made the random walk algorithm of Bansal [@bansal2010] deterministic [@bansalspencer2013]. A. Levy, H. Ramadas and T. Rothvoss later found another deterministic algorithm. They replaced the random walk by steps chosen with weights that act as a pessimistic estimator [@levyramadasrothvoss2017].

## Randomness as a resource

No general rule is known that makes every randomized algorithm of polynomial time deterministic in polynomial time. This question belongs to D14 Computational Complexity, and D15 Randomized Algorithms treats randomized algorithms in their own right. Sample spaces with weaker properties than $k$-wise independence and far fewer points are a part of that theory.

Chapter 12 turns to thresholds: a property of a random structure that appears suddenly as a parameter grows.

::: check chk:drnd-limits
1. Why does the conditional mean of the number of bad events not help when the local lemma is needed?
2. Name a result of Chapter 10 that @thm:drnd-set-balancing does not make deterministic.
3. Which tool of this chapter does the algorithm of Levy, Ramadas and Rothvoss use?
:::
