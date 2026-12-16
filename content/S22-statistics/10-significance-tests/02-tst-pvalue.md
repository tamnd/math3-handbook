---
title: "The p-value"
---

The taster found all 4 cups. A person who guesses does that with the chance $\frac{1}{70}$. This chance is the measure of evidence that every test uses. It has a name.

## The definition

::: definition def:tst-pvalue (p-value)
Suppose that $H_0$ is true. The **p-value** of the data is the chance, computed under $H_0$, that the test statistic takes a value at least as extreme as the value that we observed. "Extreme" means far from what $H_0$ predicts, in the direction of $H_a$.
:::

A small p-value means that the data would be rare if $H_0$ were true. So the data are evidence against $H_0$. A large p-value means that results like ours are common under $H_0$, so the data give no reason to doubt it.

Here is the correct reading of a p-value in one sentence.

> The p-value is the chance of getting a result at least as extreme as ours, if the null hypothesis is true.

Before you read on, say this sentence in your own words to a classmate. Then check that your version still contains the two parts: "at least as extreme as ours" and "if the null hypothesis is true". Most wrong readings lose the second part.

::: example ex:tst-tea-three (Three cups of four)
Suppose that the taster had found only 3 of the 4 milk-first cups. The results at least as extreme as 3 are 3 and 4. By @prop:tst-tea the p-value is
$$ \frac{16}{70} + \frac{1}{70} = \frac{17}{70} \approx 0.243 . $$
A person who guesses does as well as this about once in 4 tries. So 3 cups of 4 is weak evidence of skill. With all 4 cups the p-value is $\frac{1}{70} \approx 0.014$, which is much stronger evidence.
:::

## The significance level

How small must the p-value be? There is no law of nature here. A common choice is to fix a line in advance.

::: definition def:tst-level (Significance level)
The **significance level** $\alpha$ of a test is a number, fixed before we see the data, such as 0.05 or 0.01. A result is **statistically significant** at the level $\alpha$ when its p-value is smaller than $\alpha$. Then we reject $H_0$. Otherwise we do not reject $H_0$.
:::

With $\alpha = 0.05$, the tea test with all 4 cups found is significant, because $0.014 < 0.05$. With 3 cups found it is not significant, because $0.243 > 0.05$. With 8 cups no other result is significant at 5%: the smallest p-value after 4 is 0.243.

The level 0.05 comes from Ronald Fisher, who called 1 in 20 a convenient limit (see the Notes). It is a habit, not a theorem. A study that needs stronger evidence uses a smaller level, as 0.01.

::: example ex:tst-arbuthnot (Boys and girls in London)
In 1710 John Arbuthnot looked at the births recorded in London for the 82 years from 1629 to 1710. In every one of the 82 years more boys than girls were born. Take as $H_0$ that each year, more boys and more girls are equally likely, with the chance $\frac12$, and that the years are independent. Under $H_0$ the chance that boys are more in all 82 years is
$$ \left(\frac12\right)^{82} \approx 2.07 \times 10^{-25} . $$
This is the p-value, because no result is more extreme than "boys every year". It is about 1 in $4.8 \times 10^{24}$. Arbuthnot concluded that chance does not decide the sex of a child. In modern words: $H_0$ is rejected at every usual level, and the chance of a boy is not $\frac12$.
:::

## What a p-value is not

::: pitfall
A p-value of 0.03 does not mean that $H_0$ has a 3% chance to be true. The p-value is computed on the assumption that $H_0$ is true, so it cannot be the chance that $H_0$ is true. It is a chance of the data given $H_0$, not a chance of $H_0$ given the data. In S21 these are $P(A \mid B)$ and $P(B \mid A)$, and they can differ widely. Chapter 11 shows this with a medical test.
:::

::: pitfall
A large p-value does not prove $H_0$. It says only that the data do not give evidence against it. A taster who finds 3 cups of 4 can have real skill; 8 cups are too few to show it. "Not significant" means "not shown", not "shown to be false".
:::

::: check chk:tst-pvalue
1. A study reports $p = 0.002$. Say in one sentence what this number means.
2. At the level $\alpha = 0.01$, is the tea test with all 4 cups found significant?
3. A student says: "The p-value is 0.04, so there is a 96% chance that $H_a$ is true." What is wrong?
:::
