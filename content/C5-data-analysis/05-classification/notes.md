---
title: Notes
---

## History

R. A. Fisher introduced the linear discriminant in 1936, on four measurements of iris flowers, as the direction that separates two species best relative to the spread inside them [@fisher1936]. D. R. Cox proposed the logistic model for a binary response in 1958 and fitted it by maximum likelihood [@cox1958]. J. A. Nelder and R. W. M. Wedderburn put it among the generalized linear models in 1972, all fitted by one algorithm of iteratively reweighted least squares [@nelder1972]. A. Albert and J. A. Anderson described complete and quasi-complete separation and proved @thm:clf-logistic-existence in 1984 [@albert1984].

E. Fix and J. L. Hodges proposed nearest neighbour rules in a report for the US Air Force in 1951. They proved that the k-NN rule is consistent when $k$ grows with $n$ and $k / n$ tends to 0 [@fix1951]. T. Cover and P. Hart proved the bound of @prop:clf-cover-hart in 1967 [@cover1967]. ROC curves came from radar and signal detection in the 1950s. J. A. Hanley and B. J. McNeil showed medical readers in 1982 that the area under the curve is the probability of a correct ranking of a pair, with a standard error [@hanley1982]. W. N. Street, W. H. Wolberg and O. L. Mangasarian measured the cell nuclei of the tumours from digital images [@street1993].

## Where it goes

The next chapter chooses the penalty $\lambda$ and the number $k$ by cross-validation. Chapter 11 of this volume builds curved boundaries with kernels and the support vector machine. The volume C12 Mathematics of Machine Learning bounds the test error of a classifier by its training error and the size of its class of rules. Its neural networks end with the softmax function of @def:clf-softmax.

## Other books

T. Hastie, R. Tibshirani and J. Friedman [@hastie2009] treat discriminant analysis, logistic regression and nearest neighbours side by side, with many data sets. C. M. Bishop [@bishop2006] gives the probabilistic view of classification, with generative and discriminative models. L. Devroye, L. Györfi and G. Lugosi [@devroye1996] prove the theory: the Bayes error, the consistency of nearest neighbour rules and bounds on the error of every rule.
