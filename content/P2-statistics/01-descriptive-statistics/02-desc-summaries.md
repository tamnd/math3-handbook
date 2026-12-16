---
title: Centre and spread
---

A summary of centre is one number that stands for the whole data. S22 gave two of them, the mean and the median, and said that the median resists wild values and the mean does not. This section says what each one is best at, adds a summary between them, and does the same for the spread. We write the sorted data as $x_{(1)} \le x_{(2)} \le \cdots \le x_{(n)}$; Section 3 studies them as random variables.

## The mean and the median

The mean of the data is $\bar{x} = \frac1n \sum_{i=1}^n x_i$. The median of the data is the middle value $x_{((n+1)/2)}$ when $n$ is odd, and the mean $\frac12 (x_{(n/2)} + x_{(n/2+1)})$ of the two middle values when $n$ is even. Each one is the best centre for its own measure of distance.

::: proposition prop:desc-mean-minimizes (The mean minimizes squared deviations)
For all real numbers $x_1, \ldots, x_n$ and $c$,
$$ \sum_{i=1}^n (x_i - c)^2 = \sum_{i=1}^n (x_i - \bar{x})^2 + n (\bar{x} - c)^2 . $$
So the sum of squared deviations from $c$ is smallest at $c = \bar{x}$, and only there.
:::

::: proof
Write $x_i - c = (x_i - \bar{x}) + (\bar{x} - c)$ and expand the square. The sum of the cross terms is $2 (\bar{x} - c) \sum_i (x_i - \bar{x})$, and $\sum_i (x_i - \bar{x}) = n\bar{x} - n\bar{x} = 0$. The last term $n (\bar{x} - c)^2$ is positive unless $c = \bar{x}$.
:::

::: proposition prop:desc-median-minimizes (A median minimizes absolute deviations)
Let $g(c) = \sum_{i=1}^n \lvert x_i - c \rvert$. If $n$ is odd, $g$ has its least value at the median $x_{((n+1)/2)}$ only. If $n$ is even, $g$ has its least value at each point of the interval $[x_{(n/2)}, x_{(n/2+1)}]$, and so at the median.
:::

::: proof
Each term $\lvert x_i - c \rvert$ is a continuous function of $c$ with the slope $-1$ for $c < x_i$ and $+1$ for $c > x_i$. So $g$ is continuous and piecewise linear. At a point $c$ that is not a data value, its slope is $L(c) - R(c)$, where $L(c)$ is the number of values below $c$ and $R(c) = n - L(c)$ the number above $c$. The slope is negative while fewer than $\frac{n}{2}$ values lie below $c$, and positive once more than $\frac{n}{2}$ do. For odd $n$ the slope changes sign at $x_{((n+1)/2)}$, so $g$ decreases up to this point and increases after it. For even $n$ the slope is 0 between $x_{(n/2)}$ and $x_{(n/2+1)}$, so $g$ is constant there. It decreases before this interval and increases after it.
:::

@fig:desc-mean-median shows the two functions for the sleep data. The sum of squares is a parabola with its vertex at $\bar{x} = 1.58$. The sum of absolute values is a broken line with its least value on $[1.3, 1.3]$, the one point 1.3, because the two middle values are equal.

::: figure fig:desc-mean-median {fig=p2-desc-mean-median width=1}
The sleep data. (a) The sum of squared deviations $\sum_i (x_i - c)^2$, a parabola with its least value at the mean $1.58$. (b) The sum of absolute deviations $\sum_i \lvert x_i - c \rvert$, a broken line with a corner at each data value and its least value at the median $1.3$.
:::

The two propositions explain the behaviour of the two summaries. A value far out adds a large square to the first sum. To make that square smaller, the minimizer moves toward the value. In the second sum a value far out adds only a slope of $\pm 1$, the same as a value close by. So the median does not care how far out a value is, only on which side it is.

## The trimmed mean

The mean uses all the values with equal weight, and the median uses only the middle one or two. A trimmed mean removes a fixed share of the values at each end and takes the mean of the rest.

::: definition def:desc-trimmed-mean (Trimmed mean)
Let $0 \le \alpha < \frac12$ and $g = \lfloor \alpha n \rfloor$. The **trimmed mean** of the data at the level $\alpha$ is
$$ \bar{x}_\alpha = \frac{1}{n - 2g} \sum_{i = g + 1}^{n - g} x_{(i)} , $$
the mean of the values that remain after the $g$ least and the $g$ greatest values are removed.
:::

For $\alpha = 0$ the trimmed mean is the mean. When $\alpha$ is close to $\frac12$, it keeps only the one or two middle values, so it is the median. The levels $\alpha = 0.1$ and $\alpha = 0.2$ are common. Judges of diving and figure skating use the same idea when they drop the highest and the lowest scores. The code sorts the data and adds the middle part:

```go file=examples/P2/describe/describe.go region=trimmed
g := int(math.Floor(alpha * float64(len(s)))) // removed at each end
sum := 0.0
for _, x := range s[g : len(s)-g] {
    sum += x
}
return sum / float64(len(s)-2*g)
```

A summary resists wild values when a few values far out cannot move it far. The S22 name is a resistant statistic. One way to measure this is the smallest share of the values that we must change to move the summary as far as we like. For the mean the share is $\frac1n$: one value moved to $10^9$ moves the mean by about $\frac{10^9}{n}$. For the trimmed mean at the level $\alpha$ it is $\frac{g + 1}{n}$, about $\alpha$. For the median it is about $\frac12$. @fig:desc-trimmed moves the largest sleep difference from 4.6 to 20 and follows the three summaries.

::: figure fig:desc-trimmed {fig=p2-desc-trimmed width=1}
The sleep data with the largest value $x_{(10)}$ moved from 4.6 to 20. The mean grows along a line with the slope $\frac{1}{10}$, from 1.58 to 3.12. The trimmed mean at $\alpha = 0.1$ stays at 1.4, and the median stays at 1.3.
:::

## The sample variance

The spread of data around the mean is measured by the mean of the squared deviations. For a sample there are two versions, with the divisor $n$ and with the divisor $n - 1$.

::: definition def:desc-sample-variance (Sample variance)
Let $X_1, \ldots, X_n$ be a sample with $n \ge 2$. The **sample variance** is
$$ S_n^2 = \frac{1}{n - 1} \sum_{i=1}^n (X_i - \overline{X}_n)^2 , $$
and its square root $S_n$ is the sample standard deviation. The same sum divided by $n$ is written $\hat{\sigma}_n^2$, so $\hat{\sigma}_n^2 = \frac{n - 1}{n} S_n^2$.
:::

On data, $s^2$ and $s$ are the values of $S_n^2$ and $S_n$; $s$ is the sample standard deviation of S22. The divisor $n - 1$ has a reason, and the next proposition gives it.

::: proposition prop:desc-variance-identity (The variance identity)
For all real numbers $x_1, \ldots, x_n$,
$$ \sum_{i=1}^n (x_i - \bar{x})^2 = \sum_{i=1}^n x_i^2 - n \bar{x}^2 . $$
If $X_1, \ldots, X_n$ is an i.i.d. sample from a law with the variance $\sigma^2 < \infty$, then $\mathbb{E}[S_n^2] = \sigma^2$ and $\mathbb{E}[\hat{\sigma}_n^2] = \frac{n - 1}{n} \sigma^2$.
:::

::: proof
The first claim is @prop:desc-mean-minimizes with $c = 0$. For the second, let $\mu$ be the mean of the law and use @prop:desc-mean-minimizes with $c = \mu$:
$$ \sum_{i=1}^n (X_i - \mu)^2 = \sum_{i=1}^n (X_i - \overline{X}_n)^2 + n (\overline{X}_n - \mu)^2 . $$
Take expectations. The left side has the mean $n \sigma^2$. By @thm:variance-of-sum the mean $\overline{X}_n$ has the variance $\frac{\sigma^2}{n}$, so the last term has the mean $\sigma^2$. So the middle sum has the mean $(n - 1) \sigma^2$, and dividing by $n - 1$ gives $\mathbb{E}[S_n^2] = \sigma^2$.
:::

The deviations $X_i - \overline{X}_n$ are measured from the sample mean, which sits closer to the data than $\mu$ does, by @prop:desc-mean-minimizes. So they are a little too small on average, and the divisor $n - 1$ corrects them. In the language of Chapter 3, $S_n^2$ is an unbiased estimator of $\sigma^2$ and $\hat{\sigma}_n^2$ is not. For $n = 10$ the difference is 5 percent in the standard deviation. Student's table of 1908 gives the standard deviation of the sleep differences as 1.17, with the divisor $n$; with $n - 1$ it is 1.23.

## Computing the variance

The identity $\sum (x_i - \bar{x})^2 = \sum x_i^2 - n\bar{x}^2$ suggests a program that reads the data once and adds the values and their squares. It is the formula of many old calculators:

```go file=examples/P2/describe/describe.go region=onepass
for _, x := range xs {
    s += x
    s2 += x * x
}
mean = s / n
variance = (s2 - n*mean*mean) / (n - 1)
```

In exact arithmetic it is correct. In floating point it can fail. Take the four values $10^9 + 4$, $10^9 + 7$, $10^9 + 13$ and $10^9 + 16$, with the sample variance $\frac{36 + 9 + 9 + 36}{3} = 30$. The sum of squares is near $4 \cdot 10^{18}$, and a float64 near $4 \cdot 10^{18}$ has a spacing of 512. The difference of the two large numbers keeps none of the correct digits, and the program prints $-170.67$, a negative variance.

The two-pass method computes $\bar{x}$ first and then $\sum (x_i - \bar{x})^2$. It is accurate, but it reads the data twice, and it cannot work on a stream of values that is not stored. B. P. Welford gave an update that keeps the mean and the sum of squared deviations as the values arrive [@welford1962].

::: algorithm alg:desc-welford (Welford's method)
Input: the values $x_1, x_2, \ldots$ one at a time. Output: after $k$ values, their mean $m_k$ and $M_k = \sum_{i \le k} (x_i - m_k)^2$.

1. Start with $k = 0$, $m_0 = 0$ and $M_0 = 0$.
2. For each new value $x$, increase $k$ by 1 and let $d = x - m_{k-1}$.
3. Let $m_k = m_{k-1} + \frac{d}{k}$.
4. Let $M_k = M_{k-1} + d \, (x - m_k)$.
5. The sample variance of the first $k$ values is $\frac{M_k}{k - 1}$ for $k \ge 2$.
:::

```go file=examples/P2/describe/describe.go region=welford
w.n++
d := x - w.mean            // the distance to the old mean
w.mean += d / float64(w.n) // the new mean
w.m2 += d * (x - w.mean)   // old distance times new distance
```

The update of the mean is the mean of $k - 1$ values and one more value, with the weights $\frac{k-1}{k}$ and $\frac1k$. For the update of $M_k$, apply @prop:desc-mean-minimizes to the first $k - 1$ values with $c = m_k$, and add the term of $x_k$:
$$ M_k = M_{k-1} + (k - 1)(m_{k-1} - m_k)^2 + (x_k - m_k)^2 . $$
Here $m_{k-1} - m_k = -\frac{d}{k}$ and $x_k - m_k = \frac{k-1}{k} d$. The two added terms are $\frac{(k-1) d^2}{k^2} + \frac{(k-1)^2 d^2}{k^2} = \frac{k - 1}{k} d^2 = d \, (x_k - m_k)$, as in step 4.

The method never forms a large square. It works with the distances $d$ to the current mean, which are of the size of the spread. On the four values near $10^9$ it returns 30. The tests of the package also draw $10^5$ values $10^9 + Z$ with $Z$ standard normal. There Welford's method agrees with the true variance to 6 digits, and the one-pass formula is wrong by a factor of more than $10^4$.

## The median absolute deviation

The sample standard deviation uses squares, so one wild value can make it as large as we like. The interquartile range $Q_3 - Q_1$ of S13 resists such values (see interquartile range). A second resistant measure uses the median twice.

::: definition def:desc-mad (Median absolute deviation)
Let $m$ be the median of the data $x_1, \ldots, x_n$. The **median absolute deviation** is the median of the distances $\lvert x_1 - m \rvert, \ldots, \lvert x_n - m \rvert$. We write it $\operatorname{MAD}$.
:::

For normal data the MAD is smaller than the standard deviation. If $X$ is normal with mean $\mu$ and standard deviation $\sigma$, then the median of $\lvert X - \mu \rvert$ is $\sigma \, \Phi^{-1}(\frac34) \approx 0.6745 \, \sigma$. So $1.4826 \cdot \operatorname{MAD}$ estimates $\sigma$ for normal data, and the package has this factor as the constant `MADNormal`.

::: example ex:desc-sleep-summaries (The summaries of the sleep data)
The sorted differences are 0.0, 0.8, 1.0, 1.2, 1.3, 1.3, 1.4, 1.8, 2.4, 4.6. Their sum is 15.8, so $\bar{x} = 1.58$, and the two middle values give the median $1.3$. For the trimmed mean at $\alpha = 0.1$, $g = 1$: we remove 0.0 and 4.6 and get $\frac{11.2}{8} = 1.4$.

The squared deviations from 1.58 add to 13.616, so $s^2 = \frac{13.616}{9} = 1.513$ and $s = 1.230$. The distances from the median 1.3 are, sorted, 0, 0, 0.1, 0.1, 0.3, 0.5, 0.5, 1.1, 1.3, 3.3. Their median is $\operatorname{MAD} = 0.4$, and $1.4826 \cdot 0.4 = 0.59$. The quartiles of S13 are $Q_1 = 1.0$ and $Q_3 = 1.8$, so the interquartile range is 0.8.

The resistant measures of spread, 0.59 and $\frac{0.8}{1.349} = 0.59$, agree with each other and are half of $s = 1.23$. The value 4.6 makes up 9.1 of the 13.616 in the sum of squares.
:::

The factor $1.349$ is $2 \, \Phi^{-1}(\frac34)$, the interquartile range of the standard normal law. When the scaled MAD and the scaled interquartile range are much smaller than $s$, a few values far out carry most of the sum of squares. This is a reason to look at those values before using $s$.

::: pitfall pit:desc-two-mads (Two summaries called MAD)
S13 defines the mean absolute deviation, the mean of the distances from the mean. This section defines the median absolute deviation, the median of the distances from the median. Both are called MAD in some books and programs. For the sleep data the first is 0.81 and the second is 0.4. Say which one you use.
:::

::: check chk:desc-summaries
1. Find the mean, the median and the trimmed mean at $\alpha = 0.2$ of the data 2, 3, 3, 4, 5, 6, 30.
2. For the same data, find $s^2$ and the MAD.
3. Show that adding the same number $b$ to every value moves the mean, the median and the trimmed mean by $b$, and leaves $s^2$ and the MAD unchanged.
:::
