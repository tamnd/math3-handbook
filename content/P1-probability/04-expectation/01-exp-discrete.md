---
title: The expectation of a discrete random variable
---

Toss a fair coin until the first head, and let $N$ be the number of tosses. Then $\mathbb{P}(N = n) = 2^{-n}$ for $n = 1, 2, 3, \ldots$ How many tosses do you need on average? The die of the opening had six values, and we took the weighted mean $\sum x \, p(x)$. Here the same recipe gives a series,
$$ 1 \cdot \tfrac12 + 2 \cdot \tfrac14 + 3 \cdot \tfrac18 + 4 \cdot \tfrac{1}{16} + \cdots , $$
and we must ask whether it converges, and whether its sum depends on the order of the terms.

## The definition

Let $X$ be a discrete random variable with the probability mass function $p_X$ (@def:pmf). So $X$ takes its values in a countable set $S$, and $p_X(x) = \mathbb{P}(X = x)$ for $x \in S$. The values in $S$ have no natural order in general: $S$ could be the integers, or the rational numbers. So we ask for a sum that does not depend on the order, and by @prop:ser-rearrange-absolute absolute convergence gives such a sum.

::: definition def:expectation-discrete (Expectation of a discrete random variable)
Let $X$ be a discrete random variable with values in a countable set $S$ and the probability mass function $p_X$. If
$$ \sum_{x \in S} |x| \, p_X(x) < \infty , $$
then $X$ has an **expectation**, also called its mean, and it is the number
$$ \mathbb{E}[X] = \sum_{x \in S} x \, p_X(x) . $$
If the sum of $|x| \, p_X(x)$ is infinite, then $X$ has no expectation.
:::

::: lean def:expectation-discrete
:::

When $S$ is finite, the condition holds, and $\mathbb{E}[X]$ is a finite weighted mean, as for the die. When $S$ is infinite, list it as $x_1, x_2, \ldots$ The condition says that the series $\sum_k x_k \, p_X(x_k)$ converges absolutely. Then each listing gives the same sum, by @prop:ser-rearrange-absolute, and $\mathbb{E}[X]$ is well defined.

For a random variable $X \ge 0$ the terms are nonnegative, and the sum $\sum_x x \, p_X(x)$ always has a value in $[0, \infty]$. We then write $\mathbb{E}[X] = \infty$ when the sum diverges. This is a convenient way to speak, but such an $X$ has no expectation in the sense of @def:expectation-discrete.

## Examples

::: example ex:exp-discrete-examples (Expectations of discrete random variables)
1. A fair die: $\mathbb{E}[X] = \frac16 (1 + 2 + \cdots + 6) = \frac{21}{6} = 3.5$.
2. A constant: if $X = c$ for each outcome, then $\mathbb{E}[X] = c \cdot 1 = c$.
3. An indicator: for an event $A$, let $\mathbf{1}_A$ be 1 on $A$ and 0 off $A$. Then $\mathbb{E}[\mathbf{1}_A] = 0 \cdot \mathbb{P}(A^c) + 1 \cdot \mathbb{P}(A) = \mathbb{P}(A)$. A coin with the head probability $p$, scored 1 for a head, has the mean $p$.
4. The first head: $\mathbb{E}[N] = \sum_{n \ge 1} n \, 2^{-n}$. The terms are nonnegative, and the ratio test (@thm:ratio-test) shows that the series converges. We find its sum below.
:::

To sum the series of the first head, take a coin with the head probability $q \in (0, 1]$, so that $\mathbb{P}(N = n) = (1 - q)^{n - 1} q$. Put $r = 1 - q$. For $0 \le r < 1$ the geometric series $\sum_{n \ge 0} r^n = \frac{1}{1 - r}$ converges absolutely, so its Cauchy product with itself converges to $\frac{1}{(1 - r)^2}$ (@thm:cauchy-product). The term number $n$ of the product is $\sum_{k=0}^{n} r^k r^{n-k} = (n + 1) r^n$. So
$$ \sum_{n=1}^{\infty} n r^{n-1} = \sum_{n=0}^{\infty} (n + 1) r^n = \frac{1}{(1 - r)^2} , \qquad \mathbb{E}[N] = q \sum_{n=1}^{\infty} n (1 - q)^{n-1} = \frac{q}{q^2} = \frac{1}{q} . $$
A fair coin needs 2 tosses on average, and a die needs 6 rolls on average for the first six. @sec:exp-tail gives a second proof, without the Cauchy product.

## Non-examples

A random variable can have probabilities that sum to 1 and still have no expectation. The probabilities must go to 0, but they can go to 0 too slowly for the weighted sum.

::: example ex:exp-no-mean-discrete (No expectation)
1. Let $\mathbb{P}(X = n) = \frac{1}{n(n + 1)}$ for $n = 1, 2, 3, \ldots$ These numbers sum to 1, since the sum telescopes. But
$$ \sum_{n=1}^{\infty} n \cdot \frac{1}{n(n + 1)} = \sum_{n=1}^{\infty} \frac{1}{n + 1} = \infty $$
by @prop:harmonic-diverges. So $\mathbb{E}[X] = \infty$.
2. Let $Y = (-1)^n n$ when $X = n$, with $X$ as in part 1. The series $\sum_n (-1)^n n \cdot \frac{1}{n(n+1)} = \sum_n \frac{(-1)^n}{n + 1}$ converges by the alternating series test, but not absolutely. By @thm:riemann-rearrangement, a new order of the values can give any sum. So no sum is the right one, and $Y$ has no expectation.
:::

## Expectation as a sum over outcomes

On a discrete probability space (@def:discrete-probability-space) we can also sum over the outcomes. This form is useful when $X$ is a complicated function of the outcome.

::: proposition prop:exp-outcome-sum (Sum over outcomes)
Let $(\Omega, \mathcal{P}(\Omega), \mathbb{P})$ be a discrete probability space with the weights $p$, and let $X : \Omega \to \mathbb{R}$. Then $X$ has an expectation exactly when $\sum_{\omega \in \Omega} |X(\omega)| \, p(\omega) < \infty$, and then
$$ \mathbb{E}[X] = \sum_{\omega \in \Omega} X(\omega) \, p(\omega) . $$
:::

::: proof
The values of $X$ form a countable set $S$, and the events $\{X = x\}$ for $x \in S$ split $\Omega$ into disjoint parts. A sum of nonnegative terms over a countable set does not change when we group the terms, because both sides are the supremum of the same finite sums, as in @sec:ps-discrete. So
$$ \sum_{\omega \in \Omega} |X(\omega)| \, p(\omega) = \sum_{x \in S} \sum_{\omega : X(\omega) = x} |x| \, p(\omega) = \sum_{x \in S} |x| \, p_X(x) . $$
This proves the first claim. When the sum is finite, the same grouping works for the positive values and for the negative values of $X$ separately, since both sums are finite. Subtract the two results.
:::

::: lean prop:exp-outcome-sum
:::

::: example ex:exp-two-dice (A worked example: the larger of two dice)
Roll two fair dice, and let $M$ be the larger of the two numbers. Find $\mathbb{E}[M]$.

First by values. $M \le m$ means that both dice show at most $m$, so $\mathbb{P}(M \le m) = \frac{m^2}{36}$. Hence $\mathbb{P}(M = m) = \frac{m^2 - (m-1)^2}{36} = \frac{2m - 1}{36}$, and
$$ \mathbb{E}[M] = \frac{1}{36} \sum_{m=1}^{6} m (2m - 1) = \frac{1 + 6 + 15 + 28 + 45 + 66}{36} = \frac{161}{36} \approx 4.47 . $$
By @prop:exp-outcome-sum we can also add $\max(a, b)$ over the 36 pairs $(a, b)$ and divide by 36. The row $a = 6$ gives $6 \cdot 6 = 36$, the row $a = 5$ gives $5 \cdot 5 + 6 = 31$, and so on. The total is $36 + 31 + 27 + 24 + 22 + 21 = 161$, as before.
:::

::: pitfall pit:exp-not-a-value (The mean need not be a value)
The mean of a die is 3.5, and no die shows 3.5. The mean is not the most likely value either: the larger of two dice has the mean 4.47, and its most likely value is 6. The mean is a point of balance, as in @fig:exp-balance. A value far out with a small probability can move it a long way.
:::

::: check chk:exp-discrete
1. A random variable takes the values $-1$, $0$, $2$ with the probabilities $0.3$, $0.5$, $0.2$. Find its expectation.
2. In a lottery a ticket costs 2 euros. It wins 1000 euros with the probability $0.001$ and nothing otherwise. Find the expected gain of one ticket.
3. Let $\mathbb{P}(X = n) = \frac{6}{\pi^2 n^2}$ for $n = 1, 2, \ldots$ Does $X$ have an expectation?
:::
