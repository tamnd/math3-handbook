---
title: Fuel and weight
---

J. R. Quinlan used a table of 398 cars in 1993 to compare methods that predict the fuel economy of a car [@quinlan1993]. The cars are of the model years 1970 to 1982. For each car the table gives the miles per gallon, the number of cylinders, the displacement, the horsepower, the weight in pounds, the acceleration, the model year, the region of origin and the name. Chapter 1 loaded it as Auto MPG. Six cars lack the horsepower, so in this chapter we use the 392 complete cars throughout.

The response $y$ is the fuel economy in miles per gallon, mpg for short. A large value is good: the car goes far on one gallon. The fuel that a car uses for a fixed distance is proportional to $1/y$, and @sec:linm-diagnostics asks which of the two scales suits a linear model better. The question of the chapter is how the fuel economy depends on the weight and the horsepower, and how to fit this dependence well.

## The line

@fig:linm-opening shows the fuel economy against the weight. Heavy cars go fewer miles on a gallon, and the sample correlation is $-0.832$. Write $x_i$ for the weight of car $i$ in units of 1000 pounds. The least-squares line of S22 is the line $b_0 + b_1 x$ that makes the sum of the squared vertical distances from the points least. For the cars it is
$$ \hat y = 46.217 - 7.647\, x . $$ {#eq:linm-line}
So each extra 1000 pounds costs 7.6 miles per gallon on average, and a car of 3000 pounds gets $46.217 - 3 \times 7.647 = 23.27$ miles per gallon from the line. The sum of the squared residuals is $\mathrm{RSS} = 7321.2$. Against the total sum of squares $\sum_i (y_i - \bar y)^2 = 23819.0$, the line explains the fraction
$$ R^2 = 1 - \frac{\mathrm{RSS}}{\sum_i (y_i - \bar y)^2} = 0.693 $$
of the variation, the square of the correlation.

## The linear model recalled

P2 Chapter 10 put this line in a general frame. A [[linear-regression-model|linear regression model]] says that
$$ y = X \beta + \varepsilon , $$ {#eq:linm-model}
where $y \in \mathbb{R}^n$ holds the responses, the [[design-matrix|design matrix]] $X \in \mathbb{R}^{n \times p}$ holds the regressors, $\beta \in \mathbb{R}^p$ is unknown, and the errors $\varepsilon$ have mean 0 (@def:ols-design-matrix). For the line, $X = [\mathbf{1} \ x]$ and $p = 2$. When $X$ has rank $p$, the [[least-squares-estimator|least squares estimator]] is
$$ \hat\beta = (X^{\mathsf T} X)^{-1} X^{\mathsf T} y , $$
the unique solution of the [[normal-equations|normal equations]] $X^{\mathsf T} X \hat\beta = X^{\mathsf T} y$ (@thm:normal-equations, @thm:ols-estimator-formula).

The fitted values are $\hat y = X \hat\beta = H y$, with the [[hat-matrix|hat matrix]] $H = X (X^{\mathsf T} X)^{-1} X^{\mathsf T}$. P2 proved that $H$ is symmetric and idempotent with trace $p$, so it is the [[orthogonal-projection|orthogonal projection]] onto the column space of $X$ (@prop:ols-hat-properties). The [[residual]] $r = y - \hat y = (I - H) y$ lies in the [[orthogonal-complement|orthogonal complement]] of the column space, so $X^{\mathsf T} r = 0$. When $X$ has a column of ones, the residuals add up to 0. @exr:linm-lean proves the fact about the complement in Lean.

If the errors are independent with the same variance $\sigma^2$, then $s^2 = \mathrm{RSS}/(n - p)$ estimates $\sigma^2$ without bias. For the line, $s = \sqrt{7321.2/390} = 4.33$ miles per gallon. This is the typical size of a residual, and @fig:linm-opening shows that it is not the same for all weights.

Nothing in @eq:linm-model asks that the columns of $X$ be the raw measurements. A column can be any fixed function of the data: a power of the horsepower, its logarithm, an indicator of a region, a product of two columns. The model stays linear in $\beta$, and all the theory of P2 still applies. This freedom is the subject of @sec:linm-basis and @sec:linm-categorical.

## Two predictors

The horsepower also predicts the fuel economy. Its line is $\hat y = 39.936 - 0.1578\, \text{hp}$ with $R^2 = 0.606$, less than for the weight. With both predictors, and the weight in 1000 pounds,
$$ \hat y = 45.640 - 5.794\, \text{weight} - 0.0473\, \text{hp} , \qquad \mathrm{RSS} = 6993.8 , \quad R^2 = 0.706 . $$ {#eq:linm-two}
The coefficient of the weight changes from $-7.65$ to $-5.79$ when the horsepower enters. The weight and the horsepower have the correlation 0.865, because heavy cars have large engines. In @eq:linm-two the coefficient compares cars of the same horsepower, and part of what the weight seemed to do in @eq:linm-line was the work of the engine. The value of $R^2$ rises only from 0.693 to 0.706: most of what the horsepower tells is in the weight already.

## What the line misses

@fig:linm-opening shows more than a line can say, and each of the next sections takes up one point.

- The fit must first be computed well. The normal equations square the condition number, and the raw columns give a large one (@sec:linm-computing).
- The cloud bends. Light cars lose fuel economy fast as the weight grows, and heavy cars slowly. Curves are linear models in a basis of functions (@sec:linm-basis).
- The cars come from three regions, and the line of each region can differ (@sec:linm-categorical).
- The residuals have a pattern, and their spread grows with the fuel economy (@sec:linm-diagnostics).
- A few light cars lie far above the line. One bad value can carry a least squares fit anywhere (@sec:linm-robust).
- A buyer may care about the worst cars of a given weight, not the average one (@sec:linm-quantile).

::: check chk:linm-opening
1. What fuel economy does @eq:linm-line give for a car of 4000 pounds?
2. Why do the residuals of a model with an intercept add up to 0?
3. Why can the coefficient of the weight change when the horsepower enters the model?
:::
