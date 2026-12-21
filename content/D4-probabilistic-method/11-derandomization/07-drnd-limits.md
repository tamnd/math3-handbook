---
title: What the method cannot reach
---

The method of conditional expectations needs a quantity that is easy to compute and that does not increase. A proof by a first moment gives such a quantity, or at least a pessimistic estimator. Other proofs of this volume are harder to turn into algorithms.

## The local lemma

The local lemma of Chapter 5 shows that bad events of small probability and limited dependence can all fail together. The probability of this good event can be exponentially small. A conditional mean of the number of bad events is then of no use, since the mean is large. The algorithm of Moser and Tardos in Chapter 5 finds a good point by random repairs [@mosertardos2010]. J. Beck gave the first deterministic polynomial algorithm, under a condition much stronger than that of the local lemma [@beck1991]. K. Chandrasekaran, N. Goyal and B. Haeupler made the algorithm of Moser and Tardos deterministic. They applied the method of conditional expectations to the record of its repairs, under a condition a little stronger than that of the local lemma [@chandrasekarangoyalhaeupler2013].

## Spencer's theorem

Spencer's theorem (@thm:dsc-spencer) gives a coloring of $n$ sets on $n$ points with discrepancy of order $\sqrt{n}$. The algorithm of @thm:drnd-set-balancing gets only $\sqrt{2 n \ln(2n)}$. The algorithms of Chapter 10 that reach order $\sqrt{n}$ are random walks (@alg:dsc-walk). A. Levy, H. Ramadas and T. Rothvoss found a deterministic algorithm. They replaced the random walk by steps chosen with weights that act as a pessimistic estimator [@levyramadasrothvoss2017].

## Randomness as a resource

For each problem in this chapter, a proof by a random choice gave a deterministic algorithm. No general rule is known that makes every randomized algorithm of polynomial time deterministic in polynomial time. This question belongs to the theory of computational complexity. D14 Computational Complexity treats it, and D15 Randomized Algorithms treats randomized algorithms in their own right. Small sample spaces with weaker properties than $k$-wise independence, with far fewer points, are a part of that theory. This chapter does not treat them.

Chapter 12 turns to thresholds: a property of a random structure that appears suddenly as a parameter grows.

::: check chk:drnd-limits
1. Why does the conditional mean of the number of bad events not help when the local lemma is needed?
2. Name a result of Chapter 10 that @thm:drnd-set-balancing does not make deterministic.
3. Which tool of this chapter does the algorithm of Levy, Ramadas and Rothvoss use?
:::
