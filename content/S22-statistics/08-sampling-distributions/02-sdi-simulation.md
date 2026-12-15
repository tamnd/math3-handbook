---
title: "Samples vary"
---

How much does a sample proportion change from sample to sample? We can find out by experiment. We cannot ask the same school again and again, but we can make chance do the work for us with coins, dice or a computer. In this section we simulate many samples and look at all their results together.

## An experiment with coins

A fair coin shows heads with the chance $\frac12$. So a toss of a coin is a random draw from a population where half the members have the property "heads". Toss a coin 10 times and write down the proportion of heads. This is $\hat{p}$ for one sample with $n = 10$ and $p = 0.5$.

::: example ex:sdi-coins (A class tosses coins)
Each of 30 students tosses a coin 10 times and reports $\hat{p}$. The results are numbers such as 0.4, 0.5, 0.7 and 0.5. Few students get exactly 0.5. By the binomial distribution, the chance of 5 heads in 10 tosses is $\binom{10}{5} \cdot \frac{1}{2^{10}} = \frac{252}{1024} \approx 0.246$. So in a class of 30 we expect about 7 students with $\hat{p} = 0.5$. The chance of 3 to 7 heads is $\frac{120 + 210 + 252 + 210 + 120}{1024} = \frac{912}{1024} \approx 0.891$, so most results lie between 0.3 and 0.7.
:::

With a die, a draw with the chance $\frac16$ is the event "a six", and a draw with the chance $\frac12$ is the event "an even number". Two dice give the chances $\frac{k}{36}$.

## A simulation with a spreadsheet

For other values of $p$ and for large samples, a spreadsheet is faster. The function `RAND()` gives a random number between 0 and 1, and each number is as likely as any other. So `RAND() < 0.4` is true with the chance 0.4. To simulate the school of the opening example:

1. In the cells A1 to Y1, write `=IF(RAND()<0.4,1,0)`. Each cell is one student of the sample: 1 for a walker and 0 for the others.
2. In Z1, write `=AVERAGE(A1:Y1)`. This is $\hat{p}$ for one sample of 25 students.
3. Copy the first row down to row 1000. You now have 1000 samples.
4. Draw a histogram of the column Z, and compute its mean and its SD.

When the sheet computes again, all the random numbers change, and the histogram changes a little. Its centre, its spread and its shape stay almost the same.

@fig:sdi-simulate shows the result of one such simulation, with samples of 25 and with samples of 100. For the samples of 25, the mean of the 1000 values of $\hat{p}$ was 0.396 and their SD was 0.095. For the samples of 100, the mean was 0.400 and the SD was 0.049. Three things stand out.

1. Centre. Both histograms are centred near the true value 0.4.
2. Spread. The histogram for $n = 100$ is about half as wide as the one for $n = 25$. The sample is four times as large, and the spread is half as large.
3. Shape. Both histograms have the shape of a bell, and the shape is more regular for $n = 100$.

::: figure fig:sdi-simulate {fig=s22-sdi-simulate width=1}
Histograms of the sample proportions of 1000 simulated samples from a population with $p = 0.4$: (a) samples of 25, (b) samples of 100. Each bar covers an interval of the width 0.04.
:::

## The sampling distribution

::: definition def:sdi-sampling-distribution (Sampling distribution)
Fix a population, a size $n$ and a way to take a random sample. A statistic computed from the sample is then a random variable. Its probability distribution is the **sampling distribution** of the statistic.
:::

The histogram of a simulation with many samples is close to the sampling distribution, as the relative frequency of an event is close to its probability after many trials. For the sample proportion we need no simulation at all, because we know the distribution exactly: $\hat{p} = \frac{X}{n}$, and $X$ is binomial. So $\hat{p}$ takes the value $\frac{k}{n}$ with the chance $\binom{n}{k}p^k(1 - p)^{n - k}$. The simulation lets us see this distribution, and it works also for statistics whose distribution is hard to compute.

::: example ex:sdi-small-exact (A sampling distribution by hand)
Let $p = 0.4$ and $n = 3$. Then $\hat{p}$ takes the values $0, \frac13, \frac23, 1$ with the chances
$$ 0.6^3 = 0.216, \quad 3 \cdot 0.4 \cdot 0.6^2 = 0.432, \quad 3 \cdot 0.4^2 \cdot 0.6 = 0.288, \quad 0.4^3 = 0.064 . $$
These add up to 1. The expected value of $\hat{p}$ is $\frac{0.432 + 2 \cdot 0.288 + 3 \cdot 0.064}{3} = \frac{1.2}{3} = 0.4$, which is $p$. No sample of 3 can give $\hat{p} = 0.4$, but on average $\hat{p}$ is exactly right.
:::

::: pitfall
The sampling distribution is not the distribution of the data in one sample. The data of one sample of 25 students is a list of 25 zeros and ones. The sampling distribution is about the values of $\hat{p}$ over all possible samples. Ask "the distribution of what?" each time.
:::

::: check chk:sdi-simulation
1. In a simulation of samples of 25 from a population with $p = 0.4$, which result is more surprising: $\hat{p} = 0.44$ or $\hat{p} = 0.76$? Use @fig:sdi-simulate.
2. Write the formula for one cell of a spreadsheet that simulates one roll of a die, with 1 for a six and 0 for the other results.
3. Let $p = 0.5$ and $n = 2$. Give the sampling distribution of $\hat{p}$.
:::
