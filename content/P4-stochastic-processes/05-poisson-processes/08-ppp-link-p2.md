---
title: "Link: testing the Poisson law on data"
---

This section uses the chi-squared test of P2 on the bombs and on the earthquakes. The later chapters do not depend on it.

## Do the counts follow the Poisson law? {#sec:ppp-link-p2 link=P2}

The [[goodness-of-fit-test|goodness-of-fit test]] of P2 compares observed counts $O_1, \ldots, O_k$ in $k$ cells with expected counts $E_1, \ldots, E_k$ by Pearson's statistic $X^2 = \sum_j (O_j - E_j)^2 / E_j$. When the cell probabilities are given, $X^2$ has approximately the law $\chi^2(k - 1)$ under the model (@prop:hyt-pearson-lr). Each parameter that is estimated from the counts by maximum likelihood takes away one more degree of freedom (@prop:hyt-pearson-df).

::: example ex:ppp-clarke-test (Clarke's squares)
The model says that the $576$ counts are independent with the law $\operatorname{Poisson}(\lambda)$, by @def:ppp-poisson. There are $6$ classes, and $\lambda$ is estimated from the data, so the number of degrees of freedom is $6 - 1 - 1 = 4$. The table of the opening gives
$$ X^2 = \frac{(229 - 226.74)^2}{226.74} + \cdots + \frac{(1 - 1.57)^2}{1.57} = 1.17 . $$
The probability of a larger value under $\chi^2(4)$ is $e^{-x/2}(1 + x/2)$ at $x = 1.169$, which is $0.883$. With $5$ degrees of freedom, as if $\lambda$ were known, it would be $0.948$.

Two details need care. The last class has the expected count $1.57$, which is small for the limit law. With the last two classes joined, "$4$ or more" has the counts $8$ and $8.71$. Then $X^2 = 1.018$ with $5 - 1 - 1 = 3$ degrees of freedom, and the p-value is $0.797$. Also, @prop:hyt-pearson-df asks for the estimate from the grouped counts. Here it is $0.929$, close to the mean $0.932$ of the raw counts.
:::

For the earthquakes there is a test with no estimated parameter. If the times form a homogeneous Poisson process, then by @prop:ppp-conditional the $457$ points are independent and uniform given their number. So the counts of the $30$ years are multinomial with the equal probabilities $\frac{1}{30}$, up to the small difference between leap years and other years. The rate has dropped out.

::: example ex:ppp-quake-test (Earthquakes by year)
All expected counts are $457/30 = 15.23$, so
$$ X^2 = \sum_{j=1}^{30} \frac{(O_j - 15.23)^2}{15.23} = \frac{29 \, s^2}{15.23} = 24.51 , $$
where $s^2 = 12.87$ is the sample variance of the $30$ counts. With $29$ degrees of freedom the p-value is $0.703$. The statistic compares the variance with the mean, which are equal for a Poisson law.

The magnitudes can be tested as marks (@ex:ppp-quake-marks). Split the record at the start of $2005$. The first $15$ years have $11$ earthquakes of magnitude $8$ or more and $217$ smaller ones, the last $15$ years $19$ and $210$. If the marks are independent of the times with one law, this is a table of two independent factors. @prop:hyt-independence-test gives $X^2 = 2.246$ with one degree of freedom, and the p-value $0.134$.
:::

None of these tests rejects the Poisson model. A large p-value is not a proof of the model, for two reasons.

The first reason is the power. Suppose that the rate were $15.23 - d$ in every other year and $15.23 + d$ in the years between. The Go test simulates $10^4$ records of $30$ years for each $d$, with seed $7$, and tests at the level $5$ percent. The yearly test rejects in a fraction $0.257$ of the runs for $d = 2$, $0.620$ for $d = 3$ and $0.918$ for $d = 4$. So a rate that swings by $13$ percent about its mean would pass in most cases.

The second reason is that a test looks at one feature. The counts of whole years cannot see what happens within days. In the catalogue, $36$ of the $456$ gaps between neighbouring earthquakes are shorter than one day. The Go test puts $457$ independent uniform points on the $10\,957$ days, $20\,000$ times with seed $8$. The mean number of such gaps is $18.62$ and the standard deviation is $4.10$. Only one run has $36$ or more. So large earthquakes come in close pairs more often than a homogeneous Poisson process allows. One explanation is that a large earthquake makes others more likely for a short time, as aftershocks. Then the counts of disjoint intervals are not independent. The Poisson model describes the years, and it fails for the hours.

We chose the gap of one day after a look at the data, so the exact fraction $1/20\,000$ should not be read as a p-value. The excess over $18.62$ is still more than four standard deviations.

::: check chk:ppp-link-p2
1. Suppose that Clarke had announced the rate $0.93$ before the count. How many degrees of freedom would the test with $6$ classes have?
2. The yearly test gives $X^2 = 24.51$ with $29$ degrees of freedom. What would a value such as $5$ suggest?
3. Why can the yearly test of @ex:ppp-quake-test not detect a rate that is twice as high in each summer as in each winter?
:::
