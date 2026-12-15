---
title: Notes
---

## History

Abraham de Moivre found the normal curve in 1733, in a short Latin paper on the sum of the terms of the binomial $(1 + 1)^n$. He printed an English version in the second edition of The Doctrine of Chances in 1738 [@demoivre1738]. He needed the asymptotic form of $n!$ for this work, and James Stirling gave him the constant $\sqrt{2\pi}$ [@stirling1730]. Pierre-Simon Laplace extended the result to each $p$, and then to sums of errors with any law. His proof used what we now call characteristic functions, and it is in his book of 1812 [@laplace1812]. Gauss and Laplace used the normal law for errors of measurement, and it is often named after Gauss.

The first proofs with full rigour came from the Saint Petersburg school. Pafnuty Chebyshev and Andrey Markov gave proofs by moments. Aleksandr Lyapunov proved the theorem in 1901 under his moment condition, with characteristic functions [@lyapunov1901]. Jarl Waldemar Lindeberg found his condition in 1922 and proved the theorem by replacing the summands with normal variables one at a time [@lindeberg1922]. William Feller proved in 1935 that the condition is also necessary when no summand is large. George Pólya gave the theorem the name "central limit theorem" in 1920, in the paper that contains @prop:clt-polya [@polya1920].

Francis Galton built his board, which he called the quincunx, in the 1870s, and described it in Natural Inheritance in 1889 [@galton1889]. He was so impressed by the normal law that he called it "the supreme law of unreason". The rate of convergence was found by Andrew Berry in 1941 and by Carl-Gustav Esseen in 1942, independently [@berry1941] [@esseen1942]. The search for the best constant still continues; the value $0.4748$ is from 2011 [@shevtsova2011]. The continuity theorem for mgfs is due to John Curtiss in 1942 [@curtiss1942].

## Where it goes

Chapter 12 proves a central limit theorem for Markov chains, where the summands are dependent: the time spent in a state is approximately normal, with a variance that includes the correlations. Chapter 13 uses the normal approximation for the error bars of simulations, and it turns the theorem around: a sum of uniform variables is a crude way to make normal variables, and better methods exist.

Statistics rests on this theorem. Confidence intervals, tests of hypotheses and the error bars of regression are all normal approximations. The multivariate central limit theorem, in Volume P3, says that sums of random vectors are approximately normal with the covariance matrix of one summand. Brownian motion is the limit of a random walk with steps of the size $\frac{1}{\sqrt n}$, and the central limit theorem gives its normal increments. In physics, the normal law of the velocity of a molecule and the spread of heat both come from sums of many small random effects.

## Further reading

William Feller (1968) gives the theorem of de Moivre and Laplace with careful error terms, and many applications [@feller1968]. Patrick Billingsley (1995) proves the continuity theorems and the theorems of Lindeberg and Lyapunov, and discusses the Berry-Esseen bound [@billingsley1995]. Geoffrey Grimmett and David Stirzaker (2020) give the proof by characteristic functions in full [@grimmett2020]. Joseph Blitzstein and Jessica Hwang (2019) explain the theorem with simulations and many examples from statistics [@blitzstein2019]. Charles Grinstead and Laurie Snell (1997) treat the Bernoulli case and the general case with programs [@grinstead1997].

## Lean

In Mathlib, convergence in distribution is `MeasureTheory.TendstoInDistribution`, and the standard normal law is `ProbabilityTheory.gaussianReal 0 1`. The central limit theorem is in the file `Mathlib/Probability/CentralLimitTheorem.lean`. `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum` is the case with the mean 0 and the variance 1. `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub` is the general case with a finite second moment, the content of @thm:clt, and @exr:clt-lean uses it. The proof goes through characteristic functions, as in @sec:clt-general: `ProbabilityTheory.charFun_inv_sqrt_mul_sum` computes the characteristic function of the scaled sum, and Lévy's continuity theorem finishes. There is also a version for random vectors in a finite-dimensional space. The moment generating function is `ProbabilityTheory.mgf`, and the binomial law is `PMF.binomial`. The theorem of de Moivre and Laplace and the Berry-Esseen bound are not in Mathlib.
