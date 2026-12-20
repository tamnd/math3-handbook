---
title: Notes
---

## History

A. M. Legendre published the method of least squares in 1805, in an appendix on the orbits of comets [@legendre1805]. C. F. Gauss gave it a probabilistic basis in 1809, with normal errors, and claimed to have used it since 1795 [@gauss1809]. Both solved the normal equations by elimination, the method for 150 years until Householder's reflections of 1958 [@householder1958] and Golub's QR method of 1965 [@golub1965b].

Splines entered regression through approximation theory. The recursion of @eq:linm-cox-de-boor was found in 1972 by M. G. Cox [@cox1972] and by C. de Boor [@deboor1972] independently, and de Boor's work made B-splines the standard basis for computing with splines [@deboor1978]. The identity of Marsden in @exr:linm-bases-same is from 1970 [@marsden1970].

P. J. Huber founded robust statistics with his paper of 1964 [@huber1964]. He asked for the location estimator that does best in the worst case near the normal model, and found $\rho_c$ (@exr:linm-huber). F. R. Hampel defined the breakdown point in his thesis of 1968 and in a paper of 1971 [@hampel1971], and P. J. Rousseeuw proposed in 1984 the least median and the least trimmed squares estimators, with breakdown point near $1/2$ in regression [@rousseeuw1984].

R. Koenker and G. Bassett defined regression quantiles in 1978 [@koenker1978]. Least absolute deviations is older: R. J. Boscovich fitted a line by it in 1757 to measurements of the shape of the Earth [@stigler1986].

The data are those of Chapter 1. J. R. Quinlan used them in 1993 to test methods that predict the fuel economy [@quinlan1993].

## Where it goes

Chapter 3 finds the directions of most variance in the predictors (@sec:eym-svd). Chapter 4 adds penalties to least squares: ridge regression, and the lasso, whose solutions sit at corners like the regression quantiles. Chapter 6 chooses among models, such as the degree of a polynomial or the number of knots, by cross-validation. Chapter 8 fills the six missing horsepowers by EM, and Chapter 11 replaces a basis expansion by a kernel, which can use infinitely many basis functions.

## Other books

Hastie, Tibshirani and Friedman [@hastie2009] treat basis expansions, splines and smoothing with many examples. Seber and Lee [@seber2003] give the theory of the linear model in full, with diagnostics. Huber [@huber1981] is the classic on robust statistics, and de Boor [@deboor2001] the classic on computing with splines.
