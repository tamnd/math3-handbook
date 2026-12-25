---
title: "Is the coin fair?"
---

A friend shows you a coin and tosses it 20 times. It shows heads 16 times. Is the coin fair? A fair coin can show 16 heads in 20 tosses, and an unfair coin can show 10. So no result proves anything for sure. But the binomial distribution tells us how surprising a result is, if the coin is fair. In this section we take a first look at this kind of argument. S22 makes it exact.

## How surprising is a result

Suppose that the coin is fair. Then the number $X$ of heads in 20 tosses has the distribution $\operatorname{Bin}(20, \frac{1}{2})$, with the mean 10 and the standard deviation $\sqrt{5} \approx 2.24$. The result 16 is 6 above the mean. We do not ask for the probability of exactly 16 heads, because each single value is unlikely. We ask for the probability of a result at least as far from the mean as 16:
$$ \begin{aligned} P(X \ge 16) &= \frac{\binom{20}{16} + \binom{20}{17} + \binom{20}{18} + \binom{20}{19} + \binom{20}{20}}{2^{20}} \\ &= \frac{4845 + 1140 + 190 + 20 + 1}{1\,048\,576} = \frac{6196}{1\,048\,576} \approx 0.0059. \end{aligned} $$
A coin that favours tails is as suspect as a coin that favours heads. By the symmetry of @sec:bdi-shape, $P(X \le 4)$ is also about 0.0059. So a fair coin gives a result at least as far from 10 as 16 with the probability of about 0.012, about once in 85 series of 20 tosses. @fig:bdi-tail shows these results.

::: figure fig:bdi-tail {fig=s21-bdi-tail width=0.85}
The distribution $\operatorname{Bin}(20, \frac{1}{2})$ of the number of heads in 20 tosses of a fair coin. The dark bars are the results at least 6 away from the mean 10: 0 to 4 heads and 16 to 20 heads. Together they have the probability of about 0.012.
:::

Now there are two ways to explain the 16 heads. Either the coin is fair and a rare thing happened, or the coin is not fair. A probability of 0.012 is small, so most people doubt that the coin is fair. Compare a result of 13 heads. Then $P(X \ge 13) \approx 0.13$, and with the other side about 0.26. Such a result comes in about one series of four with a fair coin, so it gives no good reason for doubt.

::: example ex:bdi-die (A die that likes six)
A player rolls a die 30 times and gets 10 sixes. If the die is fair, the number of sixes has the distribution $\operatorname{Bin}(30, \frac{1}{6})$, with the mean 5 and the standard deviation $\sqrt{30 \cdot \frac{1}{6} \cdot \frac{5}{6}} \approx 2.04$. A sum of the formula gives $P(X \ge 10) \approx 0.020$. So a fair die gives 10 or more sixes in about one series of 50. This gives a reason to doubt the die. Here we ask only about too many sixes, because the player says that the die likes six.
:::

::: example ex:bdi-arbuthnot (Boys and girls in London)
In 1710 John Arbuthnot looked at the records of births in London for the 82 years from 1629 to 1710. In every year more boys than girls were born [@arbuthnot1710]. Suppose that each year has more boys with the probability $\frac{1}{2}$, independently. Then the number of years with more boys has the distribution $\operatorname{Bin}(82, \frac{1}{2})$, and 82 such years have the probability
$$ \left(\frac{1}{2}\right)^{82} \approx 2 \cdot 10^{-25}. $$
Arbuthnot concluded that chance cannot explain the records. This argument is perhaps the first test of significance [@oconnor2005ar].
:::

## What the probability says

The number 0.012 for the coin is a [[conditional-probability-school|conditional probability]], in the language of Chapter 8. It is the probability of a result this far from the mean, given that the coin is fair. It is not the probability that the coin is fair, given the result. To find that second probability, you need Bayes' rule of Chapter 10 and a probability of a fair coin before the tosses.

S22 turns this argument into a test with a rule fixed in advance. A common rule doubts the claim when the probability is less than 0.05. S22 also measures the risk of a wrong decision, in both directions.

::: pitfall pit:bdi-proof (A large probability is no proof)
If 20 tosses give 11 heads, the result is close to the mean, and it gives no reason to doubt the coin. But it does not prove that the coin is fair. A coin with $p = 0.55$ gives 10, 11 or 12 heads about as often as a fair coin. Few tosses cannot tell such coins apart. To see a small difference from $\frac{1}{2}$, you need many tosses, as the standard deviation $\sqrt{\frac{p(1 - p)}{n}}$ of @sec:bdi-mean shows.
:::

::: check chk:bdi-decide
1. A coin gives 15 heads in 20 tosses. Use $P(X \ge 15) \approx 0.021$ to find the probability of a result at least as far from 10 in either direction, for a fair coin. Do you doubt the coin?
2. A coin gives 7 heads in 10 tosses. Find $P(X \ge 7)$ for a fair coin. Do you doubt the coin?
3. Explain in your own words why we compute $P(X \ge 16)$ and not $P(X = 16)$.
4. A machine makes bolts, and 5% of them are bad. In a sample of 20 bolts, 4 are bad. Find the probability of at least 4 bad bolts, if the machine works as claimed.
:::
