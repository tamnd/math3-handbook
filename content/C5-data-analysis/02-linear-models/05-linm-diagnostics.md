---
title: Diagnostics on real data
---

P2 Chapter 10 gave three tools to check a fit: the residual plot (@fig:ols-residual-plot), the [[hat-value|hat values]] (@def:ols-hat-value) and [[cooks-distance|Cook's distance]] (@def:ols-cooks-distance). Here we use them on 392 cars.

## A curve in the residuals

Fit the fuel economy by the line in the horsepower, $\hat y = 39.936 - 0.1578\, \text{hp}$. If the model is right, the residuals scatter about 0 with no pattern against the fitted values. @fig:linm-residuals shows that they do not.

::: figure fig:linm-residuals {fig=c5-linm-residuals width=0.85}
The residuals of the line of the fuel economy in the horsepower against the fitted values, which run from 3.6 to 32.7 miles per gallon. The points lie mostly above 0 at both ends and below 0 in the middle. The accent curve is the quadratic fit minus the line. It falls from 11.1 at the left end to $-2.35$ near the fitted value 20.2 and rises to 5.4 at the right end.
:::

The pattern is a U. The mean residual is $+2.82$ for the 85 cars below 75 horsepower, $-1.33$ for the 240 cars from 75 to 149, and $+1.17$ for the 67 cars from 150 up. This is the bend of @sec:linm-basis, easier to see here because the trend is gone.

There are two fixes. A basis expansion adds curvature: the quadratic gives $R^2 = 0.688$ and the spline of @fig:linm-spline-fit 0.702, against 0.606 for the line. A transformation of the predictor also helps: the line $\hat y = 108.70 - 18.582 \log \text{hp}$ has $R^2 = 0.668$, and each doubling of the horsepower costs 12.9 miles per gallon.

## A spread that grows

@fig:linm-residuals shows a second pattern. The residuals spread more on the right, where the fitted fuel economy is high. For the line in the weight, sort the cars by the fitted value and split them into thirds of 131, 130 and 131 cars. The sample standard deviations of the residuals are 2.67, 4.34 and 5.35 from the lowest third to the highest, and the test `TestThirds` checks them.

A spread that grows with the mean breaks the assumption of equal variance. The estimator stays unbiased, but its standard errors from P2 are wrong. [[weighted-least-squares|Weighted least squares]] with known variances is one cure (@def:nlm-gls). A change of the scale of the response is another.

## Transformations of the response

The fuel economy $y$ is a distance per gallon. The fuel use $100/y$, in gallons per 100 miles, is the reciprocal. Physics suggests that the fuel use is roughly linear in the weight, since the rolling resistance and the work to speed the car up grow with its mass. The logarithm $\log y$ lies between the two scales. The table fits each response on the weight, the horsepower or both.

| response | $R^2$ on weight | $R^2$ on hp | $R^2$ on both |
| --- | --- | --- | --- |
| $y$ | 0.693 | 0.606 | 0.706 |
| $\log y$ | 0.767 | 0.689 | 0.788 |
| $100/y$ | 0.783 | 0.731 | 0.815 |

These values of $R^2$ measure different responses. Mapped back to miles per gallon, the fit of $\log y$ on the weight gives $R^2 = 0.711$ and the fit of $100/y$ gives 0.697, against 0.693. The spread decides more. With the cars in thirds by the fitted value of each fit, made in the same way, the residuals have these standard deviations.

| response | lowest third | middle third | highest third | largest over smallest |
| --- | --- | --- | --- | --- |
| $y$ | 2.67 | 4.34 | 5.35 | 2.0 |
| $\log y$ | 0.141 | 0.178 | 0.172 | 1.3 |
| $100/y$ | 0.591 | 0.777 | 0.916 | 1.5 |

The fuel use reverses the pattern: now the heavy cars spread most. The logarithm gives the most even spread. Its line is $\log y = 4.142 - 0.3505\, x$, with $x$ in 1000 pounds, so each extra 1000 pounds lowers the fuel economy by about 29.6 percent. The fuel use has the line $100/y = -0.380 + 1.734\, x$, with an intercept near 0, as the physics suggests. We keep $y$ itself, since the robust and the quantile fits handle a changing spread in their own ways.

## Hat values and Cook's distance

For the line of $y$ in the weight, the hat values add up to $p = 2$ and lie between 0.0026 and 0.0191 (@prop:ols-hat-value-bounds). The largest is that of the Pontiac Safari station wagon, at 5140 pounds the heaviest car. A common rule marks the cars with $h_{ii} > 2p/n = 0.0102$, and 23 cars pass it, all at the heavy end, from 4456 to 5140 pounds.

P2 wrote Cook's distance as $D_i = e_i^2 h_{ii} / (p s^2 (1 - h_{ii})^2)$, with the residual $e_i$ (@eq:ols-cook-formula). The five largest are these.

| car | $D_i$ | $h_{ii}$ | residual | weight | mpg |
| --- | --- | --- | --- | --- | --- |
| Mazda GLC | 0.0383 | 0.0052 | 16.52 | 2110 | 46.6 |
| Honda Civic 1500 GL | 0.0299 | 0.0071 | 12.53 | 1850 | 44.6 |
| VW Rabbit C (diesel) | 0.0285 | 0.0054 | 14.03 | 2085 | 44.3 |
| VW Pickup | 0.0272 | 0.0051 | 14.07 | 2130 | 44.0 |
| VW Dasher (diesel) | 0.0244 | 0.0040 | 15.04 | 2335 | 43.4 |

All five are light cars with a large positive residual and a small hat value, and two have diesel engines. No $D_i$ comes near 1. The cars are not errors, but the file has no column for the kind of fuel. A model should neither drop them in silence nor let them steer the fit, as @sec:linm-robust does.

::: check chk:linm-diagnostics
1. What pattern in a residual plot says that the model misses a curve, and what pattern says that the variance is not constant?
2. Why can a car with a large residual have a small Cook's distance?
3. A coefficient of $\log y$ on $x$ is $-0.35$. By what percentage does $y$ change when $x$ grows by 1?
:::
