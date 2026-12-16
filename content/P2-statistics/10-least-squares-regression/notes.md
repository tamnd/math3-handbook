---
title: Notes
---

## History

Adrien-Marie Legendre published the method of least squares in 1805, in an appendix of nine pages to a book on the orbits of comets [@legendre1805]. He noted that the arithmetic mean and the centre of gravity are special cases. Carl Friedrich Gauss gave a probabilistic reason for the method in 1809, and said that he had used it since 1795, which started a dispute about priority [@gauss1809; @stigler1981]. Stephen Stigler's history tells the story of the method and of its reception [@stigler1986].

Francis Galton found the regression effect in the heights of 928 adult children of 205 mid-parents: "the height-deviate of the offspring is, on the average, two-thirds of the height-deviate of its mid-parentage" [@galton1886]. He called it regression towards mediocrity, and the word regression stayed with the method.

The diagnostics of @sec:ols-diagnostics come from the 1970s. Francis Anscombe published his four data sets in 1973 to show that a fit should be plotted [@anscombe1973]. R. Dennis Cook introduced his distance in 1977, as a measure based on confidence ellipsoids of the contribution of each point to the least squares estimate [@cook1977]. David Hoaglin and Roy Welsch studied the hat matrix in 1978, and credit John Tukey with its name [@hoaglin1978].

Arthur Hoerl and Robert Kennard proposed ridge regression in 1970: add small positive quantities to the diagonal of $X^{\mathsf T}X$ [@hoerl1970]. They chose the amount with a plot of the estimates against $\lambda$, which they called the ridge trace. Mervyn Stone described cross-validation in 1974 as a way both to choose a predictor and to assess it [@stone1974]. Alston Householder introduced the triangularization by reflections in 1958 [@householder1958]. Gene Golub used it in 1965 to solve least squares problems without the normal equations [@golub1965b].

## Where it goes

Chapter 11 writes the analysis of variance as a regression on indicator columns, and compares two nested models with an $F$ test. Chapter 12 proves that $\hat{\boldsymbol{\beta}}$ is the best linear unbiased estimator, develops generalized least squares for correlated errors, and derives the $F$ test of a linear hypothesis from Cochran's theorem. It computes its fits with the package of this chapter. Regression with more columns than rows, where least squares fails and penalties such as ridge are needed, belongs to high-dimensional statistics.

## Further reading

Freedman, Pisani and Purves (2007) read scatter diagrams and regression lines with many warnings about prediction and cause [@freedman2007]. Golub and Van Loan (2013) and Trefethen and Bau (1997) treat QR, the SVD and the condition of least squares problems [@golubvanloan2013; @trefethenbau1997]. Efron and Hastie (2016) put ridge regression and cross-validation in the setting of modern computation [@efron2016]. Wasserman (2004) covers the material of this chapter in one chapter [@wasserman2004].

## Lean

The proof of @thm:ols-estimator-formula uses that the orthogonal projection minimizes the distance to a subspace. Mathlib states this as `Submodule.norm_eq_iInf_iff_real_inner_eq_zero`, and the rank condition $\operatorname{rank}(X^{\mathsf T}X) = \operatorname{rank} X$ as `Matrix.rank_transpose_mul_self`. For @prop:ols-hat-properties, $H^2 = H$ is the predicate `IsIdempotentElem`, and the trace step is `Matrix.trace_mul_comm`. Mathlib defines the covariance of two real random variables as `ProbabilityTheory.covariance`; the matrix form of @thm:ols-moments needs a wrapper over the entries. A Lean module `Math3/P2/Ch10LeastSquares.lean` would prove these, and also @thm:ols-normal-inference, @thm:ols-loocv-shortcut and @thm:ols-ridge-mse, which have no counterpart in Mathlib.
