---
title: Samples vary
---

Mai chooses a second random sample of 40 pupils, and its mean reading time is 66 minutes, not 72. Did she make a mistake? No. Different random samples contain different pupils, so they give different results.

## Many samples from one population

::: definition def:smp-variation (Sampling variation) {lean="none: the school name for the differences between the results of different samples from the same population"}
**Sampling variation** is the difference between the results, such as the means or the medians, of different samples from the same population.
:::

To see sampling variation, we can take many random samples from a population that we know. @fig:smp-means uses the 60 pupils of grade 7, whose mean is 70 minutes. A computer took 30 random samples of 4 pupils and 30 random samples of 16 pupils, and found the mean of each sample.

::: figure fig:smp-means {fig=s13-smp-means width=1}
The means of 30 random samples of 4 pupils (top) and of 30 random samples of 16 pupils (bottom) from the 60 pupils of grade 7, each rounded to the nearest 5 minutes. The dashed line is the mean of all 60 pupils, 70 minutes.
:::

The picture shows two facts. First, the means of the samples lie on both sides of 70, with no lean to one side: random samples are not biased. Second, the means of the larger samples lie much closer together. The means of samples of 4 spread from 30 to 145 minutes, and the means of samples of 16 only from 50 to 85 minutes. A larger random sample usually gives an estimate closer to the truth.

This second fact is a fact of experience here. Later volumes prove it in the language of probability. But one part of it can be proved now: the means that samples of $n$ members can have at all lie in an interval that gets narrower as $n$ grows.

::: proposition prop:smp-narrow (The possible sample means narrow down)
A population has $N$ values. For $n$ from 1 to $N$, let $L_n$ be the mean of the $n$ smallest values and $H_n$ the mean of the $n$ largest values. Then:

1. the mean of every sample of $n$ members lies from $L_n$ to $H_n$;
2. $L_n \leq L_{n+1}$ and $H_{n+1} \leq H_n$ for $n$ less than $N$;
3. $L_N$ and $H_N$ both equal the mean of the population.
:::

::: proof
Put the values of the population in order: $x_1 \leq x_2 \leq \dots \leq x_N$.

1. Put the values of a sample of $n$ members in order: $y_1 \leq y_2 \leq \dots \leq y_n$. For each $i$, the values $y_1, \dots, y_i$ are $i$ values of the population that are at most $y_i$. So the $i$-th smallest value of the population is at most $y_i$, that is, $x_i \leq y_i$. Adding, $y_1 + \dots + y_n \geq x_1 + \dots + x_n$, and dividing by $n$ gives that the mean of the sample is at least $L_n$. In the same way, it is at most $H_n$.
2. The value $x_{n+1}$ is at least each of $x_1, \dots, x_n$, so it is at least their mean $L_n$. Then $L_{n+1} = \dfrac{n \times L_n + x_{n+1}}{n + 1} \geq \dfrac{n \times L_n + L_n}{n + 1} = L_n$. In the same way, $H_{n+1} \leq H_n$.
3. The $N$ smallest values and the $N$ largest values are both all the values of the population.
:::

@fig:smp-funnel shows the intervals from $L_n$ to $H_n$ for a population of 10 values with the mean 9.

::: figure fig:smp-funnel {fig=s13-smp-funnel width=1}
The population 2, 3, 5, 6, 8, 9, 11, 12, 15, 19 with the mean 9. For each $n$, the bar runs from $L_n$ to $H_n$: every sample of $n$ members has its mean on this bar. The bars get shorter as $n$ grows, down to the point 9 for $n = 10$.
:::

::: example ex:smp-narrow (The interval for samples of 5)
For the population of @fig:smp-funnel, find the interval of the means of samples of 5 members.

Step 1. The 5 smallest values are 2, 3, 5, 6, 8, with the sum 24. So $L_5 = 24 \div 5 = 4.8$.

Step 2. The 5 largest values are 9, 11, 12, 15, 19, with the sum 66. So $H_5 = 66 \div 5 = 13.2$.

Step 3. By @prop:smp-narrow, every sample of 5 members has its mean from 4.8 to 13.2. For samples of 1 member, the interval was from 2 to 19.
:::

::: example ex:smp-not-variation (A non-example: a mistake is not sampling variation)
Two random samples of 10 pupils give the mean reading times 68 and 95 minutes. Mai checks the second sample and finds that one pupil said 30 minutes, but she wrote 300. With the right value, the mean is 68 minutes. The difference of 27 minutes was a mistake in the data, not sampling variation. Sampling variation comes only from the choice of different members.
:::

::: pitfall pit:smp-one-small (Trusting one small sample)
Sam takes a random sample of 4 pupils and finds the mean 135 minutes. He tells the class that the pupils of grade 7 read about 135 minutes a week. In @fig:smp-means, some samples of 4 have means far from 70. One small sample can be far off, even when it is random. Use a larger sample, or tell the reader how small the sample was.
:::

::: check chk:smp-vary
1. Two random samples of 10 pupils have the mean heights 151 cm and 155 cm. Does this show that someone made a mistake?
2. In @fig:smp-means, what is the range of the means of the samples of 4, and of the samples of 16?
3. The population is 1, 2, 3, 4, 5. What are the smallest and the largest possible means of a sample of 2 members?
4. Mai takes a sample of all 600 pupils. Can its mean differ from the mean of the population?
:::
