---
title: "Population, parameter and statistic"
---

A town has 40,000 adults. The council wants to know what fraction of them cycle to work. It cannot ask all 40,000, so a polling firm asks 500 adults, and 85 of them say that they cycle. The firm reports that about 17% of the adults of the town cycle to work. Two numbers hide in this report: the unknown fraction for all 40,000 adults, and the fraction 85 out of 500. Statistics keeps them apart.

## Two kinds of number

In S13 the [[population]] of a question was the whole group that the question is about, and a sample was the part of it whose data we collect (@def:smp-population). A survey of every member is a census. We now give names to the numbers that describe each group.

::: definition def:sty-parameter (Parameter and statistic)
A **parameter** is a number that describes the whole population, such as the mean of a variable over all members or the fraction of members with a property. A **statistic** is a number computed from the data of a sample.
:::

In the example of the town, the fraction of all 40,000 adults who cycle is a parameter. The fraction $\frac{85}{500} = 0.17$ in the sample is a statistic. A parameter is fixed, but we do not know it. A statistic is known as soon as we have the data, but it changes when we take another sample. In S13 this change was the [[sampling-variation|sampling variation]] (@def:smp-variation).

::: example ex:sty-names (Naming the parts of a study)
(a) A factory makes 20,000 light bulbs a day. An inspector tests 50 bulbs from one day and finds that their mean life is 1180 hours. The population is the 20,000 bulbs of that day. The parameter is the mean life of all 20,000 bulbs. The sample is the 50 tested bulbs, and the statistic is 1180 hours. A census is impossible here, because the test burns the bulbs out.

(b) A school asks 60 of its 900 students how long they sleep on a school night. The parameter is the median of the 900 sleeping times, and the statistic is the median of the 60 answers.
:::

The aim of a study is to learn the parameter. We use the statistic as an estimate of it. Chapter 9 says how far the estimate can be from the parameter when the sample is chosen by chance. This chapter asks a question that comes first: is the sample chosen so that the statistic is a fair estimate at all?

## Proportions are means

Many studies count a property, such as whether a person cycles. The parameter is then the proportion of members with the property. Give each member the value 1 if it has the property and 0 if it does not.

::: proposition prop:sty-proportion-mean (A proportion is a mean of zeros and ones)
A group has $n$ members. Let $x_i = 1$ if member $i$ has a property and $x_i = 0$ if it does not. Then the proportion of members with the property is the mean $\frac{1}{n}\sum_{i=1}^{n} x_i$.
:::

::: proof
In the sum $\sum_{i=1}^{n} x_i$, each member with the property adds 1 and each member without it adds 0. So the sum is the number $a$ of members with the property. The mean is $\frac{a}{n}$, which is the proportion.
:::

The proposition holds for the whole population and for a sample. So a population proportion is a parameter of the same kind as a population mean, and a sample proportion is a statistic of the same kind as a sample mean. For the town, the 500 answers are 85 ones and 415 zeros, and their mean is $\frac{85}{500} = 0.17$. So a fact about means gives a fact about proportions too.

::: pitfall pit:sty-statistic-is-parameter (A statistic is not the parameter)
A report that says "17% of the adults cycle" sounds like a fact about the town. It is a fact about 500 people. Another sample of 500 would give another number, perhaps 15% or 19%. Read every statistic as an estimate of a parameter, and ask how the sample was chosen.
:::

## A census or a sample

Why not always take a census? A census of a large population costs much time and money, and some measurements destroy what they measure, as the bulbs show. A census can even be less accurate than a good sample, because it needs many helpers, and some of them make mistakes or miss people. The rest of the chapter is about how to choose a good sample.

::: check chk:sty-population
1. A hospital weighs all 312 babies born there in one year and finds the mean weight 3.4 kg. Is 3.4 kg a parameter or a statistic, if the question is about the babies born in that hospital in that year?
2. A survey asks 1200 of the 7 million adults of a country whether they trust the news, and 492 say yes. Name the population, the parameter, the sample and the statistic, and compute the statistic.
3. Write the answers of five people to the question "do you own a bicycle?" as ones and zeros so that their mean is 0.6.
:::
