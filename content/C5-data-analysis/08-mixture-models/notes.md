---
title: Notes
---

## History

K. Pearson fitted the first mixture of two normal curves in 1894. W. F. R. Weldon had measured the ratio of the forehead to the body length of 1000 crabs from Naples, and the histogram was skewed. Pearson matched the first five moments, which led him to an equation of degree nine, and he solved it by hand [@pearson1894].

A. Dempster, N. Laird and D. Rubin gave the general form in 1977, named it, proved that the likelihood never decreases, and gave the rate of convergence in terms of the missing information [@dempster1977]. Their proof of convergence of the parameters had a gap. C. F. J. Wu found it and gave correct conditions in 1983 [@wu1983]. R. Neal and G. Hinton read EM as coordinate ascent on a single function in 1998, which justified incremental and sparse variants [@neal1998].

D. Rubin defined the mechanisms of missing data in 1976 and showed when the mechanism can be ignored [@rubin1976]. G. Schwarz derived the Bayesian information criterion in 1978 as an approximation to the posterior probability of a model [@schwarz1978]. The data of Old Faithful come from A. Azzalini and A. W. Bowman [@azzalini1990], the penguins from K. Gorman, T. Williams and W. Fraser [@gorman2014], and the cars from R. Quinlan [@quinlan1993].

## Where it goes

The volume C12 Mathematics of Machine Learning treats latent variable models and variational inference, where the ELBO of @def:gmm-elbo is maximized over a family of simple laws $q$. P3 gives the relative entropy for general probability measures, as the Link section of @sec:gmm-missing notes.

## Other books

G. McLachlan and D. Peel [@mclachlan2000] treat finite mixtures in depth, with identifiability, the unbounded likelihood, and the choice of the number of components. C. Bishop [@bishop2006, Chapter 9] derives EM for Gaussian mixtures, the k-means limit and the ELBO view. T. Hastie, R. Tibshirani and J. Friedman [@hastie2009, Section 8.5] give EM as a maximization over two blocks of variables.
