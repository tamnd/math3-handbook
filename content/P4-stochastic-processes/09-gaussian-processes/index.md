---
title: Gaussian processes
---

The carbon dioxide in the air has been measured on Mauna Loa in Hawaii each month since 1958 (@fig:gpr-opening). The curve rises, bends upward, and has a season. Suppose that you know it up to the end of 2015. What will the value be next month, and in ten years, and how far from your answer can the truth be?

::: figure fig:gpr-opening {fig=p4-gpr-opening width=1.0}
The monthly means at Mauna Loa in parts per million (ppm), March 1958 to December 2025, from the file of NOAA. The dashed line marks the end of 2015. The months after it are held out in Section 9.7.
:::

A Gaussian process answers with a law on curves. Its mean and its covariance fix it, and the law given some values follows by linear algebra. This chapter finds the functions that can be a covariance, studies the processes that they define, and ends with the prediction.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy. The record of Mauna Loa is measured data. All paths in the other figures are simulated.

## Goals

After this chapter you can:

- decide whether a function is a covariance, and build new covariances from old ones;
- say when a process is stationary, and find its spectral measure;
- recognise a stationary Gaussian Markov process from its covariance;
- condition Brownian motion on its end point, and expand a process in independent normal variables;
- predict a curve from noisy values, with a band, and test the prediction on values that the fit did not see.

## Prerequisites

From Chapter 1 you need the existence of a process with given finite-dimensional distributions. From P3 you need [[gaussian-random-vector|Gaussian vectors]] (Chapter 7), their conditional laws (Chapter 9), [[bochner-theorem|Bochner's theorem]] (Chapter 6), the [[gaussian-process|Gaussian process]] and [[brownian-motion|Brownian motion]] (Chapter 13). From A1 you need the [[cholesky-factorization|Cholesky factorization]].
