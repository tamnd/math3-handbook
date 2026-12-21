---
title: Notes
---

## History

K. Pearson fitted the first mixture of two normal curves in 1894, to a skewed histogram of 1000 crabs from Naples measured by W. F. R. Weldon. He matched five moments and solved an equation of degree nine by hand [@pearson1894]. S. Yakowitz and J. Spragins proved in 1968 that finite mixtures of normal laws are identifiable [@yakowitz1968].

A. Dempster, N. Laird and D. Rubin gave the general form in 1977, named it, proved that the likelihood never decreases, and gave the rate of convergence in terms of the missing information [@dempster1977]. Their proof of convergence of the parameters had a gap. C. F. J. Wu found it and gave correct conditions in 1983 [@wu1983]. R. Neal and G. Hinton read EM as coordinate ascent on a single function in 1998, which justified incremental and sparse variants [@neal1998].

D. Rubin defined the mechanisms of missing data in 1976 and showed when the mechanism can be ignored [@rubin1976]. G. Schwarz derived the Bayesian information criterion in 1978 as an approximation to the posterior probability of a model [@schwarz1978]. The data of Old Faithful come from A. Azzalini and A. W. Bowman [@azzalini1990], the penguins from K. Gorman, T. Williams and W. Fraser [@gorman2014], and the cars from R. Quinlan [@quinlan1993].

## Where it goes

The volume C12 Mathematics of Machine Learning treats latent variable models and variational inference, where the ELBO of @def:gmm-elbo is maximized over a family of simple laws $q$. This chapter leaves out mixtures of $t$ laws and other non-normal laws, Bayesian mixtures, accelerated forms of EM, and data missing not at random. The last need a model of the mechanism. McLachlan and Peel treat the first three.

## Other books

G. McLachlan and D. Peel [@mclachlan2000] treat finite mixtures in depth, with identifiability, the unbounded likelihood, and the choice of the number of components. C. Bishop [@bishop2006, Chapter 9] derives EM for Gaussian mixtures, the k-means limit and the ELBO view. T. Hastie, R. Tibshirani and J. Friedman [@hastie2009, Section 8.5] give EM as a maximization over two blocks of variables.
