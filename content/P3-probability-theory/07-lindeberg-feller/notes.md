---
title: Notes
---

## History

Aleksandr Lyapunov proved the central limit theorem in 1901 for independent terms with different laws, under his condition on the moments of the order $2 + \delta$ [@lyapunov1901]. Jarl Waldemar Lindeberg found the weaker condition that now has his name in 1922 [@lindeberg1922]. His proof did not use characteristic functions: he replaced the terms by normal ones, one at a time, as in @thm:lind-replacement. William Feller proved in 1936 that the condition is also necessary when each term is small [@feller1936], and Paul Lévy found the same result at about the same time.

Karl Pearson introduced the chi-squared statistic in 1900, to test whether data fit a model [@pearson1900]. The limit law of @prop:lind-pearson was the reason for his test. Andrew Berry in 1941 and Carl-Gustav Esseen in 1942 proved the bound on the error of the normal approximation, independently of each other [@berry1941] [@esseen1942]. The constant has come down from Esseen's $7.59$ to the value $0.4748$ of Irina Shevtsova [@shevtsova2011].

Lévy studied the stable laws in his book of 1925 [@levy1925]. Boris Gnedenko and Andrey Kolmogorov collected the theory of limits of sums of independent variables, with the domains of attraction and the infinitely divisible laws, in a book of 1949 [@gnedenkokolmogorov1954]. John Chambers, Colin Mallows and Bernhard Stuck gave the method that the Go program uses to simulate stable laws [@chambersmallowsstuck1976].

## Where it goes

Chapter 8 asks a different question about the same sums. The central limit theorem describes deviations of the order $\sqrt{n}$, and Cramér's theorem describes the exponentially small probabilities of deviations of the order $n$. Central limit theorems for dependent terms, such as martingale differences, keep the structure of the proof of @thm:lind-lindeberg-feller and replace independence by a condition on the conditional variances. Brownian motion in Chapter 13 is the limit of random walks, and its increments are Gaussian vectors. In P2, @thm:lind-multivariate and @prop:lind-pearson are the basis of large-sample tests.

## Further reading

Rick Durrett (2019) proves the Lindeberg-Feller theorem, the Berry-Esseen theorem and the convergence to stable laws, with many examples [@durrett2019, Sections 3.4 and 3.8]. Patrick Billingsley (1995) gives the Lindeberg and Lyapunov theorems and the multivariate theorem [@billingsley1995, Sections 27 and 29]. William Feller's second volume proves the smoothing inequality and the Berry-Esseen bound for terms with different laws, and treats stable and infinitely divisible laws in depth [@feller1971].

## Lean

Mathlib proves the central limit theorem for independent real variables with the same law as `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum`, in the file `CentralLimitTheorem.lean`, and @exr:lind-lean uses it. The step with characteristic functions is `charFun_inv_sqrt_mul_sum`. Gaussian vectors are `ProbabilityTheory.multivariateGaussian μ S` on `EuclideanSpace ℝ ι`, with the characteristic function `charFun_multivariateGaussian` for a positive semidefinite `S`. The class `IsGaussian` asks that every continuous linear form has a normal law, as in part 3 of @prop:lind-gaussian-linear. The Cramér-Wold device is `tendstoInDistribution_iff_tendstoInDistribution_inner`. The Pareto and Cauchy laws are `paretoMeasure` and `cauchyMeasure`. Lindeberg's condition, the Berry-Esseen theorem and the stable laws were not found in Mathlib.
