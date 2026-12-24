---
title: Notes
---

## History

Mark Rudelson showed in 1999 that a sample of the order $n \log n$ is enough for a bounded isotropic vector [@rudelson1999]. Nikhil Srivastava and Roman Vershynin removed the logarithm under weak conditions on the moments [@srivastavavershynin2013]. Vladimir Koltchinskii and Karim Lounici proved the bound with the effective rank for Gaussian vectors, from both sides [@koltchinskiilounici2017].

Compressed sensing began about 2005. Emmanuel Candès, Justin Romberg and Terence Tao recovered sparse signals from few random Fourier coefficients [@candesrombergtao2006], and David Donoho gave the subject its name [@donoho2006]. The restricted isometry is from a paper of Candès and Tao [@candestao2005]. The proof of @thm:aps-isometry with a union bound over the supports follows Richard Baraniuk and his coauthors [@baraniuk2008].

Gordon stated his escape theorem in 1988 [@gordon1988]. Rudelson and Vershynin used it for sparse vectors [@rudelsonvershynin2008], and Mihailo Stojnic found the bound @eq:aps-width-tau [@stojnic2009]. Venkat Chandrasekaran, Benjamin Recht, Pablo Parrilo and Alan Willsky treated all norms with the descent cone [@chandrasekaran2012]. The sharp change is a theorem of 2014 [@amelunxen2014].

## Where it goes

Chapter 12 proves @thm:aps-effective-rank and extends the isometry to random matrices on any set. C6 uses the recovery theorems for images and signals. P15 estimates covariance matrices and sparse vectors from noisy data, and C26 computes with random sketches of large matrices. P9 finds the limit law of all eigenvalues of $\Sigma_N$ when $n/N$ tends to a number.

## Other books

Chapters 4, 5, 9 and 10 of Vershynin's book contain most of this chapter [@vershynin2018]. Chapters 6 to 8 of Martin Wainwright's book treat covariance matrices, sparse linear models and principal components from the side of statistics [@wainwright2019].

## Lean

Mathlib has no sub-Gaussian norm of a vector, no matrix Bernstein inequality and no restricted isometry [@mathlib2026]. The proof of @prop:aps-kernel needs only a continuous function on a compact set and the rules of a norm. It is planned as a new tie, and @exr:aps-lean-unique is one half of it.
