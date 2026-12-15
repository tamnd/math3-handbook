---
title: The conditional expectation as a random variable
---

Go back to the die and the coins of the opening. Given $N = n$, the mean number of heads is $g(n) = \frac{n}{2}$. Before the die is rolled, we do not know $n$, so we do not know which group mean applies. But we know the rule: whatever the die shows, the group mean is half of it. The random variable $g(N) = \frac{N}{2}$ takes the value $\frac{n}{2}$ on the event $\{N = n\}$. It is the best guess of $H$ for a player who sees the die but not the coins, and it changes with the die.

The computation of the opening was $\mathbb{E}[H] = \sum_n \frac{n}{2} \cdot \frac16 = \mathbb{E}\big[\frac{N}{2}\big]$. So the mean of $H$ equals the mean of the random variable $g(N)$. This section names $g(N)$ and proves that this equality always holds.

## The definition

::: definition def:conditional-expectation (Conditional expectation given a random variable)
Let $Y$ have an expectation, and let $X$ be discrete, or let $(X, Y)$ have a joint density. Let $g(x) = \mathbb{E}[Y \mid X = x]$ where @def:conditional-expectation-value or @def:ce-value-density gives a number, and $g(x) = 0$ at the other points. The **conditional expectation** of $Y$ given $X$ is the random variable
$$ \mathbb{E}[Y \mid X] = g(X) . $$
:::

So $\mathbb{E}[Y \mid X]$ is a function of $X$: once you know the value of $X$, you know the value of $\mathbb{E}[Y \mid X]$. The points where we set $g(x) = 0$ do not matter. For a discrete $X$, they are the values with $p_X(x) = 0$, which $X$ never takes. With a density, they form a set that $X$ hits with the probability 0; we show this in the proof of @thm:tower-rule. In both cases the function $g$ is a Borel function in all our examples, so $g(X)$ is a random variable by @prop:rv-function-of-rv.

::: example ex:ce-rv-examples (Conditional expectations as random variables)
1. Die and coins: $\mathbb{E}[H \mid N] = \frac{N}{2}$. It takes the values $\frac12, 1, \dots, 3$, each with the probability $\frac16$.
2. Four tosses (Section 1): $\mathbb{E}[Y \mid X] = X + 1$ and $\mathbb{E}[X \mid Y] = \frac{Y}{2}$.
3. Two buses (Section 2): $\mathbb{E}[Y \mid X] = X + 1$ and $\mathbb{E}[X \mid Y] = \frac{Y}{2}$.
4. Two dice: if $X$ is the first die and $M$ the larger one, then $\mathbb{E}[M \mid X] = \frac{X^2 - X + 42}{12}$ by @ex:ce-dice-max.
:::

## The tower rule

::: theorem thm:tower-rule (Tower rule)
Let $Y$ have an expectation, and let $X$ be discrete, or let $(X, Y)$ have a joint density. Then $\mathbb{E}[Y \mid X]$ has an expectation, and
$$ \mathbb{E}\big[\mathbb{E}[Y \mid X]\big] = \mathbb{E}[Y] . $$
More generally, for each bounded function $h$ such that $h(X)$ is a random variable,
$$ \mathbb{E}\big[h(X) \, \mathbb{E}[Y \mid X]\big] = \mathbb{E}\big[h(X) \, Y\big] . $$
:::

::: proof
The first formula is the second one with $h = 1$, so we prove the second. Let $|h| \le c$.

The discrete case. Let $x$ be a value with $p_X(x) > 0$. By the triangle inequality and the definition of $p_{Y \mid X}$,
$$ |g(x)| \le \sum_y |y| \, p_{Y \mid X}(y \mid x) = \frac{1}{p_X(x)} \sum_y |y| \, p_{X,Y}(x, y) . $$
Multiply by $|h(x)| \, p_X(x)$ and add over $x$. The double series $\sum_x \sum_y |h(x)| \, |y| \, p_{X,Y}(x, y)$ is at most $c \sum_y |y| \, p_Y(y) = c \, \mathbb{E}[|Y|] < \infty$. So the series $\sum_x h(x) g(x) p_X(x)$ converges absolutely, and $h(X) g(X)$ has an expectation by @thm:lotus. Absolute convergence also lets us sum the double series in any order (@prop:ser-rearrange-absolute). So
$$ \mathbb{E}[h(X) g(X)] = \sum_x h(x) \, p_X(x) \sum_y y \, \frac{p_{X,Y}(x, y)}{p_X(x)} = \sum_x \sum_y h(x) \, y \, p_{X,Y}(x, y) = \mathbb{E}[h(X) \, Y] , $$
where the last step is the law of the unconscious statistician for the pair $(X, Y)$ (Chapter 7).

The case with a density. The same computation runs with integrals in place of sums:
$$ \int |h(x)| \, f_X(x) \int |y| \, f_{Y \mid X}(y \mid x) \, dy \, dx \le c \int \!\! \int |y| \, f_{X,Y}(x, y) \, dy \, dx = c \, \mathbb{E}[|Y|] < \infty . $$
Take $h = 1$ here. The outer integral is finite, so the inner integral is finite for all $x$ with $f_X(x) > 0$, except for a set of $x$ over which $f_X$ has the integral 0. This set is the set where $g$ was put to 0, and $X$ lies in it with the probability 0. Now the iterated integrals of Chapter 7 may be taken in either order when the integral of the absolute value is finite, and
$$ \mathbb{E}[h(X) g(X)] = \int h(x) \, f_X(x) \int y \, \frac{f_{X,Y}(x, y)}{f_X(x)} \, dy \, dx = \int \!\! \int h(x) \, y \, f_{X,Y}(x, y) \, dy \, dx = \mathbb{E}[h(X) \, Y] . $$
:::

Written out for a discrete $X$, the tower rule is the law of total expectation,
$$ \mathbb{E}[Y] = \sum_x \mathbb{E}[Y \mid X = x] \, \mathbb{P}(X = x) , $$
and for a density it is $\mathbb{E}[Y] = \int \mathbb{E}[Y \mid X = x] \, f_X(x) \, dx$. It is the law of total probability of Chapter 2 for means: for $Y = \mathbf{1}_A$ it says $\mathbb{P}(A) = \sum_x \mathbb{P}(A \mid X = x) \, \mathbb{P}(X = x)$. @fig:ce-tower shows it for the die and the coins. The name comes from a stack of two expectations: the inner one averages over $Y$ inside each group, and the outer one averages the results over the groups.

Check the rule on the four tosses: $\mathbb{E}[X + 1] = 1 + 1 = 2 = \mathbb{E}[Y]$, and $\mathbb{E}\big[\frac{Y}{2}\big] = 1 = \mathbb{E}[X]$. And on the two buses: $\mathbb{E}[X + 1] = 2$, which is the mean of $Y$, the sum of two exponential times with the mean 1.

## Two more rules

::: proposition prop:ce-take-out (Taking out what is known)
Let $X$ and $Y$ be as in @thm:tower-rule, and let $h$ be a bounded function such that $h(X)$ is a random variable. Then $\mathbb{E}[h(X) \, Y \mid X] = h(X) \, \mathbb{E}[Y \mid X]$. In particular, $\mathbb{E}[h(X) \mid X] = h(X)$.
:::

::: proof
Given $X = x$, the factor $h(X)$ is the constant $h(x)$. In the discrete case, $\mathbb{E}[h(X) Y \mid X = x] = \sum_y h(x) \, y \, p_{Y \mid X}(y \mid x) = h(x) \, g(x)$. The case with a density is the same with an integral; for $\mathbb{E}[h(X) \mid X]$, use the variable $Y = 1$. Now put $X$ in place of $x$.
:::

The rule says that a function of $X$ acts like a constant inside $\mathbb{E}[\,\cdot \mid X]$. With it, the general form of the tower rule reads $\mathbb{E}\big[\mathbb{E}[h(X) Y \mid X]\big] = \mathbb{E}[h(X) Y]$, which is the first form for the variable $h(X) Y$.

::: proposition prop:independent-conditioning (Conditioning on an independent variable)
Let $X$ and $Y$ be independent, with $X$ discrete or with $(X, Y)$ having a joint density, and let $Y$ have an expectation. Then $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$, a constant.
:::

::: proof
By part 3 of @ex:ce-pmf-examples, or of @ex:ce-density-examples, the conditional law of $Y$ given $X = x$ is the law of $Y$ for each $x$ with $p_X(x) > 0$ or $f_X(x) > 0$. So $g(x) = \mathbb{E}[Y]$ for these $x$, and $\mathbb{E}[Y \mid X] = g(X) = \mathbb{E}[Y]$ with the probability 1.
:::

The converse fails: $\mathbb{E}[Y \mid X]$ can be constant when $X$ and $Y$ are dependent. Let $X$ be uniform on $\{-1, 0, 1\}$, and let $Y = 0$ when $X = 0$, and $Y = \pm 1$ with the probabilities $\frac12$ each when $X = \pm 1$. Then $\mathbb{E}[Y \mid X] = 0 = \mathbb{E}[Y]$, but $|Y| = |X|$, so $Y$ depends on $X$. @exr:ce-mean-independence places this property between independence and zero covariance.

## A worked example: a robot in a maze

A robot stands in a room with three doors, and each time it picks one of them at random. Door 1 leads out in 2 minutes. Door 2 leads back to the room after 3 minutes, and door 3 leads back after 5 minutes. The robot has no memory, so it may try a bad door again. Find the mean time $T$ until it is out.

Let $D$ be the first door that the robot picks. If $D = 1$, then $T = 2$. If $D = 2$, the robot is back in the room after 3 minutes and starts afresh, so $T$ has the law of $3 + T'$, where $T'$ has the law of $T$. In the same way, given $D = 3$, $T$ has the law of $5 + T'$. With $m = \mathbb{E}[T]$, the law of total expectation gives
$$ m = \frac13 \cdot 2 + \frac13 (3 + m) + \frac13 (5 + m) = \frac{10}{3} + \frac23 m , $$
so $m = 10$ minutes. As in Section 1, the equation needs $m < \infty$. The robot leaves after $k$ choices or more with the probability $(\frac23)^{k-1}$, and each choice takes at most 5 minutes, so $\mathbb{E}[T] \le 5 \sum_k (\frac23)^{k-1} = 15$ by @prop:tail-formula.

The answer makes sense: the robot makes on average 3 choices (a geometric number with the success probability $\frac13$), two of which fail with the mean cost 4, and the last costs 2. So $m = 2 \cdot 4 + 2 = 10$.

::: pitfall pit:ce-random-not-number (A random variable, not a number)
$\mathbb{E}[Y \mid X]$ is a random variable, and $\mathbb{E}[Y \mid X = x]$ is a number. To get the first from the second, compute the function $g(x)$ and then put $X$ in place of $x$. Do not put $x$ in place of $X$ inside $Y$ too early: in the four tosses, $\mathbb{E}[XY \mid X] = X \, \mathbb{E}[Y \mid X] = X(X + 1)$, not $\mathbb{E}[X] \, \mathbb{E}[Y \mid X]$.
:::

::: check chk:ce-tower
1. In the four tosses, compute $\mathbb{E}[XY]$ with @prop:ce-take-out and the tower rule.
2. A shop has $N$ customers in a day, with $\mathbb{E}[N] = 50$. Each spends on average 20 euros, whatever $N$ is. What is the mean of the total sales?
3. Show that $\mathbb{E}[Y - \mathbb{E}[Y \mid X]] = 0$.
:::
