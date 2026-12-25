---
title: Summary
---

- The divergence $D(p \,\Vert\, q)$ is the cost of the belief $q$ when $p$ is true (@def:mutu-divergence). It is never negative, and it is $0$ only for $p = q$ (@thm:mutu-nonnegative).
- The log sum inequality (@lem:mutu-log-sum) gives convexity (@thm:mutu-jointly-convex) and data processing (@thm:mutu-divergence-processing).
- $I(X; Y)$ is the divergence of the joint law from the product of the marginals, and $I(X; Y) = H(X) - H(X \mid Y)$ (@prop:mutu-forms). It has a chain rule (@thm:mutu-chain-rule), and a condition can raise or lower it (@pit:mutu-condition).
- If $X \to Y \to Z$, then $I(X; Z) \le I(X; Y)$ (@thm:mutu-data-processing).
- After binary symmetric noise at most the part $(1 - 2p)^2$ of the information is left, for one bit (@thm:mutu-contraction) and for independent bits (@thm:mutu-contraction-many).
- Pinsker's inequality is $D(p \,\Vert\, q) \ge \frac2{\ln 2} d_{TV}(p, q)^2$ (@thm:mutu-pinsker).
- With $n$ samples and a fixed error under $p$, the least error under $q$ has the exponent $D(p \,\Vert\, q)$ (@thm:mutu-stein).
- The law of largest entropy for given means has the form $2^{\sum \lambda_j f_j}/Z$ (@thm:mutu-max-entropy). The nearest law in a closed convex set exists, is unique, and satisfies @eq:mutu-pythagoras.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D(p \,\Vert\, q)$ | the divergence of $p$ from $q$, in $[0, \infty]$ | @sec:mutu-divergence |
| $d(a \,\Vert\, b)$ | the divergence of two coins with the chances $a$ and $b$ | @sec:mutu-divergence |
| $I(X; Y)$, $I(X; Y \mid Z)$ | mutual information, and its mean under the condition $Z$ | @sec:mutu-information |
| $I(p, W)$ | the information between input and output of the channel $W$ | @sec:mutu-convexity |
| $X \to Y \to Z$ | a Markov triple | @sec:mutu-data-processing |
| $\eta$ | the number $(1 - 2p)^2$ for the noise $p$ | @sec:mutu-contraction |
| $\beta_n(\varepsilon)$ | the least error under $q$ if the error under $p$ is at most $\varepsilon$ | @sec:mutu-testing |
| $\ell(x^n)$ | the logarithm of $p^n(x^n)/q^n(x^n)$ | @sec:mutu-testing |
| $p^*$ | the law of largest entropy, or the law nearest to $q$ | @sec:mutu-max-entropy |
