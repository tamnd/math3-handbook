---
title: "Comparing two proportions"
---

Many questions compare two groups. Did more people use the bus this year than last year? Do more girls than boys play an instrument? Each group gives a sample proportion, and each sample proportion has its own chance error. In this section we find the standard error of the difference and build an interval for the difference of two proportions.

## The spread of a difference

Take two populations with the proportions $p_1$ and $p_2$. Take a random sample of size $n_1$ from the first and an independent random sample of size $n_2$ from the second. Let $\hat{p}_1$ and $\hat{p}_2$ be the two sample proportions. The parameter that we want is $p_1 - p_2$, and the natural estimate is $\hat{p}_1 - \hat{p}_2$.

::: theorem thm:cfi-difference (The spread of a difference)
For independent random samples, drawn with replacement,
$$ E(\hat{p}_1 - \hat{p}_2) = p_1 - p_2 \quad \text{and} \quad \operatorname{SE}(\hat{p}_1 - \hat{p}_2) = \sqrt{\frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2}} . $$
:::

::: proof
By the linearity of expectation and @thm:sdi-proportion, $E(\hat{p}_1 - \hat{p}_2) = E(\hat{p}_1) - E(\hat{p}_2) = p_1 - p_2$. So $\hat{p}_1 - \hat{p}_2$ is an unbiased estimate of $p_1 - p_2$.

For the spread, write $Y = -\hat{p}_2$. Then $E(Y) = -p_2$ and $Y - E(Y) = -(\hat{p}_2 - p_2)$. The square of this is $(\hat{p}_2 - p_2)^2$, so $\operatorname{Var}(Y) = \operatorname{Var}(\hat{p}_2)$. The samples are independent, so $\hat{p}_1$ and $Y$ are independent. @thm:sdi-variance-sum with two terms gives
$$ \operatorname{Var}(\hat{p}_1 - \hat{p}_2) = \operatorname{Var}(\hat{p}_1) + \operatorname{Var}(\hat{p}_2) = \frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2} , $$
by @thm:sdi-proportion. The standard error is the square root of the variance.
:::

The variances add, also for a difference. The standard errors do not add: the standard error of the difference is smaller than $\operatorname{SE}(\hat{p}_1) + \operatorname{SE}(\hat{p}_2)$. This is the theorem of Pythagoras for chance errors. The two errors are like the two legs of a right triangle, and the error of the difference is like the hypotenuse.

Is the difference close to normal? When the two samples have the same size $n$, pair the first draw of sample 1 with the first draw of sample 2, and so on. Each pair gives the value $D_i = X_i - Y_i$, which is $1$, $0$ or $-1$. Then
$$ \hat{p}_1 - \hat{p}_2 = \frac{D_1 + D_2 + \cdots + D_n}{n} $$
is the mean of $n$ independent draws of the same kind. The population is the list of all pairs, one member of population 1 with one member of population 2. So the central limit theorem of Chapter 8 applies, and $\hat{p}_1 - \hat{p}_2$ is close to normal when $n$ is large. When the sizes differ, the difference is also close to normal for large samples, but this book does not prove that case.

## The interval for a difference

As in Section 2, we put $\hat{p}_1$ and $\hat{p}_2$ in place of $p_1$ and $p_2$ in the standard error.

::: definition def:cfi-difference-interval (The interval for a difference of proportions)
For independent random samples of sizes $n_1$ and $n_2$, the 95% confidence interval for $p_1 - p_2$ is
$$ (\hat{p}_1 - \hat{p}_2) \pm 1.96\sqrt{\frac{\hat{p}_1(1 - \hat{p}_1)}{n_1} + \frac{\hat{p}_2(1 - \hat{p}_2)}{n_2}} . $$
:::

Use the interval when each of the two samples has at least 10 successes and 10 failures. For other levels, put the critical value $z^{*}$ of Section 3 in place of 1.96.

::: example ex:cfi-bus (The bus)
A city asks a random sample of 500 adults whether they use the bus every week. In year 1, 52% say yes. In year 2 an independent random sample of 500 adults gives 60%. The two standard errors are
$$ \sqrt{\frac{0.52 \cdot 0.48}{500}} \approx 0.0223 \quad \text{and} \quad \sqrt{\frac{0.60 \cdot 0.40}{500}} \approx 0.0219 . $$
The standard error of the difference is $\sqrt{0.0223^2 + 0.0219^2} \approx 0.0313$, and the margin of error is $1.96 \cdot 0.0313 \approx 0.061$. The 95% interval for $p_2 - p_1$ is from $0.08 - 0.061 = 0.019$ to $0.08 + 0.061 = 0.141$. The whole interval is above 0, so the data show that bus use grew. The growth is between about 2 and 14 percentage points.
:::

@fig:cfi-two shows the same data in two ways. On the left are the 95% intervals for the two years. On the right is the 95% interval for the difference.

::: figure fig:cfi-two {fig=s22-cfi-two width=1}
The bus polls of @ex:cfi-bus. (a) The 95% interval for year 1 is from 0.476 to 0.564, and for year 2 from 0.557 to 0.643; they overlap in the grey strip. (b) The 95% interval for the difference is from 0.019 to 0.141 and does not contain 0.
:::

::: pitfall
Do not compare two proportions by checking whether their intervals overlap. In @fig:cfi-two the two intervals overlap, but the interval for the difference does not contain 0. The margin of the difference is about 0.061, and the sum of the two margins is about 0.087. Overlap of the two intervals does not show that the proportions can be equal.
:::

The method needs two independent samples. If the same 500 adults answer in both years, the two proportions are not independent, and @thm:cfi-difference does not apply.

::: check chk:cfi-difference
1. A random sample of 400 girls has 30% who play an instrument, and an independent random sample of 400 boys has 20%. Find the 95% interval for the difference.
2. Does the interval of question 1 contain 0? What does that tell you?
3. Why is the standard error of the difference not the sum of the two standard errors?
:::
