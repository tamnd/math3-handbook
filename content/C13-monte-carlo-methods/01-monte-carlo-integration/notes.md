---
title: Notes
---

## History

In 1777 Buffon published the problem of a needle thrown on a floor with parallel lines, and he computed the chance that it crosses a line [@buffon1777]. The answer contains the area of the unit disc, so many throws estimate it, an early random method for a number. E. Fermi used random sampling to study the slowing of neutrons in Rome in the early 1930s, and he did not publish it [@metropolis1987, p. 128]. In 1946 S. Ulam proposed to revive statistical sampling with the new electronic computers. On 11 March 1947 J. von Neumann sent a plan for neutron diffusion by this method to R. Richtmyer in a letter [@metropolis1987, pp. 126 and 127]. N. Metropolis suggested the name Monte Carlo [@metropolis1987, p. 127]. The name first appeared in print in a paper of Metropolis and Ulam of 1949 [@metropolis1949].

The bound of Berry and Esseen comes from [@berry1941] and [@esseen1942], and Hoeffding's inequality from [@hoeffding1963]. Lugosi and Mendelson trace the median of means to Nemirovsky and Yudin in 1983, to Jerrum, Valiant and Vazirani in 1986, and to Alon, Matias and Szegedy [@lugosimendelson2019, Section 2.1]. Chow and Robbins proved their theorem on the sequential interval in 1965 [@chowrobbins1965]. N. S. Bakhvalov proved the lower bound of @sec:mcin-dimension and the randomized lower bound for smooth classes stated in @sec:mcin-randomized in 1959, in Russian; an English translation appeared in 2015 [@bakhvalov2015; @novak2016, Theorems 1 and 3].

## Where it goes

Chapter 2 makes the samples that this chapter assumed. Chapter 3 proves the stratified rate $n^{-1/2-1/d}$ and builds control variates. Chapter 4 makes rare events cheap, and Chapter 5 replaces random points by points of low discrepancy. From Chapter 6 on the samples form a Markov chain, and the interval of @thm:mcin-clt-interval returns with the variance of the chain in place of $\sigma^2$. Chapter 11 uses the work-normalized variance to compare the levels of a multilevel estimator. The study of the best error of any algorithm on a class, which @sec:mcin-dimension and @sec:mcin-randomized begin, is the field of information-based complexity [@novak1988; @novak2016]. Estimators of a mean under heavy tails, with the median of means and Catoni's estimator, belong to robust statistics [@lugosimendelson2019; @devroye2016; @catoni2012].

## Other books

[@robert2004, Chapter 3] is a chapter on Monte Carlo integration for statisticians. [@owen2013] is a free book on Monte Carlo methods, from uniform generators to importance sampling. [@lugosimendelson2019, Theorem 2] proves @prop:mcin-median-of-means with the same constants and the same plan. [@novak2016] surveys the results of Bakhvalov and the ideas of their proofs, and [@mukhopadhyaydatta1996] studies sequential intervals beyond the first order.

Mathlib has the strong law as `ProbabilityTheory.strong_law_ae`, the variance of a sum of independent variables as `ProbabilityTheory.IndepFun.variance_sum`, Chebyshev's inequality as `ProbabilityTheory.meas_ge_le_variance_div_sq`, and the central limit theorem as `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum` [@mathlib2026]. The interval of @thm:mcin-clt-interval, the theorem of Berry and Esseen, the median of means and the lower bounds of Bakhvalov are not in Mathlib.
