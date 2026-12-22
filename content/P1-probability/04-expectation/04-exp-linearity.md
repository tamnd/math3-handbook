---
title: Linearity and the expectation of a function
---

At a party, $n$ guests leave their hats at the door. At the end, the hats come back in a random order: each of the $n!$ orders is equally likely. How many guests get their own hat back, on average? The distribution of this number is not simple: the probability that nobody gets the own hat involves the derangements of D1. But the mean is 1, for each $n$, and the proof takes two lines. It uses the most useful rule of this chapter: the expectation of a sum is the sum of the expectations.

## Linearity and monotonicity

::: theorem thm:linearity-expectation (Linearity and monotonicity)
Let $X$ and $Y$ be integrable random variables on one probability space, and let $a, b \in \mathbb{R}$. Then $aX + bY$ is integrable, and
$$ \mathbb{E}[aX + bY] = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] . $$
If $X \le Y$ at each outcome, then $\mathbb{E}[X] \le \mathbb{E}[Y]$.
:::

::: proof
The proof has three steps. The first is complete here. The second uses part 1 of @thm:exp-general-agrees, which is proved in N6.

Step 1: finitely many values. Let $X$ have the values $s \in S$ and $Y$ the values $t \in T$, with $S$ and $T$ finite. The events $A_{st} = \{X = s, Y = t\}$ are disjoint, and their union is $\Omega$. So $\mathbb{P}(X = s) = \sum_{t} \mathbb{P}(A_{st})$ and $\mathbb{E}[X] = \sum_{s, t} s \, \mathbb{P}(A_{st})$, and in the same way $\mathbb{E}[Y] = \sum_{s, t} t \, \mathbb{P}(A_{st})$. The variable $Z = aX + bY$ has the value $z$ on the union of the events $A_{st}$ with $as + bt = z$. Hence
$$ \mathbb{E}[Z] = \sum_{z} z \sum_{as + bt = z} \mathbb{P}(A_{st}) = \sum_{s, t} (as + bt) \, \mathbb{P}(A_{st}) = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] . $$

Step 2: $X, Y \ge 0$ and $a, b \ge 0$. Put $X_n = \psi_n(X)$ and $Y_n = \psi_n(Y)$. The variables $a X_n + b Y_n$ have finitely many values, they are at least 0, and they increase to $aX + bY$. By part 1 of @thm:exp-general-agrees and by Step 1,
$$ \mathbb{E}[aX + bY] = \lim_n \mathbb{E}[a X_n + b Y_n] = \lim_n \big(a \, \mathbb{E}[X_n] + b \, \mathbb{E}[Y_n]\big) = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] , $$
also when some of the values are $\infty$. In particular, $0 \le X \le Y$ gives $\mathbb{E}[Y] = \mathbb{E}[X] + \mathbb{E}[Y - X] \ge \mathbb{E}[X]$.

Step 3: the general case. From $|aX + bY| \le |a| \, |X| + |b| \, |Y|$ and Step 2, $\mathbb{E}[|aX + bY|] \le |a| \, \mathbb{E}[|X|] + |b| \, \mathbb{E}[|Y|] < \infty$, so $aX + bY$ is integrable. For $a = -1$: $(-X)^+ = X^-$ and $(-X)^- = X^+$, so $\mathbb{E}[-X] = -\mathbb{E}[X]$. For $a > 0$: $(aX)^\pm = a X^\pm$, so $\mathbb{E}[aX] = a \, \mathbb{E}[X]$ by Step 2. For the sum, write $Z = X + Y$. Then $Z^+ - Z^- = X^+ - X^- + Y^+ - Y^-$, so
$$ Z^+ + X^- + Y^- = Z^- + X^+ + Y^+ . $$
Both sides are sums of nonnegative integrable variables. Step 2 gives $\mathbb{E}[Z^+] + \mathbb{E}[X^-] + \mathbb{E}[Y^-] = \mathbb{E}[Z^-] + \mathbb{E}[X^+] + \mathbb{E}[Y^+]$, and all these numbers are finite. Rearrange: $\mathbb{E}[Z] = \mathbb{E}[X] + \mathbb{E}[Y]$. Last, if $X \le Y$, then $Y - X \ge 0$, so $\mathbb{E}[Y] - \mathbb{E}[X] = \mathbb{E}[Y - X] \ge 0$.
:::

::: lean thm:linearity-expectation
:::

By induction, $\mathbb{E}[X_1 + \cdots + X_n] = \mathbb{E}[X_1] + \cdots + \mathbb{E}[X_n]$ for integrable $X_1, \ldots, X_n$. Also $\mathbb{E}[X + c] = \mathbb{E}[X] + c$ for a constant $c$, and $|\mathbb{E}[X]| \le \mathbb{E}[|X|]$, from $-|X| \le X \le |X|$. No independence is needed: the variables can depend on each other in any manner.

::: example ex:exp-hats (A worked example: the hats)
Let $I_k$ be the indicator of the event "guest $k$ gets the own hat". Each hat is equally likely to go to each guest, so $\mathbb{E}[I_k] = \mathbb{P}(I_k = 1) = \frac1n$. The number of guests with their own hats is $N = I_1 + \cdots + I_n$. By linearity,
$$ \mathbb{E}[N] = \sum_{k=1}^{n} \mathbb{E}[I_k] = n \cdot \frac1n = 1 . $$
The events are not independent: if $n - 1$ guests have their own hats, the last guest has the own hat too. Linearity does not care.
:::

In the same way, the number of heads in $n$ tosses of a coin with the head probability $p$ is a sum of $n$ indicators, each with the mean $p$. So its mean is $np$. Chapter 5 gets this result from the binomial probabilities with more work.

## The expectation of a function of X

Let $X$ be a fair die. What is $\mathbb{E}[X^2]$? The variable $Y = X^2$ has the values 1, 4, 9, 16, 25, 36, each with the probability $\frac16$, so $\mathbb{E}[Y] = \frac{91}{6}$. We did not need the distribution of $Y$: we could weight the values $x^2$ by the probabilities $p_X(x)$ of $X$. When $g$ is not one to one, several values of $X$ give one value of $g(X)$, and their probabilities add up, as in @fig:exp-lotus. Statisticians used this rule long before anyone proved it, and so it has the name "law of the unconscious statistician".

::: figure fig:exp-lotus {fig=p1-lotus width=1}
The law of the unconscious statistician for $X$ uniform on $\{-2, -1, 0, 1, 2\}$ and $g(x) = x^2$. (a) The probability mass function of $X$, with arrows to the values of $g$. (b) The probability mass function of $Y = X^2$: the bars at 1 and 4 collect two bars each. Both ways give $\mathbb{E}[X^2] = 2$.
:::

::: theorem thm:lotus (Law of the unconscious statistician)
Let $X$ be a random variable and $g : \mathbb{R} \to \mathbb{R}$ a function such that $g(X)$ is a random variable.

1. If $X$ is discrete with the values $x \in S$, then $g(X)$ is integrable exactly when $\sum_{x \in S} |g(x)| \, p_X(x) < \infty$, and then
$$ \mathbb{E}[g(X)] = \sum_{x \in S} g(x) \, p_X(x) . $$
2. If $X$ has the density $f_X$ and $g$ is piecewise continuous, then $g(X)$ is integrable exactly when $\int_{-\infty}^{\infty} |g(x)| f_X(x) \, dx < \infty$, and then
$$ \mathbb{E}[g(X)] = \int_{-\infty}^{\infty} g(x) \, f_X(x) \, dx . $$
:::

::: proof
Part 1. The variable $Y = g(X)$ is discrete, with the values $y \in g(S)$. The event $\{Y = y\}$ is the disjoint union of the events $\{X = x\}$ with $g(x) = y$, so $p_Y(y) = \sum_{x : g(x) = y} p_X(x)$. A sum of nonnegative terms can be grouped in any manner, so
$$ \sum_{y} |y| \, p_Y(y) = \sum_{y} \sum_{x : g(x) = y} |g(x)| \, p_X(x) = \sum_{x \in S} |g(x)| \, p_X(x) . $$
This proves the condition. When the sums are finite, group the terms with $g(x) > 0$ and the terms with $g(x) < 0$ in the same way, and subtract.

Part 2. The general proof is in N6. We prove the case where $g$ is differentiable on an open interval $J$ that contains the values of $X$, with $g' > 0$ and $g'$ continuous. Then $g$ is strictly increasing, and by @thm:density-transform the variable $Y = g(X)$ has the density $f_Y(y) = f_X(h(y)) \, h'(y)$ on $g(J)$, where $h$ is the inverse of $g$. The substitution $y = g(x)$, $x = h(y)$ gives
$$ \int_{g(J)} |y| \, f_Y(y) \, dy = \int_{g(J)} |y| \, f_X(h(y)) \, h'(y) \, dy = \int_J |g(x)| \, f_X(x) \, dx , $$
and the same without the absolute values.
:::

::: lean thm:lotus
:::

::: example ex:exp-lotus-examples (Expectations of functions)
1. For $X$ uniform on $[0, 1]$: $\mathbb{E}[X^2] = \int_0^1 x^2 \, dx = \frac13$, and $\mathbb{E}[X^2]$ is not $\mathbb{E}[X]^2 = \frac14$.
2. For $X$ exponential with the rate $\lambda$ and $t < \lambda$: $\mathbb{E}[e^{tX}] = \int_0^\infty e^{tx} \lambda e^{-\lambda x} \, dx = \frac{\lambda}{\lambda - t}$. For $t \ge \lambda$ the integral diverges, and $e^{tX}$ is not integrable.
3. For the first head $N$ with a fair coin: $\mathbb{E}[2^{-N}] = \sum_n 2^{-n} 2^{-n} = \frac13$.
:::

A non-example: the expectation is not multiplicative. Let $X$ be $1$ or $-1$, each with the probability $\frac12$, and let $Y = X$. Then $\mathbb{E}[X] \, \mathbb{E}[Y] = 0$, but $XY = X^2 = 1$, so $\mathbb{E}[XY] = 1$. Chapter 7 shows that $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ holds for independent variables.

::: pitfall pit:exp-g-of-mean (The mean of g(X) is not g of the mean)
In general $\mathbb{E}[g(X)] \ne g(\mathbb{E}[X])$. The uniform law gives $\mathbb{E}[X^2] = \frac13$ and $\mathbb{E}[X]^2 = \frac14$. A car that drives half of the way at 30 km/h and half at 90 km/h does not have the mean speed 60 km/h. The time is the mean of $1/v$, not $1/$ the mean of $v$. Equality holds for $g(x) = ax + b$, by linearity. For a convex $g$, @sec:exp-jensen says which side is larger.
:::

::: check chk:exp-linearity
1. Find the mean of the sum of two fair dice in two ways: from the 36 outcomes, and by linearity.
2. Ten fair dice are rolled. Find the expected number of sixes.
3. Let $X$ be uniform on $\{1, 2, 3\}$. Find $\mathbb{E}[1/X]$ and compare it with $1/\mathbb{E}[X]$.
:::
