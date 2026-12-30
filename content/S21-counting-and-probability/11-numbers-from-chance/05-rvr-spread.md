---
title: "How far from the mean"
---

Three games at a fair cost the same to play. Game A always pays 2. Game B pays 0 or 4, each with the probability $\frac{1}{2}$. Game C pays 20 with the probability $\frac{1}{10}$ and 0 otherwise. Each game has the expected win 2. But they are not alike. In game A you know the win before you play. In game C you win nothing 9 times in 10, and a large amount once in a while. The expected value does not see this difference. We need a second number that measures how far the values spread from the mean. @fig:rvr-spread shows the three games.

::: figure fig:rvr-spread {fig=s21-rvr-spread width=0.95}
The distributions of the wins in the games A, B and C. The dashed line marks the expected win 2 in each game. The standard deviations are 0, 2 and 6.
:::

## Variance and standard deviation

The difference between a value and the mean is $X - E(X)$. Its mean is $E(X) - E(X) = 0$, by @prop:rvr-linear, because the positive and the negative differences cancel. So we square the differences first.

::: definition def:rvr-variance (Variance and standard deviation) {lean="none: the school form of ProbabilityTheory.variance for a random variable with finitely many values"}
Let $X$ be a random variable with the expected value $E(X)$. The **variance** of $X$ is the mean of the squared distance from $E(X)$:
$$ \operatorname{Var}(X) = E\Big(\big(X - E(X)\big)^2\Big). $$
The **standard deviation** of $X$ is $\sigma = \sqrt{\operatorname{Var}(X)}$.
:::

The variance is at least 0, because it is a mean of squares. It is 0 only when $X$ is equal to $E(X)$ with the probability 1. The standard deviation has the same unit as $X$: if $X$ is a length in metres, then $\operatorname{Var}(X)$ is in square metres and $\sigma$ in metres. Roughly, $\sigma$ is a typical distance of $X$ from its mean.

::: example ex:rvr-three-games (The three games)
In game A the win is always 2, so $\operatorname{Var}(A) = 0$ and $\sigma = 0$. In game B the difference $B - 2$ is $-2$ or 2, and its square is always 4, so $\operatorname{Var}(B) = 4$ and $\sigma = 2$. In game C the squared distance is $(0 - 2)^2 = 4$ with the probability $\frac{9}{10}$ and $(20 - 2)^2 = 324$ with the probability $\frac{1}{10}$. So
$$ \operatorname{Var}(C) = 4 \cdot \frac{9}{10} + 324 \cdot \frac{1}{10} = 3.6 + 32.4 = 36, $$
and $\sigma = 6$.
:::

## A shorter way

::: theorem thm:rvr-shortcut (The variance from the mean of the square)
For each random variable $X$,
$$ \operatorname{Var}(X) = E(X^2) - E(X)^2. $$
:::

::: proof
Write $m = E(X)$, a number. Then $(X - m)^2 = X^2 - 2mX + m^2$. By the linearity of expectation and @prop:rvr-linear,
$$ \operatorname{Var}(X) = E(X^2) - 2m E(X) + m^2 = E(X^2) - 2m^2 + m^2 = E(X^2) - m^2. $$
:::

::: example ex:rvr-die-var (One die)
For one die, $E(X) = \frac{7}{2}$ and $E(X^2) = \frac{91}{6}$ by @pit:rvr-square. So
$$ \operatorname{Var}(X) = \frac{91}{6} - \frac{49}{4} = \frac{182 - 147}{12} = \frac{35}{12} \approx 2.92, $$
and $\sigma \approx 1.71$.
:::

For an indicator variable $I_A$ with $P(A) = p$, we have $I_A^2 = I_A$, because $0^2 = 0$ and $1^2 = 1$. So $E(I_A^2) = p$, and
$$ \operatorname{Var}(I_A) = p - p^2 = p(1 - p). $$
It is largest, $\frac{1}{4}$, at $p = \frac{1}{2}$, and it is 0 at $p = 0$ and $p = 1$, when there is no chance at all.

::: proposition prop:rvr-var-linear (Change of scale)
For each random variable $X$ and all numbers $a$ and $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, and the standard deviation of $aX + b$ is $|a|$ times the standard deviation of $X$.
:::

::: proof
By @prop:rvr-linear, $aX + b - E(aX + b) = a\big(X - E(X)\big)$. Its square is $a^2 \big(X - E(X)\big)^2$, and its mean is $a^2 \operatorname{Var}(X)$. Take the square root.
:::

A shift by $b$ moves all values by the same amount, so it does not change the spread. A change of unit, such as from metres to centimetres, multiplies the standard deviation by 100.

## Sums of independent random variables

For the mean of a sum, @thm:rvr-linearity needs no condition. For the variance of a sum, we need a condition. In Chapter 9, two events $A$ and $B$ are [[independent-events-school|independent]] when $P(A \cap B) = P(A)P(B)$. We call two random variables $X$ and $Y$ independent when the events $X = x$ and $Y = y$ are independent for each value $x$ of $X$ and each value $y$ of $Y$. The numbers on two dice are independent in this sense.

::: theorem thm:rvr-independent (Products and sums of independent random variables)
If $X$ and $Y$ are independent random variables, then $E(XY) = E(X)E(Y)$ and
$$ \operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y). $$
:::

::: proof
Sort the outcomes by the pair of values $(x, y)$ of $X$ and $Y$. As in the proof of @thm:rvr-outcomes,
$$ \begin{aligned} E(XY) &= \sum_{x, y} xy\, P(X = x \text{ and } Y = y) = \sum_{x, y} xy\, P(X = x) P(Y = y) \\ &= \Big(\sum_x x P(X = x)\Big)\Big(\sum_y y P(Y = y)\Big). \end{aligned} $$
This is $E(X)E(Y)$. For the variance, expand $(X + Y)^2$ and use @thm:rvr-shortcut:
$$ \begin{aligned} \operatorname{Var}(X + Y) &= E(X^2) + 2E(XY) + E(Y^2) - \big(E(X) + E(Y)\big)^2 \\ &= \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\big(E(XY) - E(X)E(Y)\big). \end{aligned} $$
The last bracket is 0.
:::

The same expansion works for $n$ random variables $X_1, \dots, X_n$ when each two of them are independent: then $\operatorname{Var}(X_1 + \dots + X_n) = \operatorname{Var}(X_1) + \dots + \operatorname{Var}(X_n)$. For the sum $S$ of two dice, $\operatorname{Var}(S) = \frac{35}{12} + \frac{35}{12} = \frac{35}{6}$, and $\sigma \approx 2.42$. Chapter 12 uses this rule for the number of successes in $n$ trials.

::: pitfall pit:rvr-double (Twice the same die)
Kim says: "$\operatorname{Var}(X + X) = \operatorname{Var}(X) + \operatorname{Var}(X) = 2 \operatorname{Var}(X)$." But $X + X = 2X$, and @prop:rvr-var-linear gives $\operatorname{Var}(2X) = 4 \operatorname{Var}(X)$. The rule for sums needs independent random variables, and $X$ is not independent of itself. To double one roll spreads the values more than to add two rolls: $2X$ for a die has $\sigma \approx 3.42$, but the sum of two dice has $\sigma \approx 2.42$.
:::

::: check chk:rvr-spread
1. A random variable takes the values 1 and 5, each with the probability $\frac{1}{2}$. Find its variance and its standard deviation.
2. Find the variance of the number of sixes in two rolls of a die, with the table of @chk:rvr-distribution. Check the answer with @thm:rvr-independent.
3. A random variable $X$ has $E(X) = 10$ and $\sigma = 3$. Find the mean and the standard deviation of $Y = 2X - 5$ and of $Z = 100 - X$.
4. Which of the games A, B and C would you choose, and why? Does the expected value help you choose?
:::
