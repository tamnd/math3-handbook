---
title: Summary
---

- Infinitely many tosses of a fair coin have three models: the product of coins on $\{0, 1\}^{\mathbb{N}}$, the binary digits of a uniform point of $[0, 1)$, and a seeded program. They give the same probabilities to the same events (@prop:pspace-three-models).
- A probability space can be completed by adding the subsets of null events (@prop:pspace-complete). Two probabilities that agree on a π-system agree on the σ-algebra it generates, so a law on $\mathbb{R}$ is fixed by its values on half-lines (@thm:pspace-law-unique).
- A random element of $(E, \mathcal{E})$ is a measurable map (@def:pspace-random-element). It is enough to check the preimages of a generator (@prop:pspace-measurable-generator). Random vectors, sequences and continuous functions are random elements.
- The law of $X$ is the image measure $\mu_X = \mathbb{P} \circ X^{-1}$ (@def:pspace-law). Two random elements with the same law are equal in law, even on different spaces.
- The σ-algebra $\sigma(X) = \{ X^{-1}(B) \}$ holds the events that $X$ decides (@def:pspace-generated). For a variable with countably many values, its events are the unions of the level sets.
- The Doob-Dynkin lemma: $Y$ is $\sigma(X)$-measurable if and only if $Y = g(X)$ for a measurable $g$ (@thm:pspace-doob-dynkin). The proof goes from indicators to simple variables to limits.
- A law on $\mathbb{R}$ is the same as a distribution function. Its jumps are the atoms, and there are countably many of them.
- The Cantor law of $\sum_j 2 b_j 3^{-j}$ has no atoms and lives on the Cantor set, which has length $0$. Its distribution function is the Cantor function, its mean is $1/2$, and its variance is $1/8$ (@prop:pspace-cantor-law). It is a singular continuous law (@def:pspace-singular-law).
- Each law on $\mathbb{R}$ is the sum of a discrete, an absolutely continuous and a singular continuous part, and the parts are unique (@thm:pspace-lebesgue-decomposition-law).
- The quantile transform $F^{-1}(U)$ samples any law from a uniform $U$ (@alg:pspace-quantile). The binary digits of one uniform number, dealt out to infinitely many players, give a sequence of independent variables with any given laws (@prop:pspace-quantile-sample).
- P3 proves in general the limit theorems that P1 proved under extra conditions. The computations stay the same, and the ground under them is the measure theory of N6.
