---
title: Notes
---

## History

Karl Pearson introduced the method of moments in 1894, in a paper on the dissection of a frequency curve into two normal components [@pearson1894]. His data were measurements of crabs from the Bay of Naples. He matched five moments, reduced the problem to an equation of degree 9, found two admissible solutions, and chose between them with the sixth moment. Améndola, Faugère and Sturmfels revisit the computation with modern algebra, and they call the paper the first paper in algebraic statistics [@amendola2016].

R. A. Fisher set out the language of this chapter in 1922, in a long paper on the foundations of theoretical statistics [@fisher1922]. He named three criteria of estimation: consistency, efficiency and sufficiency. His consistency differs from ours (@pit:pest-fisher-consistency).

The Rao-Blackwell theorem appeared in a paper of C. R. Rao in 1945 and in a paper of David Blackwell in 1947 [@rao2008; @blackwell1947]. Blackwell's title, "Conditional expectation and unbiased sequential estimation", names the tool. In 1950 Erich Lehmann and Henry Scheffé introduced complete statistics, proved the theorem that carries their names, and called the earlier result the Rao-Blackwell theorem [@lehmann1950; @rao2008].

The serial number problem has a well known use. In the Second World War, Richard Ruggles, Henry Brodie and their colleagues in London estimated the German production of tyres, tanks and other equipment from the serial numbers on captured items [@ruggles1947]. After the war the estimates were compared with German records, and they were closer than the estimates of conventional intelligence [@simon2023].

## Where it goes

Chapter 4 builds the second general recipe, maximum likelihood, and the bound of Cramér and Rao for the variance of an unbiased estimator. Chapter 5 turns estimators and their standard errors into confidence intervals. Chapter 7 gives Bayes estimators, and Chapter 9 estimates bias and variance by resampling. P7 treats sufficiency, completeness, admissibility and minimax estimators in general. There, for a normal mean in three or more dimensions, a shrinkage estimator beats the sample mean at every parameter. P15 and machine learning live on the trade between bias and variance of @thm:pest-bias-variance: regularization accepts some bias to cut the variance.

## Further reading

Lehmann and Casella (1998) is the standard reference for point estimation [@lehmann1998]. Wasserman (2004) covers this chapter in a few short sections [@wasserman2004]. Blitzstein and Hwang (2019) give many exercises on bias and mean squared error [@blitzstein2019], and Grimmett and Stirzaker (2020) give the probability behind them [@grimmett2020].

## Lean

Mathlib has the pieces for the first theorems but no sufficiency. @thm:pest-bias-variance follows from `ProbabilityTheory.variance_eq_sub` applied to $T - g(\theta)$, with `ProbabilityTheory.variance_sub_const`. @thm:pest-rao-blackwell rests on the law of total variance, `ProbabilityTheory.integral_condVar_add_variance_condExp`, with the σ-algebra of $T$. The mean squared error is the risk `ProbabilityTheory.avgRisk` of `Mathlib/Probability/Decision/Risk/Defs.lean` with the squared loss and the point mass at $\theta$; the same file defines `bayesRisk` and `minimaxRisk`. @def:pest-estimator, @thm:pest-factorization, @thm:pest-lehmann-scheffe and @def:pest-exponential-family are not in Mathlib, and the module `Math3/P2/Ch03PointEstimation.lean` will state them.
