---
title: Notes
---

## History

The chi-squared law of the sample variance is older than its name. Friedrich Robert Helmert, a geodesist, studied in 1876 the precision of a formula for the probable error of observations. He found the law of the sum of squared deviations of normal errors with the orthogonal change of variables of @def:sdist-helmert-matrix [@helmert1876; @miller2026h]. Karl Pearson met the same law in 1900 in his test of fit, where he wrote the statistic as $\chi^2$, and the law took its name from his symbol [@pearson1900].

Gosset's paper of 1908 and Fisher's geometric proof of 1915 are told at the end of @sec:sdist-t [@student1908; @fisher1915; @hanley2008]. Fisher worked with $z = \frac12 \ln F$ for the ratio of two variances. George Snedecor tabulated the ratio itself in 1934 and named it $F$ in honour of Fisher, who did not like the letter [@snedecor1934; @miller2026f]. The converse of @thm:sdist-normal-sample, that the independence of $\overline{X}$ and $S^2$ forces a normal law, is due to Eugene Lukacs in 1942 [@lukacs1942].

Evgeny Slutsky proved his theorem in 1925, in a long paper on the limits of random sequences [@slutsky1925]. Jay Ver Hoef traced the delta method to a note of Robert Dorfman in 1938 [@verhoef2012].

## Where it goes

The rest of P2 rests on this chapter. Chapter 5 turns the studentized mean and $\frac{(n - 1)S^2}{\sigma^2}$ into confidence intervals, and Chapter 6 into tests. Chapters 10 to 12 apply @thm:sdist-projection-chi-squared to the residuals of a linear model: the residual sum of squares is $\sigma^2$ times a $\chi^2(n - p)$ variable, and the $F$ statistic of the analysis of variance is a ratio of two independent chi-squared variables. Cochran's theorem in Chapter 12 splits $\lVert \mathbf{Z} \rVert^2$ into many independent pieces at once.

P7 Mathematical Statistics takes the delta method to several dimensions, proves the asymptotic law of quantiles, and uses Slutsky's theorem for estimators defined by equations. P15 High-Dimensional Statistics studies the normal vector when $p$ grows with $n$, where $S^2$ and the sample covariance matrix behave in new ways. P18 Distribution-Free Inference replaces the laws of this chapter by permutation and rank arguments that need no normal data. In machine learning, normal vectors model noise and latent variables, and the Gaussian processes of regression are normal vectors indexed by points.

## Further reading

Joseph Blitzstein and Jessica Hwang (2019) treat the multivariate normal law and the chi-squared, $t$ and $F$ laws with many examples [@blitzstein2019]. Geoffrey Grimmett and David Stirzaker (2020) derive the chi-squared, $t$ and $F$ laws from the normal law, with exercises [@grimmett2020]. Aad van der Vaart (1998) gives Slutsky's lemma, the delta method and the asymptotic law of quantiles in full generality [@vandervaart1998]. Chapter 8 of the DLMF lists the properties of the incomplete gamma and beta functions [@olver2026], and Numerical Recipes explains the series and the continued fractions of @sec:sdist-chi-squared and @sec:sdist-f [@press2007]. Hanley, Julien and Moodie repeat Gosset's simulation in R and read his paper with modern eyes [@hanley2008].

## Lean

The normal law on $\mathbb{R}^p$ is `ProbabilityTheory.multivariateGaussian` in Mathlib, defined as in @def:sdist-mvn: the image of the standard Gaussian `ProbabilityTheory.stdGaussian` under $\mathbf{x} \mapsto \boldsymbol\mu + \Sigma^{1/2}\mathbf{x}$. `ProbabilityTheory.stdGaussian_eq_map_pi_orthonormalBasis` says that the standard Gaussian has independent standard coordinates in any orthonormal basis, which is @prop:sdist-orthogonal-invariance. Sums of independent normal variables are `ProbabilityTheory.gaussianReal_add_gaussianReal_of_indepFun`, and affine maps of one normal variable are `ProbabilityTheory.gaussianReal_map_const_mul` and `ProbabilityTheory.gaussianReal_map_add_const`. The variance of a sum of independent variables, which gives @prop:sdist-mean-of-mean, is `ProbabilityTheory.IndepFun.variance_sum`. Slutsky's theorem is `MeasureTheory.TendstoInDistribution.prodMk_of_tendstoInMeasure_const`, for the pair $(X_n, Y_n)$, with `MeasureTheory.TendstoInDistribution.continuous_comp_prodMk_of_tendstoInMeasure_const` for a continuous function of the pair and `MeasureTheory.TendstoInDistribution.add_of_tendstoInMeasure_const` for the sum. @cor:sdist-studentized-mean sits beside the central limit theorem `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum`. Mathlib has the gamma law `ProbabilityTheory.gammaMeasure`, but no chi-squared, $t$ or $F$ law, so @def:sdist-t, @def:sdist-f, @thm:sdist-projection-chi-squared and @thm:sdist-normal-sample are new.
