---
title: "Simple random samples and strata"
---

A teacher has a class of 30 students and wants to ask 5 of them about homework. She could ask the 5 who sit at the front. But students who sit at the front may differ from the others, and the teacher may favour some students without meaning to. A fair method takes her own choice out of the process. She writes the 30 names on equal cards, mixes them in a box and draws 5. This is the random sample of S13 (@def:smp-random). In this section we give it a precise name and prove what "fair" means for it.

## The simple random sample

::: definition def:sty-srs (Simple random sample)
A **simple random sample** of $n$ members from a population of $N$ members is chosen so that each of the $\binom{N}{n}$ groups of $n$ members has the same probability to be the sample.
:::

Names drawn from a box give a simple random sample, if the cards are equal and well mixed. So does a computer that draws $n$ different numbers from 1 to $N$. The class above has $\binom{30}{5} = 142506$ possible groups of 5, and each of them is the sample with the probability $\frac{1}{142506}$.

::: proposition prop:sty-srs-chance (Each member has the same chance)
In a simple random sample of $n$ members from a population of $N$ members, each member of the population is in the sample with the probability $\frac{n}{N}$.
:::

::: proof
Fix one member $M$. A group of $n$ members that contains $M$ consists of $M$ and $n - 1$ of the other $N - 1$ members. So there are $\binom{N-1}{n-1}$ such groups. Each group is the sample with the same probability, so the probability that $M$ is in the sample is
$$ \frac{\binom{N-1}{n-1}}{\binom{N}{n}} = \frac{(N-1)\cdots(N-n+1)}{(n-1)\cdots 1} \cdot \frac{n \cdots 1}{N (N-1)\cdots(N-n+1)} = \frac{n}{N} . $$
:::

For the class, each student is asked with the probability $\frac{5}{30} = \frac{1}{6}$. Indeed $\binom{29}{4} = 23751$ of the 142506 groups contain a given student, and $\frac{23751}{142506} = \frac{1}{6}$.

The converse of the proposition is false. A method can give each member the same chance and still not be a simple random sample. Put the 30 students in 6 rows of 5 and throw a die to choose one row. Each student is chosen with the probability $\frac16$, but a group of 5 from different rows can never be the sample. The formulas of later chapters are for simple random samples, not for such designs.

## The sampling frame

To draw names from a box, we need a card for each member of the population. The list from which a sample is drawn has its own name.

::: definition def:sty-frame (Sampling frame)
The **sampling frame** of a survey is the list of units from which the sample is drawn, such as a list of names, addresses or telephone numbers.
:::

In a perfect survey the frame is the population. In practice they differ, as @fig:sty-frame shows. A list of telephone numbers misses the people without a telephone. A list of addresses misses the homeless and may contain empty houses. A simple random sample from the frame is fair to the frame, but it cannot reach the members whom the frame misses. If those members differ from the rest, the sample is biased before the first question is asked. The next section returns to this.

::: figure fig:sty-frame {fig=s22-sty-frame width=1}
The population and the sampling frame. A sample from the frame reaches only the shaded part of the population.
:::

## Stratified samples

A simple random sample of a school may by chance contain few students of one year. @fig:sty-samples (a) shows such a case: a population of 60 in three groups of 10, 20 and 30, and a simple random sample of 12 with 4, 3 and 5 members from the three groups. If the groups differ, this imbalance adds to the error of the estimate. A stratified sample prevents it.

::: definition def:sty-stratified (Stratified sample)
Divide a population into groups that do not overlap and together contain every member. The groups are called **strata**. A **stratified sample** is a sample made of a simple random sample from each stratum, all drawn independently. The sample has **proportional allocation** when the size of its part from each stratum is proportional to the size of the stratum.
:::

With proportional allocation, the sample of 12 from the population of 60 takes $\frac{12}{60} = \frac15$ of each stratum: 2, 4 and 6 members, as in @fig:sty-samples (b).

::: figure fig:sty-samples {fig=s22-sty-samples width=1}
A population of 60 in three strata of 10, 20 and 30 members, one row of dots for each 10 members. The filled dots are the sample of 12. (a) A simple random sample. (b) A stratified sample with proportional allocation.
:::

::: proposition prop:sty-strata (Proportional allocation)
A population of $N$ members is divided into strata of $N_1, \ldots, N_k$ members. A stratified sample with proportional allocation takes $n_h = \frac{n N_h}{N}$ members from stratum $h$, where $n = n_1 + \cdots + n_k$ and each $n_h$ is a whole number. Then:

1. each member of the population is in the sample with the probability $\frac{n}{N}$;
2. if $\bar{x}_h$ is the mean of a variable in the part of the sample from stratum $h$, then the mean of the whole sample is $\sum_{h=1}^{k} \frac{N_h}{N}\, \bar{x}_h$.
:::

::: proof
1. A member of stratum $h$ can enter the sample only through the simple random sample of $n_h$ members from the $N_h$ members of its stratum. By @prop:sty-srs-chance its probability is $\frac{n_h}{N_h} = \frac{n N_h}{N} \cdot \frac{1}{N_h} = \frac{n}{N}$.

2. The part from stratum $h$ has $n_h$ values with the mean $\bar{x}_h$, so their sum is $n_h \bar{x}_h$. The sum of all $n$ values is $\sum_h n_h \bar{x}_h$, and the mean is
$$ \frac{1}{n} \sum_{h=1}^{k} n_h \bar{x}_h = \frac{1}{n} \sum_{h=1}^{k} \frac{n N_h}{N}\, \bar{x}_h = \sum_{h=1}^{k} \frac{N_h}{N}\, \bar{x}_h . $$
:::

Part 2 says that the sample mean weights each stratum by its share of the population. The population mean is $\sum_h \frac{N_h}{N} \mu_h$, where $\mu_h$ is the mean of stratum $h$, by @prop:smp-parts of S13. So each part of the sample estimates its own part of the population, with the right weight.

::: example ex:sty-strata (Reading time in a school)
A school has 200 students in the lower years, 300 in the middle years and 500 in the upper years. It wants a sample of 50. Proportional allocation takes $\frac{50}{1000} = \frac{1}{20}$ of each stratum: 10, 15 and 25 students. Suppose the three parts report the mean reading times 90, 70 and 40 minutes a week. These numbers are invented. The estimate of the school mean is
$$ 0.2 \cdot 90 + 0.3 \cdot 70 + 0.5 \cdot 40 = 18 + 21 + 20 = 59 \text{ minutes}. $$
:::

The stratified sample of @fig:sty-samples (b) gives each member the chance $\frac15$, as a simple random sample does. But it is not a simple random sample: a group of 12 with no member of the first stratum has the probability 0. This is the point of the design. Strata are useful when the members within a stratum are alike and the strata differ, as students of different ages do.

::: check chk:sty-random
1. A club has 40 members, and a simple random sample of 8 is chosen. What is the probability that a given member is chosen? How many possible samples are there? Give the answer as a binomial coefficient.
2. A firm has 120 office workers and 480 factory workers. It wants a stratified sample of 50 with proportional allocation. How many workers of each kind does it ask?
3. A city takes as its sampling frame the list of all households with a land telephone line. Name a group of the population that this frame misses.
:::
