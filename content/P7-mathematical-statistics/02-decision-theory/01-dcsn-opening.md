---
title: Two estimates of a proportion
---

Let $X$ be the number of heads in $n = 10$ tosses of a coin with the chance $p$ of heads. The mean of $X/10$ is $p$, and its mean squared error is its variance,
$$ E_p \Big( \frac{X}{10} - p \Big)^2 = \frac{p(1 - p)}{10} . $$
It is $0$ at $p = 0$ and $p = 1$, and $0.025$ at $p = \frac12$.

For the second estimate add $\frac12 \sqrt{10} = 1.58$ heads and the same number of tails to the data, which gives $(X + \frac12 \sqrt{10})/(10 + \sqrt{10})$. After seven heads the first estimate is $0.7$ and the second is $0.652$. The second estimate has a bias. The square of the bias and the variance add up to
$$ \frac{10 \, p(1 - p) + 10 \, (\frac12 - p)^2}{(10 + \sqrt{10})^2} = \frac{10 \cdot \frac14}{(10 + \sqrt{10})^2} = 0.01443 , $$ {#eq:dcsn-ten-tosses}
because $p(1 - p) + (\frac12 - p)^2 = \frac14$. The error does not depend on $p$. The number $\frac12 \sqrt{10}$ was chosen for this.

The first estimate has the smaller error for $p < 0.1749$ and for $p > 0.8251$, and the second one has the smaller error between these values. For most coins $p$ is near $\frac12$. For the chance of a rare fault in a factory $p$ is near $0$. So the choice depends on what we know about $p$ before the experiment, and on what we fear.

## Three ways to choose

1. Throw away the estimates that lose against another one for every $p$. The estimate $\frac{X + 1}{10}$ is one of them: its error is that of $\frac{X}{10}$ plus $0.01$. This does not end with one estimate, but it makes the list shorter.
2. Average the error with weights. For equal weights on $[0, 1]$ the mean of $p(1 - p)/10$ is $\frac{1}{60} = 0.0167$, and the second estimate has the smaller mean.
3. Look at the largest error. The largest errors are $0.025$ and $0.01443$. We prove in @sec:dcsn-minimax that no estimate has a largest error below $0.01443$, and that no other estimate reaches this value.

The rest of the chapter studies these three ways for every kind of decision: for estimates, tests, and for losses other than the squared error.

## A surprise with ten means

Ten laboratories measure ten quantities $\theta_1, \ldots, \theta_{10}$ that have nothing to do with each other. Each gets one value $X_i$ with the law $N(\theta_i, 1)$, and the values are independent. As an estimate of $\theta_i$ take $X_i$. The total squared error $\sum_i (X_i - \theta_i)^2$ has the mean $10$.

Now multiply all ten values by one factor that is made from all of them:
$$ \Big( 1 - \frac{8}{X_1^2 + \cdots + X_{10}^2} \Big) X_i , \qquad i = 1, \ldots, 10 . $$ {#eq:dcsn-ten-means}
The mean of the total squared error of these ten numbers is less than $10$, for all values of $\theta_1, \ldots, \theta_{10}$. If all $\theta_i$ are $0$, it is $2$. If $\sum_i \theta_i^2 = 20$, it is $7.59$. We prove this in @sec:dcsn-stein. The gain is in the total. For one laboratory the new estimate can be worse than $X_i$.

::: check chk:dcsn-opening
1. Compute the mean squared error of the estimate $(X + 1)/12$ for ten tosses at $p = \frac12$ and at $p = 0$.
2. In way 1, why can we not throw away the constant estimate $\frac12$?
3. For $n = 100$ tosses the second estimate is $(X + 5)/110$. What is its mean squared error?
:::
