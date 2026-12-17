---
title: "Link: probability needs the same"
---

This section compares the chapter with Chapter 1 of P1 and lists the results of P1 that this volume proves. The later chapters do not depend on it.

## Probability needs the same {#sec:riem-probability link=P1}

P1 met the obstacle of @sec:riem-vitali as a fair spinner on $[0, 1)$. @sec:ps-vitali shows with a [[vitali-set|Vitali set]] (@def:ps-vitali-set) that no probability on all subsets of $[0, 1)$ has these properties (@thm:no-uniform-all-subsets). The proof is the proof of @thm:riem-vitali on the circle of @fig:riem-vitali-circle, with total mass $1$ in place of the bounds $1$ and $3$.

P1 drew the same conclusion as @sec:riem-plan: the [[uniform-probability|uniform probability]] is defined only on the Borel sets, and @thm:uniform-interval-exists states that it exists there and is unique. P1 took it and several other results on credit; each is proved in a Link section of the chapter that has the tools.

1. Chapter 3 proves @thm:uniform-interval-exists: Lebesgue measure on the Borel sets of $[0, 1]$ is the uniform probability.
2. Chapter 2 proves that a distribution function fixes a probability on $\mathbb{R}$ (@thm:rv-uniqueness) and a joint distribution function the joint law (@thm:jd-joint-cdf-determines), and the grouping claim of P1, Chapter 7.
3. Chapter 7 builds infinite coin tossing (@thm:cp-coin-tossing) and independent sequences with any given laws, and proves the tail formula $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > x) \, dx$, the layer-cake formula of @eq:riem-layer-cake for a probability.
4. Chapters 5 and 6 prove @thm:exp-general-agrees and monotone convergence for expectations.
5. Chapter 9 proves @thm:conditional-expectation-exists by the theorem of Radon and Nikodym.
6. Chapters 7 and 8 prove the strong law of large numbers (@thm:strong-law).

A probability is a measure of total mass $1$, so the Link sections only translate: an event is a measurable set, a random variable a measurable function, an expectation an integral.

::: check chk:riem-probability
1. Why does the proof for the circle need only the bound $1$, where the proof of @thm:riem-vitali on the line needs both $1$ and $3$?
2. Write the tail formula for a random variable $X$ that takes the values $1$, $2$ and $3$ with probability $\frac13$ each, and check it.
:::
