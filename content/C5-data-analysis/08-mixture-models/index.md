---
title: Mixture models and the EM algorithm
---

Old Faithful in Yellowstone erupts about once an hour. @fig:gmm-opening counts the 299 waits between eruptions that A. Azzalini and A. W. Bowman studied from August 1985. The histogram has two humps, one near 54 minutes and one near 80, and no single normal curve fits it.

::: figure fig:gmm-opening {fig=c5-gmm-opening width=0.95}
The 299 waits before the eruptions of Old Faithful, in minutes, in bins of 4 minutes. The solid curve is the fitted mixture $0.31 \, \mathcal{N}(54.20, 4.95^2) + 0.69 \, \mathcal{N}(80.36, 7.51^2)$, scaled to counts, and the dashed curves are its two parts. The single normal curve with the mean 72.31 and the standard deviation 13.87 (dotted) misses both humps.
:::

A simple story explains the humps: each eruption is of one of two kinds, nobody recorded the kind, and the wait is normal with a mean and a spread that depend on the kind. This is a mixture of normal distributions. Its likelihood has no closed-form maximum, it is unbounded, and each maximum comes in $k!$ copies. The EM algorithm guesses the hidden kinds as probabilities, and then fits each kind as if the guess were data. Each round raises the likelihood. The same idea fills missing values, and with hard guesses it is Lloyd's algorithm of Chapter 7.

The programs are in `examples/C5/mixture/`.

## Goals

After this chapter you can:

- write a finite mixture with a latent variable, and say why its likelihood is unbounded;
- state the E and M steps, prove that EM does not lower the likelihood, and read it as coordinate ascent on the evidence lower bound;
- derive and run EM for a Gaussian mixture, and read the responsibilities as soft cluster labels;
- show that Lloyd's algorithm is a limit of EM;
- describe the rate of EM, and choose the number of components by BIC;
- fill missing values of a normal sample by EM.

## Prerequisites

From Chapter 1 you need [[standardized-data|standardized data]] (@def:dmx-standardized), the [[mahalanobis-distance|Mahalanobis distance]] (@def:dmx-mahalanobis) and [[missing-data|missing data]] (@sec:dmx-missing, @def:dmx-missing-mechanisms). From Chapter 7 you need [[lloyds-algorithm|Lloyd's algorithm]] (@def:kmc-lloyd, @alg:kmc-lloyd) and k-means++ seeding (@alg:kmc-plusplus). From P1 you need [[conditional-expectation|conditional expectation]] and Jensen's inequality (@thm:jensen). From P2 you need the [[multivariate-normal-distribution|multivariate normal distribution]], the [[log-likelihood|log-likelihood]], the [[maximum-likelihood-estimator|maximum likelihood estimator]]. You also need the [[kullback-leibler-divergence|Kullback-Leibler divergence]] with Gibbs' inequality (@def:mle-kl, @thm:mle-gibbs). From A1 you need the [[eigenvalue|eigenvalues]], the [[trace|trace]] and the [[determinant|determinant]] of a symmetric matrix.
