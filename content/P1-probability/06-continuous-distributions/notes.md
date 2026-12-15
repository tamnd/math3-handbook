---
title: Notes
---

## History

The normal curve appeared first as an approximation. In 1733 Abraham de Moivre showed that the binomial probabilities for many fair coin tosses lie close to a curve of the form $e^{-x^2/2}$. He printed the result in the later editions of his book on chances [@demoivre1756]. Chapter 11 proves his result as a case of the central limit theorem. In 1809 Carl Friedrich Gauss took the same curve as the law of errors of measurement, and derived from it the method of least squares for the orbits of planets [@gauss1809]. For a long time the law was called the law of errors, or the Gaussian law. Stephen Stigler (1986) tells this history in detail [@stigler1986].

In 1860 James Clerk Maxwell applied the law to the molecules of a gas [@maxwell1860]. He assumed that the three components of the velocity of a molecule are independent, and that their joint law depends only on the speed. From this he concluded that each component is normal, and he found the law of the speed. @exr:cl-maxwell follows his argument. It was one of the first uses of probability in physics.

Karl Pearson found the chi-squared law in 1900, as the law of his measure of fit between observed and expected counts [@pearson1900]. In 1908 William Gosset, a chemist at a brewery who wrote under the name Student, found the law of the t statistic for small samples [@student1908]. The Cauchy law is older than its name. Stephen Stigler (1974) shows that Siméon Denis Poisson met it in 1824 [@stigler1974]. For this law, the mean of many observations is no better than one observation. Augustin Cauchy studied it in 1853, as the same paper shows [@stigler1974].

For simulation, George Box and Mervin Muller (1958) gave the transform that turns two uniform numbers into two normal numbers [@box1958]. Luc Devroye (1986) wrote the standard work on methods to sample from given laws [@devroye1986].

## Where it goes

Chapter 7 proves that sums of independent exponential variables are gamma, that sums of independent normal variables are normal, and @eq:cl-beta-gamma. Chapter 9 computes the moment generating functions of the normal and gamma laws. Chapter 11 proves the central limit theorem, which explains why the normal law is everywhere. Chapter 13 proves that the Box and Muller transform and the method of rejection are correct, and studies the generators of uniform numbers. A statistics course uses the chi-squared, t and F laws for tests and confidence intervals.

## Further reading

William Feller (1968) treats the normal approximation and the bounds for the normal tail in Chapter VII of his first volume [@feller1968]. Geoffrey Grimmett and David Stirzaker (2020) treat all the laws of this chapter, with many problems [@grimmett2020]. Joseph Blitzstein and Jessica Hwang (2019) tell a story for each law, and they show how the laws are related [@blitzstein2019]. Charles Grinstead and Laurie Snell (1997) simulate the continuous laws with short programs [@grinstead1997].

## Lean

Mathlib defines each law of this chapter as a measure on $\mathbb{R}$. The normal law is `ProbabilityTheory.gaussianReal μ v`, with the density `gaussianPDFReal μ v`, where `v` is the variance (@pit:cl-variance-or-sd). The theorem `integral_gaussianPDFReal_eq_one` is @thm:normal-density-integrates (@exr:cl-lean-normal-integrates), and `gaussianReal_map_add_const` and `gaussianReal_map_const_mul` give @thm:normal-affine. The exponential law is `expMeasure r = gammaMeasure 1 r`, and the gamma law is `gammaMeasure a r`, both with the rate `r`. The beta law is `betaMeasure α β`. Mathlib defines its constant `ProbabilityTheory.beta α β` as $\Gamma(\alpha)\Gamma(\beta)/\Gamma(\alpha + \beta)$, which is @eq:cl-beta-gamma. A uniform variable is described by `MeasureTheory.pdf.IsUniform`, and the Cauchy law is `cauchyMeasure x₀ γ`.
