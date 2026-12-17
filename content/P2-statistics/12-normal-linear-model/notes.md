---
title: Notes
---

## History

Gauss gave least squares two reasons. In 1809 he assumed normal errors and found the most probable values [@gauss1809]. In his memoir of 1821 and 1823 he assumed only uncorrelated errors of equal variance, and proved that least squares gives the linear unbiased estimates with the smallest variance [@gauss1995]. Jerzy Neyman called the result the Markoff theorem in 1934 [@neyman1934]. Robin Plackett compared the two authors in 1949 and found that Markov had not gone beyond Gauss [@plackett1949]. The name Gauss-Markov, a compromise, became standard later [@miller2026g].

Alexander Aitken extended the theorem to correlated observations in 1936, and wrote it with matrices [@aitken1936]. Plackett proved the main theorems of least squares in matrix form in 1950, with the formulas to update the estimate when observations are added [@plackett1950].

Fisher split sums of squares in the analysis of variance in his book of 1925 [@fisher1925]. William Cochran gave the general reason in 1934, as a theorem on quadratic forms in normal variables, with applications to the analysis of covariance [@cochran1934]. Holbrook Working and Harold Hotelling gave the confidence band for a whole regression line in 1929 [@working1929]. Henry Scheffé gave simultaneous intervals for all contrasts in 1953 [@scheffe1953]. Halbert White proved in 1980 that the sandwich estimator is consistent when the error variances are unequal [@white1980].

## Where it goes

Chapter 11 used the $F$ test, whose general form this chapter proves, for designed experiments with one or more factors, and compared group means with contrasts. In P7 Mathematical Statistics, the large-sample theory of @prop:nlm-large-sample is proved, and the sandwich estimator returns for generalized linear models and for estimating equations. P15 High-Dimensional Statistics treats regression when $p$ is close to $n$ or larger, where the theorems of this chapter fail.

## Further reading

Seber and Lee (2003) give a full treatment of the linear model, with quadratic forms, tests of linear hypotheses and simultaneous intervals [@seber2003]. Rao (1973) treats estimable functions and the Gauss-Markov theorem in Chapter 4, in a general setting that allows a design of lower rank [@rao1973]. Lehmann and Casella (1998) place least squares in the theory of unbiased estimation [@lehmann1998]. Stewart's translation of the memoir of Gauss (1995) lets you read the original proof of the theorem [@gauss1995].

## Lean

A Lean module `Math3/P2/Ch12NormalLinearModel.lean` would state the model with Mathlib's real Gaussian law `ProbabilityTheory.gaussianReal` for each coordinate. The order on covariance matrices in @thm:nlm-gauss-markov is `Matrix.PosSemidef` of the difference, and the condition on $V$ in @thm:nlm-aitken is `Matrix.PosDef`. The conditions $A^2 = A$ of @thm:nlm-idempotent-chi-squared and @thm:nlm-cochran are the predicate `IsIdempotentElem`, and the rank step uses `Matrix.trace_mul_comm`. The five theorems of the chapter, and the noncentral laws of @def:nlm-noncentral-chi-squared, would be new in such a module.
