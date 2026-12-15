---
title: Notes
---

## History

Joseph Bertrand put his chord problem near the start of his book on probability in 1889 [@bertrand1889]. For him the three answers showed that "a chord at random" has no meaning until the way of choosing it is given. The problem became the standard warning against the words "at random" for infinite sets. In 1973 Edwin Jaynes argued that a physical problem, such as straws thrown on a circle, fixes the answer $\frac12$ by its invariance under turns, changes of scale and small moves [@jaynes1973].

Irénée-Jules Bienaymé proved in 1853 that the variance of a sum of independent errors is the sum of their variances [@bienayme1853]. He used it to bound the error of a mean, the argument of @ex:jd-sample-mean, some years before the general inequality of Chapter 4. The identity is often called the formula of Bienaymé.

Francis Galton studied the heights of parents and children in 1886 [@galton1886]. He saw the elliptic level curves of the joint table and the regression of the children toward the mean, and with the help of a mathematician he found the bivariate normal law that fits them. In 1901 Karl Pearson fitted lines and planes to clouds of points by the least sum of squared distances [@pearson1901]; his method uses the covariances of the coordinates.

Augustin-Louis Cauchy proved his inequality for sums in 1821 [@cauchy1821], and Hermann Amandus Schwarz proved a form for integrals in 1888 [@steele2004, Chapter 1]. The proof of @thm:cauchy-schwarz-expectation with a quadratic in $t$ follows Schwarz.

George Box and Mervin Muller published their method for normal random numbers in 1958 [@boxmuller1958]. It turns the polar form of @ex:jd-polar-normal into an algorithm, and Chapter 13 uses it.

## Where it goes

Chapter 8 conditions one variable on the other. The conditional density of $Y$ given $X = x$ is $f_{X,Y}(x, y) / f_X(x)$, and for the bivariate normal law it is normal with the mean $\rho x$. This is Galton's regression line. Chapter 9 gives a second proof of the sums of @sec:jd-sums: the generating function of a sum of independent variables is the product of their generating functions. Chapter 10 uses @thm:variance-of-sum for the weak law of large numbers, and Chapter 11 shows that sums of many independent variables are nearly normal. Chapter 13 uses the polar form of the normal pair to simulate normal numbers. N2, Chapter 11 proves the change of variables in the plane that @sec:jd-change-of-variables uses. A course in statistics builds on the covariance: least squares lines, the analysis of variance and the multivariate normal law in any dimension.

## Further reading

William Feller (1968) treats joint distributions of discrete variables, sums and the covariance with many examples [@feller1968]. Geoffrey Grimmett and David Stirzaker (2020) cover joint densities, the change of variables and the bivariate normal law [@grimmett2020]. Joseph Blitzstein and Jessica Hwang (2019) explain joint laws and the multivariate normal law with stories [@blitzstein2019]. Patrick Billingsley (1995) builds product measures and independence from measure theory [@billingsley1995].

## Lean

Mathlib writes the independence of two random variables as `ProbabilityTheory.IndepFun X Y μ`, with the notation `X ⟂ᵢ[μ] Y`. The theorem `ProbabilityTheory.indepFun_iff_measure_inter_preimage_eq_mul` states it as a product rule for events, as in @def:independent-random-variables. The product of expectations is `ProbabilityTheory.IndepFun.integral_mul_eq_mul_integral`. It needs only measurability, since in Mathlib an integral that does not converge is 0. The covariance is `ProbabilityTheory.covariance X Y μ`, with the notation `cov[X, Y; μ]`. Then `ProbabilityTheory.IndepFun.covariance_eq_zero` is part 4 of @prop:jd-covariance-rules, and `ProbabilityTheory.IndepFun.variance_add` is @thm:variance-of-sum for two variables. The law of a sum of independent variables is the convolution of measures `MeasureTheory.Measure.conv`, and `ProbabilityTheory.gaussianReal_conv_gaussianReal` is @ex:jd-normal-sum. The law in many dimensions is `ProbabilityTheory.multivariateGaussian`, which includes the bivariate normal law.
