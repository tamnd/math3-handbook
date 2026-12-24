---
title: Missing values
---

Real tables have holes. Of the 398 cars of Auto MPG, 6 have no horsepower in the file. Two penguins lack all four measurements, and 9 more of the remaining 342 lack the sex. A matrix method needs every entry, so we must decide what to do with the holes, and the right choice depends on why the values are missing.

## Why values are missing

Let $R \in \{0, 1\}^{n \times p}$ record the holes, with $r_{ij} = 1$ when $x_{ij}$ is observed. Think of the rows of $X$ and of $R$ as random. Split $X$ into the observed part $X_{\mathrm{obs}}$ and the missing part $X_{\mathrm{mis}}$.

::: definition def:dmx-missing-mechanisms (Mechanisms of missing data) {lean="none: MAR asks for the law of R given the part X_obs of the data that R itself selects, and Mathlib has no conditional law given such a random part of a vector"}
A table with **missing data** has entries that were not observed, recorded by $R$. The values are

1. missing completely at random (MCAR) if the law of $R$ does not depend on $X$;
2. missing at random (MAR) if the law of $R$ given $X$ depends only on $X_{\mathrm{obs}}$;
3. missing not at random (MNAR) otherwise.
:::

Under MCAR the complete rows are a random sample of all rows. Under MAR the chance that a value is missing may depend on other values that we see, for example the weight of the car. Under MNAR it depends on the missing value itself, as when heavy drinkers skip the question about alcohol. The data cannot tell MAR from MNAR, because the test would need the values that are missing.

## Complete cases

The simplest choice is complete-case analysis: delete every row with a hole. Auto MPG then has 392 cars. This is unbiased under MCAR, and it wastes the other entries of the deleted rows.

The 6 cars without horsepower are not a random sample. Their mean weight is 2503 lb, against 2970 lb for all 398 cars, and their mean fuel economy is 28.0 miles per gallon, against 23.5. The mean economy of the 392 complete cars is 23.45, a little lower than that of all cars. The difference is small here because only 6 rows are gone, but the direction shows that the holes are not MCAR. Since the light cars are the ones missing, the holes may be MAR given the weight.

## Mean imputation

A second choice fills each hole of a column with the mean of the observed values of the column. This keeps all rows, and it changes the spread.

::: proposition prop:dmx-mean-imputation (Mean imputation shrinks the variance)
Let $x_1, \ldots, x_m$ be the observed values of a column, with mean $\bar{x}_m$ and sample variance $s_m^2$, and let the other $n - m$ entries be missing, with $2 \le m < n$. Fill each missing entry with $\bar{x}_m$. The filled column has mean $\bar{x}_m$ and sample variance
$$ s_n^2 = \frac{m - 1}{n - 1} \, s_m^2 . $$
If $s_m^2 > 0$, then $s_n^2 < s_m^2$.
:::

::: proof
The filled column has $m$ values with sum $m \bar{x}_m$ and $n - m$ values equal to $\bar{x}_m$, so its sum is $n \bar{x}_m$ and its mean is $\bar{x}_m$. The filled entries have deviation 0 from this mean, so the sum of squared deviations is $\sum_{i \le m} (x_i - \bar{x}_m)^2 = (m - 1) s_m^2$. Dividing by $n - 1$ gives the formula, and $m - 1 < n - 1$ gives the inequality when $s_m^2 > 0$.
:::

::: lean prop:dmx-mean-imputation
:::

For the horsepower of Auto MPG, $m = 392$ and $n = 398$. The observed variance is 1481.57, and after the six holes are filled with the mean 104.47 it is $1481.57 \cdot 391/397 = 1459.18$. @fig:dmx-missing shows where the filled cars land.

::: figure fig:dmx-missing {fig=c5-dmx-missing width=0.85}
Horsepower against weight for the 398 cars of Auto MPG. The six cars without a horsepower are filled with the mean 104.47 and lie on the dashed line. The three lightest of them, at 1835, 2046 and 2320 lb, sit above almost all cars of similar weight, so these filled points lie off the cloud.
:::

The correlation of horsepower and weight falls from 0.8645 to 0.8606. With 6 holes in 398 rows the damage is small. With many holes, mean imputation makes confidence intervals too narrow and correlations too weak, and @exr:dmx-mean-imputation shows that the mean is the constant fill that shrinks the variance most.

A better fill uses the other columns. A least squares line of horsepower on weight, fitted to the 392 complete cars, is $\widehat{\mathrm{hp}} = -12.18 + 0.03918 \cdot \mathrm{weight}$. It fills the six holes with 68.0, 100.5, 59.7, 101.6, 78.7 and 106.7, so the light Renault cars get a low power. This regression imputation is right on average under MAR given the weight. It still puts the filled points on a line, so it also shrinks the spread. Chapter 8 fills the holes with EM, which accounts for this, and Chapter 12 fills a whole matrix with many holes from the assumption that it has low rank.

::: check chk:dmx-missing
1. A survey asks for income, and people with high incomes refuse more often. Which mechanism is this?
2. A column has the observed values 2, 4, 6 and two holes. Fill them with the mean. What are the variances before and after?
3. Why can complete-case analysis be biased under MAR?
:::
