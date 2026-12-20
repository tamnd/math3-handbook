---
title: Fuel and weight
---

J. R. Quinlan used a table of 398 cars of the model years 1970 to 1982 to compare methods that predict the fuel economy [@quinlan1993]. Chapter 1 loaded it as Auto MPG. Six cars lack the horsepower, so we use the 392 complete cars throughout.

The response $y$ is the fuel economy in miles per gallon, mpg for short. The fuel that a car uses for a fixed distance is proportional to $1/y$, and @sec:linm-diagnostics asks which scale suits a linear model better.

## The line

@fig:linm-opening shows the fuel economy against the weight. Heavy cars go fewer miles on a gallon, and the sample correlation is $-0.832$. Write $x_i$ for the weight of car $i$ in units of 1000 pounds. The least-squares line of S22 is the line $b_0 + b_1 x$ that makes the sum of the squared vertical distances from the points least. For the cars it is
$$ \hat y = 46.217 - 7.647\, x . $$ {#eq:linm-line}
So each extra 1000 pounds costs 7.6 miles per gallon on average, and a car of 3000 pounds gets 23.27 from the line. The sum of the squared residuals is $\mathrm{RSS} = 7321.2$. Against the total sum of squares $\sum_i (y_i - \bar y)^2 = 23819.0$, the line explains the fraction
$$ R^2 = 1 - \frac{\mathrm{RSS}}{\sum_i (y_i - \bar y)^2} = 0.693 $$
of the variation, the square of the correlation.

## The linear model recalled

P2 Chapter 10 put this line in a general frame. A [[linear-regression-model|linear regression model]] says that
$$ y = X \beta + \varepsilon , $$ {#eq:linm-model}
where $y \in \mathbb{R}^n$ holds the responses, the [[design-matrix|design matrix]] $X \in \mathbb{R}^{n \times p}$ holds the regressors, $\beta \in \mathbb{R}^p$ is unknown, and the errors $\varepsilon$ have mean 0 (@def:ols-design-matrix). For the line, $X = [\mathbf{1} \ x]$ and $p = 2$. When $X$ has rank $p$, the [[least-squares-estimator|least squares estimator]] is
$$ \hat\beta = (X^{\mathsf T} X)^{-1} X^{\mathsf T} y , $$
the unique solution of the [[normal-equations|normal equations]] $X^{\mathsf T} X \hat\beta = X^{\mathsf T} y$ (@thm:normal-equations, @thm:ols-estimator-formula).

The fitted values are $\hat y = X \hat\beta = H y$, with the [[hat-matrix|hat matrix]] $H = X (X^{\mathsf T} X)^{-1} X^{\mathsf T}$. P2 proved that $H$ is symmetric and idempotent with trace $p$, so it is the [[orthogonal-projection|orthogonal projection]] onto the column space of $X$ (@prop:ols-hat-properties). The [[residual]] $r = y - \hat y = (I - H) y$ lies in the [[orthogonal-complement|orthogonal complement]] of the column space, so $X^{\mathsf T} r = 0$. When $X$ has a column of ones, the residuals add up to 0. @exr:linm-lean proves the fact about the complement in Lean.

Nothing in @eq:linm-model asks that the columns of $X$ be the raw measurements. A column can be any fixed function of the data, such as a power, a logarithm, an indicator or a product of two columns. The model stays linear in $\beta$, and the theory of P2 still applies.

## Two predictors

The horsepower also predicts the fuel economy. Its line is $\hat y = 39.936 - 0.1578\, \text{hp}$ with $R^2 = 0.606$, less than for the weight. With both predictors, and the weight in 1000 pounds,
$$ \hat y = 45.640 - 5.794\, \text{weight} - 0.0473\, \text{hp} , \qquad \mathrm{RSS} = 6993.8 , \quad R^2 = 0.706 . $$ {#eq:linm-two}
The coefficient of the weight changes from $-7.65$ to $-5.79$ when the horsepower enters, because heavy cars have large engines. In @eq:linm-two it compares cars of the same horsepower.

## What the line misses

Each of the next sections takes up one point.

- The fit must be computed well, and the normal equations square the condition number (@sec:linm-computing).
- The cloud bends, and curves are linear models in a basis of functions (@sec:linm-basis).
- The cars come from three regions, whose lines can differ (@sec:linm-categorical).
- The residuals have a pattern, and their spread grows with the fuel economy (@sec:linm-diagnostics).
- One bad value can carry a least squares fit anywhere (@sec:linm-robust).
- A buyer may care about the worst cars of a given weight, not the average one (@sec:linm-quantile).

::: check chk:linm-opening
1. What fuel economy does @eq:linm-line give for a car of 4000 pounds?
2. Why do the residuals of a model with an intercept add up to 0?
3. Why can the coefficient of the weight change when the horsepower enters the model?
:::
