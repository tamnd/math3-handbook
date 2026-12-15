---
title: Notes
---

## History

The binomial law is as old as the theory of probability. Jacob Bernoulli worked on it for twenty years, and his book "Ars conjectandi" appeared in 1713, eight years after his death [@bernoulli1713]. It computes the binomial probabilities for trials with any probability of success. It also proves the first law of large numbers: the fraction of successes in $n$ trials is close to $p$ with a probability that tends to 1. Chapter 10 proves this law again with Chebyshev's inequality.

Siméon Denis Poisson found the limit of @thm:poisson-limit in 1837, in a book on the probability of the verdicts of courts [@poisson1837]. For him it was a small remark about binomial sums. Its use came sixty years later. In 1898 Ladislaus von Bortkiewicz collected counts of rare events, such as suicides of children and deaths by horse kicks, and showed that the Poisson law fits them [@bortkiewicz1898]. He called this the law of small numbers. His horse kick table became the standard example of the law, and @sec:dl-rare-events repeats his fit.

In 1960 Lucien Le Cam gave a bound for the error of the Poisson approximation that holds for each $n$ [@lecam1960]. His bound also covers trials with different probabilities of success. This made the "law of rare events" a theorem with an explicit error, not only a limit.

## Where it goes

Chapter 6 gives the continuous partners of these laws: the exponential law is the limit of the geometric law, and the gamma law plays the same part for the negative binomial law. Chapter 7 proves that variances of independent variables add, and so completes the variance of the negative binomial law. It also proves that sums of independent Poisson variables are Poisson. Chapter 9 gives the generating function of each law in the table of @sec:dl-table. Chapter 11 shows that the binomial law, centred and scaled, tends to the normal law. A statistics course turns the comparison of @sec:dl-rare-events into a test of fit.

## Further reading

William Feller (1968) treats all six laws, with the matchbox problem and many other examples of waiting times [@feller1968]. Joseph Blitzstein and Jessica Hwang (2019) relate the laws by stories, as in @sec:dl-table [@blitzstein2019]. Charles Grinstead and Laurie Snell (1997) simulate the binomial and Poisson laws [@grinstead1997]. Geoffrey Grimmett and David Stirzaker (2020) prove the Poisson limit and the properties of the Poisson process [@grimmett2020].

## Lean

Mathlib defines the laws as measures on $\mathbb{N}$. The binomial law is `ProbabilityTheory.binomial n p`, the image of $n$ independent trials under the count of successes. There is also `PMF.binomial`, a probability mass function on `Fin (n + 1)`. The geometric law `ProbabilityTheory.geometricMeasure p` counts the failures before the first success, so its values start at 0, as @pit:dl-geometric-conventions warns. The Poisson law is `ProbabilityTheory.poissonMeasure r`. The Poisson limit is the theorem `ProbabilityTheory.tendsto_choose_mul_pow_of_tendsto_mul_atTop`, used in @exr:dl-lean-poisson-limit. Its statement is a limit of real numbers, with the exponent $n - k$ in natural numbers, which is 0 when $n < k$.
