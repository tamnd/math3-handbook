---
title: "A claim and a test"
---

A test of significance starts with a claim about a population or about a chance process. We do not try to prove the claim directly. We take the opposite view, that nothing special happens, and we ask whether the data fit that view.

## Two hypotheses

::: definition def:tst-hypotheses (Null hypothesis and alternative hypothesis)
The **null hypothesis** $H_0$ is a statement that the effect we look for is absent: the result comes from chance and nothing else. The **alternative hypothesis** $H_a$ is the statement that we hope to find evidence for. Both are statements about a parameter or a chance process, not about the sample.
:::

In the tea test of @fig:tst-opening, the hypotheses are:

- $H_0$: the taster cannot tell the cups apart and picks 4 cups at random;
- $H_a$: the taster can tell the cups apart, at least in part.

The null hypothesis is the one that gives exact chances. Under $H_0$ we can compute how often each result comes up. Under $H_a$ we cannot, because "at least in part" allows many degrees of skill.

::: proposition prop:tst-tea (The tea test by counting)
Suppose that the taster picks 4 of the 8 cups at random, so that each set of 4 cups has the same chance. Then the chance that the taster finds exactly $k$ of the 4 milk-first cups is
$$ \frac{\binom{4}{k}\binom{4}{4 - k}}{\binom{8}{4}} = \frac{\binom{4}{k}\binom{4}{4 - k}}{70}, \qquad k = 0, 1, 2, 3, 4 . $$
In particular, the chance to find all 4 is $\frac{1}{70}$.
:::

::: proof
There are $\binom{8}{4} = \frac{8 \cdot 7 \cdot 6 \cdot 5}{4 \cdot 3 \cdot 2 \cdot 1} = 70$ sets of 4 cups, and each has the chance $\frac{1}{70}$. A set with exactly $k$ milk-first cups contains $k$ of the 4 milk-first cups and $4 - k$ of the 4 tea-first cups. By the multiplication principle there are $\binom{4}{k}\binom{4}{4 - k}$ such sets. Divide by 70. For $k = 4$ the count is $\binom{4}{4}\binom{4}{0} = 1$.
:::

The five counts are 1, 16, 36, 16 and 1, and their sum is 70, as it must be.

## The test statistic

To judge the data we need one number that measures how far the data are from what $H_0$ predicts.

::: definition def:tst-statistic (Test statistic)
A **test statistic** is a statistic, computed from the data, whose sampling distribution under $H_0$ is known. Large values, or values far from the centre, count as evidence against $H_0$.
:::

In the tea test the test statistic is the number of milk-first cups found. Its distribution under $H_0$ is the one of @prop:tst-tea. A large count is evidence against $H_0$, and a count of 4 is the strongest evidence that 8 cups can give.

::: example ex:tst-coin-claim (A coin)
A friend says that a coin lands heads more often than tails. We toss it 100 times and count the heads. The parameter is the chance $p$ of heads. The hypotheses are $H_0\colon p = 0.5$ and $H_a\colon p > 0.5$. A natural test statistic is the number of heads, or the sample proportion $\hat{p}$. Under $H_0$ the number of heads has the [[binomial-distribution-school|binomial distribution]] with $n = 100$ and $p = 0.5$.
:::

::: example ex:tst-school-claim (A pass rate)
A school says that 80% of its pupils pass a national test. A reporter thinks that the rate is lower. The hypotheses are $H_0\colon p = 0.8$ and $H_a\colon p < 0.8$, where $p$ is the pass rate of all pupils of the school. The reporter takes a random sample of pupils and computes $\hat{p}$.
:::

The null hypothesis always names one value of the parameter, as $p = 0.5$ or $p = 0.8$. This value gives the sampling distribution that the test needs. The alternative usually allows many values.

::: pitfall
Hypotheses are about the population, never about the sample. "$H_0\colon \hat{p} = 0.5$" is wrong: we know $\hat{p}$ after the sample, and there is nothing to test. Write $H_0\colon p = 0.5$. Also choose the hypotheses before you look at the data. If you choose them after, the data have been used twice.
:::

::: check chk:tst-hypotheses
1. A factory says that its light bulbs last 1000 hours on average. A buyer thinks that they last less. Write $H_0$ and $H_a$.
2. Six cups of tea, 3 of each kind, are given in a random order, and the taster picks 3. How many sets of 3 cups are there?
3. In question 2, what is the chance under $H_0$ that the taster finds all 3 milk-first cups?
:::
