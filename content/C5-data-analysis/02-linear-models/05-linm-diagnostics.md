---
title: Diagnostics on real data
---

A fit always gives numbers, whether the model is right or not. P2 Chapter 10 gave three tools to check it: the residual plot (@fig:ols-residual-plot), the [[hat-value|hat values]] (@def:ols-hat-value) and [[cooks-distance|Cook's distance]] (@def:ols-cooks-distance). On the small examples of P2 a glance was enough. Here we use them on 392 cars, where the patterns are weaker and the plot must be read with care.

## A curve in the residuals

Fit the fuel economy by the line in the horsepower, $\hat y = 39.936 - 0.1578\, \text{hp}$. If the model is right, the residuals scatter about 0 with no pattern against the fitted values. @fig:linm-residuals shows that they do not.

::: figure fig:linm-residuals {fig=c5-linm-residuals width=0.85}
The residuals of the line of the fuel economy in the horsepower against the fitted values, which run from 3.6 to 32.7 miles per gallon. The points lie mostly above 0 at both ends and below 0 in the middle. The accent curve is the quadratic fit minus the line: it falls from 11.1 at the left end to $-2.35$ near the fitted value 20.2 and rises to 5.4 at the right end.
:::

The pattern is a U. Group the cars by the horsepower: the mean residual is $+2.82$ for the 85 cars below 75 horsepower, $-1.33$ for the 240 cars from 75 to 149, and $+1.17$ for the 67 cars from 150 up. Of the 99 cars with a fitted value above 28, 74 percent have a positive residual. The line is too low for small engines and for large ones, and too high in between. This is the bend of @sec:linm-basis seen from the residuals, where it is easier to see than in the scatter plot, because the trend is gone.

There are two fixes. A basis expansion adds curvature: the quadratic gives $R^2 = 0.688$ and the spline of @fig:linm-spline-fit $R^2 = 0.702$, against 0.606 for the line. A transformation of the predictor can also straighten the plot. The line in $\log \text{hp}$ is $\hat y = 108.70 - 18.582 \log \text{hp}$, with $R^2 = 0.668$, and it has one coefficient fewer than the quadratic. The logarithm says that each doubling of the horsepower costs $18.582 \log 2 = 12.9$ miles per gallon, at any horsepower.

## A spread that grows

@fig:linm-residuals shows a second pattern. The residuals spread more on the right, where the fitted fuel economy is high. Their standard deviation is 3.58 for the 40 cars with a fitted value below 15, 3.43 for the 155 cars from 15 to 25, and 5.45 for the 197 cars from 25 up. The line in the weight shows the same thing: split the cars into thirds by the fitted value, and the standard deviations of the residuals are 2.67, 4.34 and 5.35 from the lowest third to the highest.

A spread that grows with the mean breaks the assumption of equal variance. The least squares estimator stays unbiased, but its standard errors from P2 are wrong, and the cars with a large spread pull on the fit more than they should. [[weighted-least-squares|Weighted least squares]] with known variances is one cure (@def:nlm-gls). A change of the scale of the response is another, and often a better one.

## Transformations of the response

The fuel economy $y$ is a distance per gallon. The fuel use $100/y$, in gallons per 100 miles, is the reciprocal. Physics suggests that the fuel use, not the fuel economy, is roughly linear in the weight: the work against the rolling resistance and the work to speed the car up both grow in proportion to its mass, and only the air drag does not. The logarithm $\log y$ lies between the two scales, and on it a coefficient is a relative change. The table compares the three responses, each fitted by least squares on the weight, the horsepower or both.

| response | $R^2$ on weight | $R^2$ on hp | $R^2$ on both |
| --- | --- | --- | --- |
| $y$ | 0.693 | 0.606 | 0.706 |
| $\log y$ | 0.767 | 0.689 | 0.788 |
| $100/y$ | 0.783 | 0.731 | 0.815 |

The values of $R^2$ measure the variation of different responses, so they do not compare the scales directly. A fair comparison maps each fit back to miles per gallon. The fit of $\log y$ on the weight then gives $R^2 = 0.711$ for $y$, and the fit of $100/y$ gives 0.697, against 0.693 for the line in $y$. The spread decides more. With the cars split into thirds by the fitted value, the standard deviations of the residuals are these.

| response | lowest third | middle third | highest third | largest over smallest |
| --- | --- | --- | --- | --- |
| $y$ | 2.67 | 4.34 | 5.35 | 2.0 |
| $\log y$ | 0.141 | 0.178 | 0.172 | 1.3 |
| $100/y$ | 0.591 | 0.777 | 0.916 | 1.5 |

The fuel use reverses the pattern: now the heavy cars, with a high fuel use, spread most. The logarithm gives the most even spread. Its line is $\log y = 4.142 - 0.3505\, x$, with $x$ in 1000 pounds. Since $e^{-0.3505} = 0.704$, each extra 1000 pounds lowers the fuel economy by about 29.6 percent, whatever the weight. The fuel use has the line $100/y = -0.380 + 1.734\, x$: each extra 1000 pounds costs 1.73 gallons per 100 miles. Its intercept is near 0, as the physics suggests. For the rest of the chapter we keep $y$ itself, since the robust and the quantile fits handle a changing spread in their own ways.

## Hat values and Cook's distance

For the line of $y$ in the weight, the hat values add up to $p = 2$ and lie between 0.0026 and 0.0191 (@prop:ols-hat-value-bounds). The largest is that of the Pontiac Safari station wagon, at 5140 pounds the heaviest car. A common rule marks the cars with $h_{ii} > 2p/n = 0.0102$, and 23 cars pass it, all at the light or the heavy end. None of them has much leverage in absolute terms, because 392 cars share the fit.

P2 wrote Cook's distance as $D_i = e_i^2 h_{ii} / (p s^2 (1 - h_{ii})^2)$, with the residual $e_i$ (@eq:ols-cook-formula). The five largest are these.

| car | $D_i$ | $h_{ii}$ | residual | weight | mpg |
| --- | --- | --- | --- | --- | --- |
| Mazda GLC | 0.0383 | 0.0052 | 16.52 | 2110 | 46.6 |
| Honda Civic 1500 GL | 0.0299 | 0.0071 | 12.53 | 1850 | 44.6 |
| VW Rabbit C (diesel) | 0.0285 | 0.0054 | 14.03 | 2085 | 44.3 |
| VW Pickup | 0.0272 | 0.0051 | 14.07 | 2130 | 44.0 |
| VW Dasher (diesel) | 0.0244 | 0.0040 | 15.04 | 2335 | 43.4 |

All five are light cars with a large positive residual and a small hat value, and two of them have diesel engines. No $D_i$ comes near 1, so no single car changes the fit much. The cars are not errors: the Mazda GLC did reach 46.6 miles per gallon. They are cars that the model does not describe, since the file has no column for the kind of fuel. A diagnostic marks them, and a model should neither drop them in silence nor let them steer the fit. @sec:linm-robust gives fits that respect this.

::: check chk:linm-diagnostics
1. What pattern in a residual plot says that the model misses a curve, and what pattern says that the variance is not constant?
2. Why can a car with a large residual have a small Cook's distance?
3. A coefficient of $\log y$ on $x$ is $-0.35$. By what percentage does $y$ change when $x$ grows by 1?
:::
