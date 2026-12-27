---
title: Notes
---

## History

Pierre-Simon Laplace found the normal form of the posterior law in 1774 for binomial data and the uniform prior [@laplace1774]. Sergei Bernstein gave a rigorous proof for binomial data in lecture notes of 1917, and Richard von Mises proved such theorems in 1919 and in his book of 1931. Lucien Le Cam's thesis of 1953 has a general theorem for independent data with one law, in total variation. Hans Fischer tells this history [@fischer2025].

Lorraine Schwartz published her work on Bayes procedures in 1965 [@schwartz1965]. Gideon Schwarz is another person.

## Where it goes

Chapter 12 shows in which sense no estimator has a better limit law. P17 has priors on functions, where the coverage of credible sets is a subject of its own.

## Other books

Van der Vaart's book has a chapter on Bayes procedures [@vandervaart1998]. Robert Kass and Adrian Raftery review Bayes factors and their use [@kassraftery1995].

## Lean

Mathlib has posterior laws as kernels, `ProbabilityTheory.posterior`, and normal laws on Euclidean spaces, `ProbabilityTheory.multivariateGaussian` [@mathlib2026]. It has no consistency of posterior laws and no theorem of Bernstein and von Mises.
