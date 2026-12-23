---
title: Notes
---

## History

D. L. Hanson and F. T. Wright proved their inequality in 1971, for coefficients with absolute values in the norm [@hansonwright1971]. The form with $\lVert A \rVert$ and the proof by decoupling follow Mark Rudelson and Roman Vershynin [@rudelsonvershynin2013]. Chandler Davis and William Kahan bounded the rotation of eigenvectors in 1970, for whole groups of eigenvalues [@daviskahan1970]. The model with groups in a network is from a paper of Paul Holland, Kathryn Laskey and Samuel Leinhardt [@holland1983].

János Komlós proved in 1967 that random matrices with the entries $0$ and $1$ are seldom singular [@komlos1967]. Alan Edelman found the laws of the smallest singular value and of the condition number of a Gaussian matrix in 1988 [@edelman1988]. The random direction in the proof of @thm:rmn-smallest is an idea of Arvind Sankar, Daniel Spielman and Shang-Hua Teng [@sankar2006], who studied fixed matrices with a small Gaussian perturbation.

## Where it goes

Chapter 7 bounds sums of random matrices with their variances, so also networks with few edges. Chapter 8 proves the constant $1$ in the Gaussian bounds, and Chapter 11 estimates covariance matrices with @thm:rmn-two-sided. Volume P9 finds the limit laws of all singular values.

## Other books

Chapters 4 and 6 of Vershynin's book treat the same subjects, with more applications [@vershynin2018]. The survey of Kenneth Davidson and Stanislaw Szarek has the Gaussian case [@davidsonszarek2001].

## Lean

Mathlib has covering numbers with closed balls as `Metric.coveringNumber`, and packing numbers as `Metric.packingNumber` [@mathlib2026]. @lem:rmn-net-norm is planned as a new tie, and @exr:rmn-lean-net has its main step.
