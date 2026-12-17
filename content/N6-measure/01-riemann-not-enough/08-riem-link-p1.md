---
title: "Link: probability needs the same"
---

This section compares the chapter with Chapter 1 of P1 and lists the results of P1 that this volume proves. The later chapters do not depend on it.

## Probability needs the same {#sec:riem-probability link=P1}

P1 met the obstacle of @sec:riem-vitali in the form of a fair spinner. A point uniform in $[0, 1)$ should land in an interval with probability equal to its length, and turning the circle should not change any probability. @sec:ps-vitali shows with a [[vitali-set|Vitali set]] (@def:ps-vitali-set) that no probability on all subsets of $[0, 1)$ has these properties (@thm:no-uniform-all-subsets). The proof is the proof of @thm:riem-vitali on the circle of @fig:riem-vitali-circle, with total mass $1$ in place of the bounds $1$ and $3$. The turned copies of $V$ are disjoint and fill the circle, so their probabilities would add up to $1$, which no sum of countably many equal numbers does.

P1 drew the same conclusion as @sec:riem-plan: the [[uniform-probability|uniform probability]] is defined only on the Borel sets, and @thm:uniform-interval-exists states that it exists there and is unique. P1 took that theorem, and several others, on credit from this volume. Each is proved in a Link section at the end of the chapter that has the tools.

1. Chapter 3 proves @thm:uniform-interval-exists: Lebesgue measure on the Borel sets of $[0, 1]$ is the uniform probability.
2. Chapter 2 proves that a distribution function fixes a probability on $\mathbb{R}$ (@thm:rv-uniqueness) and a joint distribution function the joint law (@thm:jd-joint-cdf-determines), and the grouping claim of P1, Chapter 7.
3. Chapter 7 builds infinite coin tossing (@thm:cp-coin-tossing) and independent sequences with any given laws, and proves the tail formula $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > x) \, dx$, the layer-cake formula of @eq:riem-layer-cake for a probability.
4. Chapter 5 proves the agreement of the general expectation with the discrete and the continuous ones (@thm:exp-general-agrees) and the linearity of expectation in general.
5. Chapter 6 proves the monotone convergence theorem for expectations and the tower rule for a random number of terms.
6. Chapter 9 proves the existence of conditional expectation (@thm:conditional-expectation-exists) by the theorem of Radon and Nikodym, and shows that a density is a derivative of one measure by another.
7. Chapters 7 and 8 prove the strong law of large numbers with a finite mean (@thm:strong-law), and show that the modes of convergence of P1 are modes of convergence of functions.

A probability is a measure of total mass $1$, so the Link sections only translate: an event is a measurable set, a random variable a measurable function, an expectation an integral.

::: check chk:riem-probability
1. Why does the proof for the circle need only the bound $1$, where the proof of @thm:riem-vitali on the line needs both $1$ and $3$?
2. Write the tail formula for a random variable $X$ that takes the values $1$, $2$ and $3$ with probability $\frac13$ each, and check it.
:::
