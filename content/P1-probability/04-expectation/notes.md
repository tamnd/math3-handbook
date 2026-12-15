---
title: Notes
---

## History

The expectation is older than probability. In 1657 Christiaan Huygens computed the fair price of a game as the weighted mean of its payoffs, and the Latin translation of his book called this price the expectation [@huygens1657]. For a century, probability problems were problems about fair prices, and the expectation came before the probability of an event.

The St Petersburg game showed the limits of this view. Daniel Bernoulli wrote about it in 1738 in the papers of the academy of St Petersburg, and he proposed to value money by its logarithm [@bernoulli1738]. This idea of utility is still the basis of economics. William Feller gave in 1945 the answer of @exr:exp-st-petersburg, a law of large numbers with the unusual normalization $n \log_2 n$ [@feller1945].

The inequality of @thm:chebyshev-inequality appears first in a paper of Irénée-Jules Bienaymé from 1853 [@bienayme1853]. Pafnuty Chebyshev found it again in 1867 and used it to prove a law of large numbers for independent variables [@chebyshev1867]. The simpler inequality of @thm:markov-inequality carries the name of his student Andrei Markov, who worked on such bounds and their uses for many years [@markov1906]. Johan Jensen proved the inequality for convex functions in 1906, for finite means [@jensen1906].

The general definition of @sec:exp-general comes from the integral that Henri Lebesgue built in 1902 [@lebesgue1902]. Andrey Kolmogorov defined the expectation as this integral in 1933, and with it each theorem about means became a theorem of the theory of integrals [@kolmogorov1933].

## Where it goes

Chapters 5 and 6 compute the means and variances of the classic laws, mostly with indicators, the tail formula and @thm:lotus. Chapter 7 adds the covariance, and it proves that the expectation of a product of independent variables is the product of the expectations, so that their variances add. Chapter 8 defines the conditional expectation. Chapter 9 packs all moments into generating functions. Chapter 10 applies Chebyshev's inequality to the mean of many trials and proves the weak law of large numbers. Chapter 11 shows that the standard deviation sets the scale of the deviations of a mean. The analysis course N6 builds the Lebesgue integral and proves part 1 of @thm:exp-general-agrees, the general linearity and the general tail formula.

## Further reading

William Feller (1968) discusses the St Petersburg game and the expectation of discrete variables in depth [@feller1968]. Joseph Blitzstein and Jessica Hwang (2019) give many examples of linearity with indicators, as in @ex:exp-hats [@blitzstein2019]. Charles Grinstead and Laurie Snell (1997) treat means and variances with simulations [@grinstead1997]. Geoffrey Grimmett and David Stirzaker (2020) give the general definition by approximation, as here [@grimmett2020]. Patrick Billingsley (1995) proves the theorems that we stated for N6 [@billingsley1995].

## Lean

In Mathlib the expectation is the Bochner integral `∫ ω, X ω ∂P`, written `P[X]` under `open ProbabilityTheory`, and `MeasureTheory.Integrable X P` says that $X$ is integrable. Linearity is `MeasureTheory.integral_add` with `MeasureTheory.integral_smul`, and monotonicity is `MeasureTheory.integral_mono`. Markov's inequality is `MeasureTheory.mul_meas_ge_le_integral_of_nonneg`, and Chebyshev's inequality is `ProbabilityTheory.meas_ge_le_variance_div_sq`, used in @exr:exp-lean-chebyshev. The variance is `ProbabilityTheory.variance`, and `ProbabilityTheory.variance_eq_sub` is @prop:variance-formula. One difference matters. The Bochner integral of a function that is not integrable is 0 by convention. So a Lean statement about `P[X]` needs the condition `Integrable X P` where the book says "if $X$ has an expectation".
