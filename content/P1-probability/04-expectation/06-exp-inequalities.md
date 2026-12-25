---
title: The inequalities of Markov and Chebyshev
---

In a town, the mean monthly income is 2000 euros. What fraction of the people can earn 20000 euros or more? If more than one person in ten did, the income of those people would bring the mean above $\frac{1}{10} \cdot 20000 = 2000$ euros, since nobody earns less than 0. So at most one person in ten earns that much. We knew only the mean, and we got a bound for a probability. This section turns the argument into two inequalities.

## Markov's inequality

::: theorem thm:markov-inequality (Markov's inequality)
Let $X \ge 0$ be a random variable, and let $a > 0$. Then
$$ \mathbb{P}(X \ge a) \le \frac{\mathbb{E}[X]}{a} . $$
:::

::: proof
Let $A = \{X \ge a\}$. At each outcome, $a \mathbf{1}_A \le X$: on $A$ the left side is $a \le X$, and off $A$ it is $0 \le X$. By monotonicity and linearity (@thm:linearity-expectation), $a \, \mathbb{P}(A) = \mathbb{E}[a \mathbf{1}_A] \le \mathbb{E}[X]$. Divide by $a$. If $\mathbb{E}[X] = \infty$, the claim holds anyway.
:::

::: lean thm:markov-inequality
:::

For a density $f$ the proof reads as follows. In $\mathbb{E}[X] = \int_0^\infty x f(x) \, dx$, the part over $[0, a)$ is at least 0. The part over $[a, \infty)$ is at least $a \int_a^\infty f(x) \, dx = a \, \mathbb{P}(X \ge a)$. @fig:exp-markov-bound compares the bound with the true tail.

::: figure fig:exp-markov-bound {fig=p1-markov-bound width=1}
Markov's inequality for the exponential law with the mean 1. (a) The density, with the tail $\mathbb{P}(X \ge a)$ shaded for $a = 2$. (b) The exact tail $\mathbb{P}(X \ge a) = e^{-a}$ (colour) and the bound $\frac{1}{a}$ (grey). The bound is above the tail for each $a > 0$, and it is useless for $a \le 1$.
:::

The bound is the best one that uses only the mean. Let $X$ be $a$ with the probability $p$ and 0 otherwise. Then $\mathbb{E}[X] = ap$, and $\mathbb{P}(X \ge a) = p = \mathbb{E}[X]/a$: equality. The inequality needs $X \ge 0$. A variable with both signs and the mean 0, such as $\pm 1$ with equal probabilities, has $\mathbb{P}(X \ge 1) = \frac12$, and $\mathbb{E}[X]/1 = 0$.

## Chebyshev's inequality

Markov's inequality applied to $(X - \mu)^2$ bounds the chance of a large deviation from the mean by the variance.

::: theorem thm:chebyshev-inequality (Chebyshev's inequality)
Let $X$ be a random variable with $\mathbb{E}[X^2] < \infty$, with the mean $\mu$ and the standard deviation $\sigma$. For each $t > 0$,
$$ \mathbb{P}(|X - \mu| \ge t) \le \frac{\operatorname{Var}(X)}{t^2} . $$
With $t = k\sigma$ for $k > 0$ and $\sigma > 0$, this reads $\mathbb{P}(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$.
:::

::: proof
The events $\{|X - \mu| \ge t\}$ and $\{(X - \mu)^2 \ge t^2\}$ are equal. Apply @thm:markov-inequality to the variable $(X - \mu)^2 \ge 0$ and the number $t^2$:
$$ \mathbb{P}\big((X - \mu)^2 \ge t^2\big) \le \frac{\mathbb{E}[(X - \mu)^2]}{t^2} = \frac{\operatorname{Var}(X)}{t^2} . $$
:::

::: lean thm:chebyshev-inequality
:::

So a variable lies within 2 standard deviations of its mean with the probability at least $\frac34$, and within 3 with the probability at least $\frac89$. These bounds hold for each law with a variance. For a given law the true probabilities are often much larger, as @fig:exp-chebyshev-bound shows.

::: figure fig:exp-chebyshev-bound {fig=p1-chebyshev-bound width=1}
Chebyshev's inequality for the standard normal law. (a) The two tails beyond $\pm k\sigma$, shaded for $k = 1.5$. (b) The probability $\mathbb{P}(|X - \mu| \ge k\sigma)$ for the normal law (colour), for the uniform law (dashed) and the bound $\frac{1}{k^2}$ (grey). The bound lies above both, and it is far from them.
:::

The bound $\frac{1}{k^2}$ cannot be improved for all laws at once. For $k \ge 1$, let $X$ be $-k$ and $k$, each with the probability $\frac{1}{2k^2}$, and 0 otherwise. Then $\mu = 0$, $\operatorname{Var}(X) = k^2 \cdot \frac{1}{k^2} = 1$, and $\mathbb{P}(|X| \ge k) = \frac{1}{k^2}$.

## Uses

::: example ex:exp-chebyshev-worked (A worked example: a waiting time)
A waiting time $X$ is exponential with the mean 10 minutes. Bound $\mathbb{P}(X \ge 30)$ with each inequality, and compare with the true value.

Markov: $\mathbb{P}(X \ge 30) \le \frac{10}{30} = \frac13$. Chebyshev: the variance is $10^2 = 100$ (@ex:exp-variance-examples), and $X \ge 30$ implies $|X - 10| \ge 20$, so $\mathbb{P}(X \ge 30) \le \frac{100}{400} = \frac14$. The true value is $e^{-3} \approx 0.050$. Both bounds are true and both are weak. They use only one or two numbers of the law, and they hold for all laws with these numbers.
:::

The next result uses Chebyshev's inequality to prove a fact that we used informally: a variable without spread is a constant.

::: proposition prop:exp-variance-zero (Zero variance)
Let $\mathbb{E}[X^2] < \infty$. Then $\operatorname{Var}(X) = 0$ exactly when $\mathbb{P}(X = \mu) = 1$, where $\mu = \mathbb{E}[X]$.
:::

::: proof
If $\mathbb{P}(X = \mu) = 1$, then $(X - \mu)^2$ is 0 with the probability 1, and its mean is 0. Conversely, let $\operatorname{Var}(X) = 0$. By @thm:chebyshev-inequality, $\mathbb{P}(|X - \mu| \ge \frac1n) \le 0$ for each $n \ge 1$. The events $\{|X - \mu| \ge \frac1n\}$ increase with $n$, and their union is $\{X \ne \mu\}$. By the continuity of probability (@thm:continuity-of-probability), $\mathbb{P}(X \ne \mu) = \lim_n 0 = 0$.
:::

::: lean prop:exp-variance-zero
:::

In Chapter 10, Chebyshev's inequality applied to the mean of $n$ independent trials proves the weak law of large numbers. The mean of the trials is close to the expectation with a probability close to 1.

::: pitfall pit:exp-bounds-above-one (A bound above 1 says nothing)
For $k \le 1$, the bound $\frac{1}{k^2}$ is at least 1, and it says nothing. In the same way, Markov's bound says nothing for $a \le \mathbb{E}[X]$. Also check the condition $X \ge 0$ before you use Markov's inequality, and the condition $\mathbb{E}[X^2] < \infty$ before you use Chebyshev's inequality.
:::

::: check chk:exp-inequalities
1. The time $T$ that a student needs to finish an exam has mean 60 minutes. Bound the probability that a student needs 2 hours or more.
2. A variable has the mean 50 and the standard deviation 5. Give a lower bound for $\mathbb{P}(40 < X < 60)$.
3. Why does Markov's inequality fail for a variable that takes negative values? Give an example.
:::
