---
title: "The spread of a sample mean"
---

A sample proportion is the mean of zeros and ones. Many questions are about other numbers: heights, masses, times, marks. For these we use the sample mean $\bar{x}$. In this section we find the centre and the spread of its sampling distribution, with the same method as in Section 3.

## One draw from a population

Let a population have $N$ members with the values $v_1, v_2, \ldots, v_N$. As in Chapter 3, its mean is $\mu = \frac{v_1 + \cdots + v_N}{N}$, and its SD $\sigma$ is the square root of $\frac{(v_1 - \mu)^2 + \cdots + (v_N - \mu)^2}{N}$.

::: proposition prop:sdi-one-draw (One draw)
Let $X$ be the value of one member drawn at random from the population, each member with the chance $\frac{1}{N}$. Then $E(X) = \mu$ and $\operatorname{Var}(X) = \sigma^2$.
:::

::: proof
$X$ takes the value $v_k$ on the outcome "member $k$ is drawn", which has the chance $\frac1N$. So $E(X) = \frac{v_1}{N} + \cdots + \frac{v_N}{N} = \mu$. In the same way $\operatorname{Var}(X) = E\big((X - \mu)^2\big) = \frac{(v_1 - \mu)^2}{N} + \cdots + \frac{(v_N - \mu)^2}{N} = \sigma^2$.
:::

So the population mean and SD of Chapter 3 are the expected value and the SD of one random draw. Here we use the divisor $N$, because we know the full population.

## A sample of $n$ draws

::: theorem thm:sdi-mean (The centre and the spread of a sample mean)
Let $\bar{x}$ be the mean of a random sample of size $n$, drawn with replacement from a population with the mean $\mu$ and the SD $\sigma$. Then
$$ E(\bar{x}) = \mu \quad \text{and} \quad \operatorname{SE}(\bar{x}) = \frac{\sigma}{\sqrt{n}} . $$
:::

::: proof
Let $X_i$ be the value of draw number $i$. The draws are independent, so $X_1, \ldots, X_n$ are independent, and by @prop:sdi-one-draw each has $E(X_i) = \mu$ and $\operatorname{Var}(X_i) = \sigma^2$. Then $\bar{x} = \frac{1}{n}(X_1 + \cdots + X_n)$. By the linearity of expectation, $E(\bar{x}) = \frac{n\mu}{n} = \mu$. By @thm:sdi-variance-sum and $\operatorname{Var}(cX) = c^2\operatorname{Var}(X)$,
$$ \operatorname{Var}(\bar{x}) = \frac{1}{n^2}(\sigma^2 + \cdots + \sigma^2) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} . $$
The standard error is the square root, $\frac{\sigma}{\sqrt{n}}$.
:::

For values 0 and 1 with the proportion $p$ of ones, $\mu = p$ and $\sigma^2 = p(1 - p)^2 + (1 - p)p^2 = p(1 - p)$. So @thm:sdi-proportion is the special case of @thm:sdi-mean for zeros and ones. The square root law holds also for means: four times the sample gives half the standard error.

::: example ex:sdi-die (The mean of 25 rolls)
One roll of a fair die is one draw from the population $1, 2, 3, 4, 5, 6$. Here $\mu = 3.5$ and $\sigma^2 = \frac{(2.5^2 + 1.5^2 + 0.5^2) \cdot 2}{6} = \frac{35}{12} \approx 2.917$, so $\sigma \approx 1.708$. The mean of 25 rolls has the expected value 3.5 and $\operatorname{SE}(\bar{x}) = \frac{1.708}{5} \approx 0.342$. So the mean of 25 rolls is usually between about 3.2 and 3.8, although a single roll is often 1 or 6.
:::

@fig:sdi-dice shows the exact distributions, found by adding the chances of all sums. For $n = 2$ there are 36 equally likely pairs, and the mean $\frac{7}{2}$ comes from 6 of them. The flat distribution of one roll becomes a triangle for two rolls, and almost a bell for five rolls. The spread shrinks as $\frac{1.708}{\sqrt{n}}$.

::: figure fig:sdi-dice {fig=s22-sdi-dice width=1}
The exact sampling distribution of the mean of $n$ rolls of a fair die: (a) $n = 1$, (b) $n = 2$, (c) $n = 5$. All three are centred at 3.5. The SDs are about 1.71, 1.21 and 0.76.
:::

## When we do not know $\sigma$

The formula $\frac{\sigma}{\sqrt{n}}$ needs the SD of the population, which is a parameter. In practice we put the sample SD $s$ in its place and use $\frac{s}{\sqrt{n}}$. For large samples $s$ is close to $\sigma$. Chapter 9 shows how to correct for small samples.

::: example ex:sdi-heights-se (Heights again)
In @ex:sdi-heights, a sample of 40 students had $\bar{x} = 163.2$ cm and $s = 8.1$ cm. The standard error of $\bar{x}$ is about $\frac{8.1}{\sqrt{40}} \approx 1.28$ cm. So the mean height of all 1200 students is likely within a few centimetres of 163.2 cm, while single students differ from it by about 8 cm.
:::

## Drawing without replacement

Real surveys do not ask the same person twice. Then the draws are not exactly independent. In a school of 2000 students with 800 walkers, the first student drawn is a walker with the chance $\frac{800}{2000} = 0.4$. If the first is a walker, the second is a walker with the chance $\frac{799}{1999} \approx 0.3997$, which is almost the same. When the sample is a small part of the population, the draws are almost independent, and the formulas of this chapter are close to the truth. Without replacement the true standard error is a little smaller, because no member can appear twice.

::: pitfall
Do not confuse $\sigma$ and $\frac{\sigma}{\sqrt{n}}$. The SD $\sigma$ describes how much single members of the population differ. The standard error $\frac{\sigma}{\sqrt{n}}$ describes how much the means of samples differ. A larger sample makes the standard error smaller, but it does not change $\sigma$.
:::

::: check chk:sdi-mean
1. The masses of apples on a farm have $\mu = 150$ g and $\sigma = 20$ g. Find the expected value and the standard error of the mean mass of 16 apples drawn at random.
2. How large must the sample in question 1 be for a standard error of 2 g?
3. A population is $0, 0, 1, 1$, with the values 0 and 1 for the members. Find $\mu$ and $\sigma$, and the SE of the mean of 2 draws with replacement.
:::
