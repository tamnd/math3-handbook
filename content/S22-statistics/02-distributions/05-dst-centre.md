---
title: "Mean or median?"
---

The ozone readings of New York in 1973 have the mean 42.1 ppb and the [[data-median|median]] 31.5 ppb [@chambers1983]. Both numbers claim to describe the centre, but they differ by a third. Which one should a report give? The answer depends on the shape of the distribution and on the question that the number must answer. In this section we see what each number does best.

## What the median makes smallest

The mean is the balance point. The median has its own property: it is the number closest to the data, in the sum of the distances.

::: proposition prop:dst-median-min (The median makes the sum of distances smallest)
Let $x_1 \leq x_2 \leq \cdots \leq x_n$ be a list in order, and let
$$ S(c) = \sum_{i=1}^{n} |x_i - c| $$
for each number $c$. If $n$ is odd, $S(c)$ is smallest exactly at the median $c = x_{(n+1)/2}$. If $n$ is even, $S(c)$ is smallest exactly at the numbers $c$ from $x_{n/2}$ to $x_{n/2+1}$, and the median is one of them.
:::

::: proof
First take two numbers $a \leq b$ and any $c$. If $a \leq c \leq b$, then $|a - c| + |b - c| = (c - a) + (b - c) = b - a$. If $c < a$, then $|a - c| + |b - c| = (b - a) + 2(a - c) > b - a$. If $c > b$, then in the same way the sum is $(b - a) + 2(c - b) > b - a$. So the sum of the two distances is at least $b - a$, with equality exactly when $c$ lies from $a$ to $b$.

Now pair the values from the outside in: $x_1$ with $x_n$, $x_2$ with $x_{n-1}$, and so on. If $n$ is even, there are $\frac{n}{2}$ pairs, and by the first step
$$ S(c) \geq (x_n - x_1) + (x_{n-1} - x_2) + \cdots + (x_{n/2+1} - x_{n/2}) . $$
The right side does not depend on $c$. Equality holds exactly when $c$ lies in each interval from $x_i$ to $x_{n+1-i}$. These intervals are nested, so this means that $c$ lies in the innermost one, from $x_{n/2}$ to $x_{n/2+1}$. The median, the mean of these two values, lies in it.

If $n$ is odd, the middle value $m = x_{(n+1)/2}$ has no partner. Then $S(c)$ is the sum over the $\frac{n-1}{2}$ pairs plus $|m - c|$. The sum over the pairs is smallest for every $c$ in the innermost interval, which contains $m$, and $|m - c| \geq 0$ is smallest only at $c = m$. So $S(c)$ is smallest exactly at $c = m$.
:::

@fig:dst-absdev shows $S(c)$ for the list 1, 2, 4, 7, 11. The graph is made of straight pieces with corners at the data. Its lowest point is at the median 4, with $S(4) = 15$. At the mean 5 the sum is 16. Chapter 3 shows that the mean makes a different sum smallest: the sum of the squares of the deviations.

::: figure fig:dst-absdev {fig=s22-dst-absdev width=0.85}
The sum $S(c)$ of the distances from the list 1, 2, 4, 7, 11 to the number $c$. It is smallest at the median 4.
:::

## The pull of a long tail

The two properties explain how the two numbers react to far values. Move the largest value of a list far to the right. By @prop:mid-outlier of S13, the median does not move, and the mean moves by $\frac{d}{n}$ when the value moves by $d$. The same holds for the mean when any one value moves.

::: proposition prop:dst-move-one (Moving one value)
If one value of a list of $n$ values increases by $d$ and the other values stay the same, the mean increases by $\frac{d}{n}$.
:::

::: proof
The sum of the values increases by $d$, and the number of values stays $n$. So the mean, the sum divided by $n$, increases by $\frac{d}{n}$.
:::

So one value can move the mean as far as we like, if it moves far enough. The median of a list of $n \geq 3$ values cannot be moved past its neighbours by one value. We give this property a name.

::: definition def:dst-resistant (Resistant)
A statistic is **resistant** when a few extreme values of the data cannot change it by much, however far they lie from the rest.
:::

The median and the quartiles are resistant. The mean is not. In a distribution skewed to the right, the long tail pulls the mean towards it, and the mean is usually larger than the median. @fig:dst-skew shows this for the ozone. In a distribution skewed to the left, the mean is usually smaller than the median. In a symmetric distribution the two are equal (@prop:mid-symmetric).

::: figure fig:dst-skew {fig=s22-dst-skew width=1}
The ozone readings of 116 days in New York in 1973 on a density scale [@chambers1983]. The distribution is skewed to the right, and the mean lies to the right of the median.
:::

::: pitfall pit:dst-skew-rule (The rule of skew is not a theorem)
"Skewed to the right, so the mean is larger than the median" is a rule that usually holds, not a theorem. Take the list 0, 0, 0, 0, 1, 1, 1, 1, 1, 3. Its long tail is on the right, at 3. But its median is 1 and its mean is 0.8. A rule of thumb fails most often for counts with few values, where many values equal the median [@vonhippel2005].
:::

## Which number to report

Choose the number that answers the question. The median answers "what is a typical value?" for a skewed list. Half the values lie at or below it and half at or above it, whatever the tail does. That is why reports on incomes and on the prices of houses give the median. The mean answers questions about totals, because the total of the list is $n \bar{x}$. A city that must pay for the water of all its homes needs the mean use, not the median use. When the two numbers differ much, give both, and give the histogram if you can.

::: check chk:dst-centre
1. For the list 2, 3, 3, 8, 20, compute $S(c)$ at $c = 3$ and at $c = 7.2$, the mean.
2. A list of 50 values has the mean 12. The largest value, 40, was an error and should be 90. What is the right mean?
3. A firm has 9 workers who earn 2000 a month and an owner who earns 20,000. Give the mean and the median, and say which one describes the pay of a typical person in the firm.
:::
