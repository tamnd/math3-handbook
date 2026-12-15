---
title: Notes
---

## History

The normal curve appeared first as an approximation. In 1733 Abraham de Moivre showed that the binomial probabilities for many fair coin tosses lie close to a curve of the form $e^{-x^2/2}$. He printed the result in the later editions of his book on chances [@demoivre1756]. Chapter 11 proves his result as a case of the central limit theorem. In 1809 Carl Friedrich Gauss took the same curve as the law of errors of measurement, and derived from it the method of least squares for the orbits of planets [@gauss1809]. Stephen Stigler (1986) tells this history in detail [@stigler1986].

In 1860 James Clerk Maxwell applied the law to the molecules of a gas [@maxwell1860]. @exr:cl-maxwell follows his argument.

Karl Pearson found the chi-squared law in 1900, as the law of his measure of fit between observed and expected counts [@pearson1900]. In 1908 William Gosset, who wrote under the name Student, found the law of the t statistic for small samples [@student1908]. The Cauchy law is older than its name. Stephen Stigler (1974) shows that Siméon Denis Poisson met it in 1824 [@stigler1974]. Augustin Cauchy studied it in 1853, as the same paper shows [@stigler1974].

For simulation, George Box and Mervin Muller (1958) gave the transform that turns two uniform numbers into two normal numbers [@box1958]. Luc Devroye (1986) wrote the standard work on methods to sample from given laws [@devroye1986].

## Where it goes

Chapter 7 proves that sums of independent exponential variables are gamma, that sums of independent normal variables are normal, and @eq:cl-beta-gamma. Chapter 11 proves the central limit theorem, which explains why the normal law is everywhere. Chapter 13 proves the methods of @sec:cl-sampling.

## Further reading

William Feller (1968) treats the normal approximation and the bounds for the normal tail in Chapter VII of his first volume [@feller1968]. Geoffrey Grimmett and David Stirzaker (2020) treat all the laws of this chapter, with many problems [@grimmett2020]. Joseph Blitzstein and Jessica Hwang (2019) tell a story for each law [@blitzstein2019]. Charles Grinstead and Laurie Snell (1997) simulate the laws [@grinstead1997].

## Lean

Mathlib defines each law of this chapter as a measure on $\mathbb{R}$. The normal law is `ProbabilityTheory.gaussianReal μ v`, with the density `gaussianPDFReal μ v`, where `v` is the variance (@pit:cl-variance-or-sd). The theorem `integral_gaussianPDFReal_eq_one` is @thm:normal-density-integrates (@exr:cl-lean-normal-integrates). The other laws are `expMeasure r`, `gammaMeasure a r` (both with the rate `r`), `betaMeasure α β` and `cauchyMeasure x₀ γ`.
