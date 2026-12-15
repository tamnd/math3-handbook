---
title: "The spread of a sample proportion"
---

The simulation of Section 2 showed that $\hat{p}$ is centred at $p$, and that a sample four times as large has half the spread. In this section we prove both facts. The tool is a rule for the variance of a sum of independent random variables.

Recall from S21 that a random variable $X$ with the expected value $\mu = E(X)$ has the variance $\operatorname{Var}(X) = E\big((X - \mu)^2\big)$, and the standard deviation $\sqrt{\operatorname{Var}(X)}$. If $c$ is a number, then $cX$ has the expected value $c\mu$, so $\operatorname{Var}(cX) = E\big((cX - c\mu)^2\big) = c^2\operatorname{Var}(X)$.

## Independent random variables

::: definition def:sdi-independent (Independent random variables)
Random variables $X_1, X_2, \ldots, X_n$ on one sample space are **independent random variables** if for all values $a_1, a_2, \ldots, a_n$
$$ P(X_1 = a_1 \text{ and } X_2 = a_2 \text{ and } \ldots \text{ and } X_n = a_n) = P(X_1 = a_1)P(X_2 = a_2) \cdots P(X_n = a_n) . $$
:::

Let $X_i$ be 1 when the draw number $i$ of a sample with replacement has the property, and 0 when it does not. The draws are independent trials, so the events "$X_1 = a_1$", ..., "$X_n = a_n$" are independent, and $X_1, \ldots, X_n$ are independent random variables. The same holds for the values of $n$ draws of any kind, as the masses of $n$ apples drawn at random with replacement.

If $X_1, \ldots, X_n$ are independent, then any two of them are independent. For $X_1$ and $X_2$, add the equation of the definition over all values $a_3, \ldots, a_n$. On the left we get $P(X_1 = a_1 \text{ and } X_2 = a_2)$, because the events for the different values of $(a_3, \ldots, a_n)$ do not overlap and together they cover the event "$X_1 = a_1$ and $X_2 = a_2$". On the right, each sum $\sum_{a} P(X_i = a)$ is 1, and we get $P(X_1 = a_1)P(X_2 = a_2)$.

::: lemma lem:sdi-product (The expected value of a product)
If $X$ and $Y$ are independent random variables with finitely many values, then $E(XY) = E(X)E(Y)$.
:::

::: proof
Group the outcomes of the sample space by the pair of values $(X, Y) = (a, b)$. On the group of the pair $(a, b)$, the product $XY$ has the value $ab$, and the group has the probability $P(X = a \text{ and } Y = b)$. So
$$ E(XY) = \sum_{a}\sum_{b} ab \, P(X = a \text{ and } Y = b) = \sum_{a}\sum_{b} a P(X = a) \cdot b P(Y = b) . $$
The double sum is the product $\left(\sum_a aP(X = a)\right)\left(\sum_b bP(Y = b)\right) = E(X)E(Y)$.
:::

::: theorem thm:sdi-variance-sum (The variance of a sum)
If $X_1, X_2, \ldots, X_n$ are independent random variables with finitely many values, then
$$ \operatorname{Var}(X_1 + X_2 + \cdots + X_n) = \operatorname{Var}(X_1) + \operatorname{Var}(X_2) + \cdots + \operatorname{Var}(X_n) . $$
:::

::: proof
Let $\mu_i = E(X_i)$ and $D_i = X_i - \mu_i$, so that $E(D_i) = 0$ and $E(D_i^2) = \operatorname{Var}(X_i)$. By the linearity of expectation, the sum $S = X_1 + \cdots + X_n$ has $E(S) = \mu_1 + \cdots + \mu_n$, so $S - E(S) = D_1 + \cdots + D_n$. Multiply out the square:
$$ (D_1 + \cdots + D_n)^2 = \sum_{i} D_i^2 + \sum_{i \ne j} D_iD_j . $$
For $i \ne j$, the variables $D_i$ and $D_j$ are independent, because $D_i = a - \mu_i$ exactly when $X_i = a$, and $X_i$ and $X_j$ are independent. By @lem:sdi-product, $E(D_iD_j) = E(D_i)E(D_j) = 0$. So by the linearity of expectation
$$ \operatorname{Var}(S) = E\big((S - E(S))^2\big) = \sum_i E(D_i^2) + 0 = \sum_i \operatorname{Var}(X_i) . $$
:::

For a sum of variables that are not independent, the rule fails. Let $X$ be the number of heads in one toss of a fair coin, and $Y = X$. Then $\operatorname{Var}(X + Y) = \operatorname{Var}(2X) = 4\operatorname{Var}(X)$, not $2\operatorname{Var}(X)$.

## The binomial distribution and the sample proportion

::: corollary cor:sdi-binomial (The mean and the variance of the binomial distribution)
If $X$ has the binomial distribution with $n$ and $p$, then $E(X) = np$ and $\operatorname{Var}(X) = np(1 - p)$.
:::

::: proof
Write $X = X_1 + \cdots + X_n$, where $X_i$ is 1 when trial $i$ is a success and 0 when it is a failure. Each $X_i$ has $E(X_i) = 1 \cdot p + 0 \cdot (1 - p) = p$. As $X_i^2 = X_i$, also $E(X_i^2) = p$, so $\operatorname{Var}(X_i) = E(X_i^2) - E(X_i)^2 = p - p^2 = p(1 - p)$. The trials are independent, so the $X_i$ are independent. The linearity of expectation gives $E(X) = np$, and @thm:sdi-variance-sum gives $\operatorname{Var}(X) = np(1 - p)$.
:::

::: theorem thm:sdi-proportion (The centre and the spread of a sample proportion)
Let $\hat{p}$ be the sample proportion of a random sample of size $n$, drawn with replacement from a population with the proportion $p$. Then
$$ E(\hat{p}) = p \quad \text{and} \quad \text{the SD of } \hat{p} \text{ is } \sqrt{\frac{p(1 - p)}{n}} . $$
:::

::: proof
By Section 1, $\hat{p} = \frac{X}{n}$, where $X$ is binomial with $n$ and $p$. By @cor:sdi-binomial, $E(\hat{p}) = \frac{np}{n} = p$ and
$$ \operatorname{Var}(\hat{p}) = \frac{1}{n^2}\operatorname{Var}(X) = \frac{np(1 - p)}{n^2} = \frac{p(1 - p)}{n} . $$
The SD is the square root of the variance.
:::

The first part says that $\hat{p}$ has no bias: on average over all samples, it hits the target. The second part measures how far a single sample usually is from the target.

::: definition def:sdi-standard-error (Standard error)
The **standard error** of a statistic is the standard deviation of its sampling distribution. We write it $\operatorname{SE}$. By @thm:sdi-proportion, $\operatorname{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}$.
:::

::: example ex:sdi-se-school (The school again)
For $p = 0.4$ and $n = 25$, $\operatorname{SE}(\hat{p}) = \sqrt{\frac{0.4 \cdot 0.6}{25}} = \sqrt{0.0096} \approx 0.098$. For $n = 100$, $\operatorname{SE}(\hat{p}) = \sqrt{0.0024} \approx 0.049$. The SDs of the simulation in Section 2 were 0.095 and 0.049, close to these values.
:::

## The square root law

::: proposition prop:sdi-square-root (The square root law)
For a fixed $p$, a sample $k^2$ times as large has a standard error $k$ times as small. In particular, four times the sample gives half the standard error.
:::

::: proof
$\sqrt{\frac{p(1 - p)}{k^2 n}} = \frac{1}{k}\sqrt{\frac{p(1 - p)}{n}}$.
:::

@fig:sdi-sqrt shows the law for $p = 0.5$. The first few hundred people of a sample make the error much smaller. After that, each further step costs more: to go from an error of 0.025 to 0.0125, a poll must ask 1200 more people.

::: figure fig:sdi-sqrt {fig=s22-sdi-sqrt width=1}
The standard error of $\hat{p}$ for $p = 0.5$ as a function of the size $n$ of the sample. From $n = 100$ to $n = 400$ to $n = 1600$ it falls from 0.05 to 0.025 to 0.0125.
:::

::: example ex:sdi-poll-se (The error of a poll)
A poll asks $n = 1000$ voters, and the true proportion is near 0.5. Then $\operatorname{SE}(\hat{p}) \approx \sqrt{\frac{0.25}{1000}} \approx 0.0158$, about 1.6 percentage points. The factor $p(1 - p)$ is largest for $p = 0.5$, so for every $p$ the error is at most about 1.6 points.
:::

Notice what the formula does not contain: the size of the population. A random sample of 1000 voters has the same standard error in a town of 50000 voters and in a country of 50 million voters. This surprises most people. The chance of each sample depends on the proportion $p$ and on $n$, and not on the number of people who were not asked.

::: pitfall
Twice the sample does not give half the error. It gives the error divided by $\sqrt{2} \approx 1.41$. To halve the error, take four times the sample.
:::

::: check chk:sdi-proportion
1. Find $\operatorname{SE}(\hat{p})$ for $p = 0.1$ and $n = 400$.
2. A poll of 600 people has a standard error of about 0.02. How many people must a poll ask to have a standard error of about 0.01?
3. Let $X$ and $Y$ be independent, with $\operatorname{Var}(X) = 4$ and $\operatorname{Var}(Y) = 9$. Find $\operatorname{Var}(X + Y)$ and the SD of $X + Y$. Is the SD of $X + Y$ equal to $2 + 3$?
:::
