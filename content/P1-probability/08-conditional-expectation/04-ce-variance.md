---
title: The conditional variance formula
---

Twelve plants grow in three kinds of soil, four plants in each. After a month their heights in centimetres are 2, 3, 3, 4 in soil A, then 4, 5, 7, 8 in soil B, and 6, 8, 10, 12 in soil C. The mean of all twelve heights is 6, and the mean of the squared deviations from 6 is $\frac{104}{12} = \frac{26}{3}$. Where does this spread come from?

Part of it comes from the soils: the group means 3, 6 and 9 differ. The rest comes from the plants inside each soil, which differ even in one soil. The spread of the group means around 6 is $\frac13 (9 + 0 + 9) = 6$. The spreads inside the groups are $\frac12$, $\frac52$ and $5$, with the mean $\frac83$. And $6 + \frac83 = \frac{26}{3}$, the total spread. @fig:ce-total-variance shows the two parts.

::: figure fig:ce-total-variance {fig=p1-total-variance width=1}
The spread inside the groups and between them. (a) The heights of twelve plants in three soils, with the mean of each soil (short lines) and the mean of all plants (dashed line). (b) The variance $\frac{26}{3}$ of all heights is the mean $\frac83$ of the variances inside the soils plus the variance $6$ of the means of the soils.
:::

The sum is no accident. Pick one of the twelve plants at random, let $X$ be its soil and $Y$ its height. Then the group mean of soil $x$ is $\mathbb{E}[Y \mid X = x]$, and the spread inside soil $x$ is a variance of the conditional law. The two parts are a mean of conditional variances and a variance of conditional means. This section proves that the sum holds for every pair $(X, Y)$ of our two kinds.

## The definition

::: definition def:conditional-variance (Conditional variance)
Let $\mathbb{E}[Y^2] < \infty$, let $X$ be discrete or let $(X, Y)$ have a joint density, and let $g(x) = \mathbb{E}[Y \mid X = x]$. The **conditional variance** of $Y$ given $X = x$ is the variance of $Y$ under the conditional law,
$$ \operatorname{Var}(Y \mid X = x) = \mathbb{E}\big[(Y - g(x))^2 \mid X = x\big] = \mathbb{E}[Y^2 \mid X = x] - g(x)^2 . $$
The conditional variance of $Y$ given $X$ is the random variable $\operatorname{Var}(Y \mid X) = v(X)$, where $v(x) = \operatorname{Var}(Y \mid X = x)$.
:::

The second form of $\operatorname{Var}(Y \mid X = x)$ is @prop:variance-formula for the probability $\mathbb{P}(\cdot \mid X = x)$. With @prop:ce-take-out, the random variable reads $\operatorname{Var}(Y \mid X) = \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2 \mid X\big] = \mathbb{E}[Y^2 \mid X] - \mathbb{E}[Y \mid X]^2$.

::: example ex:ce-variance-examples (Conditional variances)
1. Four tosses (Section 1): given $X = x$, the variable $Y$ is $x$ plus the heads of two fair tosses, so $\operatorname{Var}(Y \mid X) = 2 \cdot \frac14 = \frac12$, a constant.
2. Two buses (Section 2): given $X = x$, the variable $Y$ is $x$ plus an exponential time with the rate 1, so $\operatorname{Var}(Y \mid X) = 1$.
3. Die and coins: given $N = n$, the number $H$ is binomial with $n$ trials and the probability $\frac12$, so $\operatorname{Var}(H \mid N) = \frac{N}{4}$ (Chapter 5).
4. If $Y = h(X)$ is a function of $X$, then $\operatorname{Var}(Y \mid X) = 0$: once you know $X$, nothing about $Y$ is random.
:::

## The formula

::: theorem thm:total-variance (Conditional variance formula)
Let $\mathbb{E}[Y^2] < \infty$, and let $X$ be discrete or let $(X, Y)$ have a joint density. Then
$$ \operatorname{Var}(Y) = \mathbb{E}\big[\operatorname{Var}(Y \mid X)\big] + \operatorname{Var}\big(\mathbb{E}[Y \mid X]\big) . $$
:::

::: proof
Let $g(x) = \mathbb{E}[Y \mid X = x]$ and $v(x) = \operatorname{Var}(Y \mid X = x)$. First, all the means in the formula exist. The variable $Y^2$ has an expectation, so by @thm:tower-rule the variable $\mathbb{E}[Y^2 \mid X]$ has one, and its mean is $\mathbb{E}[Y^2]$. A variance is nonnegative, so $0 \le v(x) = \mathbb{E}[Y^2 \mid X = x] - g(x)^2$, and both $v(x)$ and $g(x)^2$ lie between 0 and $\mathbb{E}[Y^2 \mid X = x]$. Hence $v(X)$ and $g(X)^2$ have expectations.

Now take the mean of $\mathbb{E}[Y^2 \mid X] = v(X) + g(X)^2$. The tower rule gives
$$ \mathbb{E}[Y^2] = \mathbb{E}[v(X)] + \mathbb{E}[g(X)^2] . $$
The tower rule also gives $\mathbb{E}[g(X)] = \mathbb{E}[Y]$. Subtract $\mathbb{E}[Y]^2 = \mathbb{E}[g(X)]^2$ from both sides, and use @prop:variance-formula twice:
$$ \operatorname{Var}(Y) = \mathbb{E}[v(X)] + \mathbb{E}[g(X)^2] - \mathbb{E}[g(X)]^2 = \mathbb{E}[v(X)] + \operatorname{Var}(g(X)) . $$
:::

The two terms have names in statistics. $\mathbb{E}[\operatorname{Var}(Y \mid X)]$ is the variance within the groups, and $\operatorname{Var}(\mathbb{E}[Y \mid X])$ is the variance between the groups. The method of analysis of variance compares these two parts, and the formula for twelve plants is the theorem for $X$ uniform on the plants.

Both terms are nonnegative, so the theorem gives two inequalities. First, $\operatorname{Var}(\mathbb{E}[Y \mid X]) \le \operatorname{Var}(Y)$: the conditional means spread less than $Y$ does. Equality holds exactly when $\mathbb{E}[\operatorname{Var}(Y \mid X)] = 0$, that is, when $Y$ is a function of $X$ with the probability 1 (@exr:ce-variance-zero). Second, $\mathbb{E}[\operatorname{Var}(Y \mid X)] \le \operatorname{Var}(Y)$: on average, knowledge of $X$ makes $Y$ less uncertain.

Check the formula on the examples above. Four tosses: $\mathbb{E}[\frac12] + \operatorname{Var}(X + 1) = \frac12 + \frac12 = 1$, the variance of the binomial with 4 trials and the probability $\frac12$. Two buses: $1 + \operatorname{Var}(X + 1) = 1 + 1 = 2$, the variance of the sum of two independent exponential times.

## A worked example: die and coins

Let $N$ be a fair die and $H$ the number of heads in $N$ tosses of a fair coin. We find $\operatorname{Var}(H)$. By part 3 of @ex:ce-variance-examples, $\operatorname{Var}(H \mid N) = \frac{N}{4}$, and $\mathbb{E}[H \mid N] = \frac{N}{2}$. A fair die has $\mathbb{E}[N] = \frac72$ and $\operatorname{Var}(N) = \frac{35}{12}$ (Chapter 4). So
$$ \operatorname{Var}(H) = \mathbb{E}\Big[\frac{N}{4}\Big] + \operatorname{Var}\Big(\frac{N}{2}\Big) = \frac{7}{8} + \frac14 \cdot \frac{35}{12} = \frac{42}{48} + \frac{35}{48} = \frac{77}{48} \approx 1.60 . $$
The within part $\frac78$ is the noise of the coins, and the between part $\frac{35}{48}$ comes from the die. For a check, compute $\mathbb{E}[H^2]$ in another way. Given $N = n$, $\mathbb{E}[H^2 \mid N = n] = \frac{n}{4} + \frac{n^2}{4}$, so $\mathbb{E}[H^2] = \frac{7}{8} + \frac{91}{24} = \frac{14}{3}$, and $\frac{14}{3} - \big(\frac74\big)^2 = \frac{224 - 147}{48} = \frac{77}{48}$.

::: pitfall pit:ce-variance-each-value (Less spread on average, not for each value)
The theorem says that $\operatorname{Var}(Y \mid X = x)$ is at most $\operatorname{Var}(Y)$ on average over $x$, not for each $x$. Let $X = 1$ with the probability 0.9, and then $Y = 0$; let $X = 0$ with the probability 0.1, and then $Y = \pm 10$ with the probabilities $\frac12$ each. Then $\operatorname{Var}(Y) = 10$, but $\operatorname{Var}(Y \mid X = 0) = 100$. News of a rare event can make you less sure. Also, the formula has $\operatorname{Var}(\mathbb{E}[Y \mid X])$, the variance of the conditional mean, not $\mathbb{E}[\operatorname{Var}(Y \mid X)]$ twice.
:::

::: check chk:ce-variance
1. For the twelve plants, compute $\operatorname{Var}(Y \mid X = x)$ for each soil, and check the three numbers of the opening.
2. Let $X$ be uniform on $(0, 1)$, and given $X = x$ let $Y$ be uniform on $(0, x)$. Find $\operatorname{Var}(Y)$ with @thm:total-variance.
3. Can $\operatorname{Var}(\mathbb{E}[Y \mid X]) = \operatorname{Var}(Y)$ when $X$ and $Y$ are independent? When?
:::
