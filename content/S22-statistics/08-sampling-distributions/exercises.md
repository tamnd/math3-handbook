---
title: Exercises
---

::: exercise exr:sdi-name {level=1}
Say for each number in italics whether it is a parameter or a statistic. (a) Of all 640 students of a school, *35%* come by bus. (b) A sample of 80 of them has the mean travel time of *18.5* minutes. (c) In a test of 200 eggs from a farm, *4%* were broken.
:::

::: exercise exr:sdi-phat {level=1}
A survey asks 1500 adults at random whether they read a book last month, and 840 say yes. Name the population, the parameter and the statistic, and compute $\hat{p}$.
:::

::: exercise exr:sdi-se-calc {level=1}
Find $\operatorname{SE}(\hat{p})$ for $p = 0.3$ and (a) $n = 100$, (b) $n = 400$. Compare the two answers with the square root law.
:::

::: exercise exr:sdi-se-mean {level=1}
A population has the SD $\sigma = 15$. Find the standard error of $\bar{x}$ for random samples of (a) 25, (b) 100 members.
:::

::: exercise exr:sdi-four {level=1}
A sample of 50 gives a standard error of 0.07 for $\hat{p}$. About how large must the sample be for a standard error of 0.035? Of 0.0175?
:::

::: exercise exr:sdi-var-sum {level=1}
The random variables $X$, $Y$ and $Z$ are independent, with the variances 1, 4 and 4. Find the variance and the SD of $X + Y + Z$.
:::

::: exercise exr:sdi-exact-small {level=2}
Let $p = 0.2$ and $n = 4$. Give the sampling distribution of $\hat{p}$ as a table, and check that $E(\hat{p}) = 0.2$.
:::

::: exercise exr:sdi-four-rolls {level=2}
Find the expected value and the standard error of the mean of 4 rolls of a fair die. Compare with @fig:sdi-dice.
:::

::: exercise exr:sdi-poll-normal {level=2}
A poll asks 400 voters at random, and the true proportion for a party is 0.5. Use the normal curve to find the chance that the poll gives 55% or more. Use $\Phi(2) \approx 0.977$.
:::

::: exercise exr:sdi-bags {level=2}
A machine fills bags of rice with the mean 500 g and the SD 6 g. An inspector weighs 9 bags at random and computes their mean. Find the standard error of the mean, and use the normal curve to find the chance that the mean is below 497 g. Use $\Phi(1.5) \approx 0.933$.
:::

::: exercise exr:sdi-rule {level=2}
Use the rule of 10 successes and 10 failures. For which of these is the normal curve a good approximation for $\hat{p}$? (a) $n = 30$, $p = 0.2$. (b) $n = 200$, $p = 0.1$. (c) $n = 1000$, $p = 0.005$.
:::

::: exercise exr:sdi-total {level=2}
Apples from a farm have the mean mass 150 g and the SD 20 g. A box holds 25 apples drawn at random. Find the expected value and the SD of the total mass of the box.
:::

::: exercise exr:sdi-town-country {level=2}
One poll asks 1000 voters in a town of 20000 voters. Another asks 1000 voters in a country of 80 million voters. In both places, the true proportion is about 0.5. Which poll has the smaller standard error? Explain.
:::

::: exercise exr:sdi-margin {level=2}
A poll asks 2500 voters at random, and the true proportion is 0.5. Find $\operatorname{SE}(\hat{p})$. Between which two values does $\hat{p}$ lie in about 95% of all such polls? Compare with the poll of 1000 voters in Section 5.
:::

::: exercise exr:sdi-product-fail {level=3}
Let $X$ take the values $-1$, 0 and 1, each with the chance $\frac13$, and let $Y = X^2$. Show that $E(XY) = E(X)E(Y)$, but that $X$ and $Y$ are not independent. What does this say about the converse of @lem:sdi-product?
:::

::: exercise exr:sdi-difference {level=3}
Let $X$ and $Y$ be independent random variables with finitely many values. Prove that $\operatorname{Var}(X - Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.
:::

::: exercise exr:sdi-max-pq {level=3}
Prove that $p(1 - p) \le \frac14$ for every $p$, with equality only for $p = \frac12$. Deduce that $\operatorname{SE}(\hat{p}) \le \frac{1}{2\sqrt{n}}$ for every $p$.
:::

::: exercise exr:sdi-sample-size {level=3}
How large must a sample be so that $\operatorname{SE}(\hat{p}) \le 0.01$ for every value of $p$? Use @exr:sdi-max-pq.
:::

::: exercise exr:sdi-two-groups {level=3}
Two independent random samples give $\hat{p}_1$ from a population with $p_1$ and $n_1$, and $\hat{p}_2$ from a population with $p_2$ and $n_2$. Prove that the SD of $\hat{p}_1 - \hat{p}_2$ is $\sqrt{\frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2}}$. Compute it for $p_1 = 0.5$, $n_1 = 400$, $p_2 = 0.4$, $n_2 = 600$.
:::

::: exercise exr:sdi-sim-check {level=3}
In @fig:sdi-simulate the SD of the 1000 simulated values of $\hat{p}$ for $n = 25$ was 0.095, but @thm:sdi-proportion gives 0.098. Is something wrong? Explain where the difference comes from, and what happens to it with 100000 simulated samples.
:::

::: exercise exr:sdi-de-moivre {level=4 source=demoivre1756}
A fair coin is tossed 3600 times. (a) Find the expected value and the SD of the number of heads. (b) Use the normal curve to find the chance that the number of heads is from 1770 to 1830. (c) With a computer, find the exact binomial chance and compare.
:::

::: exercise exr:sdi-without {level=4 source=freedman2007}
A population has $N \ge 2$ members, and $M$ of them have a property, so $p = \frac{M}{N}$. Draw 2 members at random without replacement, and let $\hat{p}$ be the proportion with the property. Prove that $E(\hat{p}) = p$ and
$$ \operatorname{Var}(\hat{p}) = \frac{p(1 - p)}{2} \cdot \frac{N - 2}{N - 1} . $$
Explain why this is close to the value $\frac{p(1 - p)}{2}$ with replacement when $N$ is large.
:::

## Talk about it

1. Explain to a friend in your own words why the mean of 25 rolls of a die varies less than a single roll. Use the words "sampling distribution" and "standard error".
2. A poll of 1000 people has about the same error in a small town as in a large country. Many people find this hard to believe. How would you convince them?
3. Project. Each student stands near the school for ten minutes and records the colours of the next 25 cars, and computes the proportion of white cars. Put all the proportions of the class in a dot plot. Use the proportion of all the cars together as $p$, compute $\operatorname{SE}(\hat{p})$ for $n = 25$, and compare it with the spread of the dot plot.
