---
title: Discrete random variables
---

The number of heads in three tosses takes four values, and four numbers describe its distribution. The toss $T$ of the first head takes infinitely many values $1, 2, 3, \ldots$, but they can be listed, and the list of the probabilities $(1 - p)^{n-1} p$ describes the distribution of $T$. In both cases each probability $\mathbb{P}(X \in B)$ is a sum over the values in $B$. This section makes the idea precise.

## Probability mass functions

::: definition def:rv-discrete (Discrete random variable)
A random variable $X$ is a **discrete random variable** when there is a countable set $S \subseteq \mathbb{R}$ with $\mathbb{P}(X \in S) = 1$.
:::

::: lean def:rv-discrete
:::

The set $S$ may be finite or countably infinite. A countable set is a Borel set, since it is a countable union of points and each point $\{x\} = [x, x]$ is a closed interval. So $\mathbb{P}(X \in S)$ has a meaning.

::: definition def:pmf (Probability mass function)
The **probability mass function** (pmf) of a random variable $X$ is the function $p_X : \mathbb{R} \to [0, 1]$ with $p_X(x) = \mathbb{P}(X = x)$.
:::

::: lean def:pmf
:::

By part 4 of @thm:cdf-properties, $p_X(x)$ is the jump of $F_X$ at $x$. The next result says that for a discrete random variable the pmf determines all the probabilities.

::: proposition prop:pmf-sums-to-one (A pmf sums to one)
Let $X$ be a discrete random variable with $\mathbb{P}(X \in S) = 1$ for the countable set $S$. Then $p_X(x) = 0$ for $x \notin S$,
$$ \sum_{x \in S} p_X(x) = 1, \qquad \text{and} \qquad \mathbb{P}(X \in B) = \sum_{x \in B \cap S} p_X(x) \quad \text{for each Borel set } B . $$
Conversely, let $S$ be a countable set and $p : S \to [0, 1]$ a function with $\sum_{x \in S} p(x) = 1$. Then there is a discrete random variable $X$ with $p_X(x) = p(x)$ for each $x \in S$.
:::

::: proof
For $x \notin S$, the event $\{X = x\}$ lies inside $\{X \notin S\}$, which has the probability 0. So $p_X(x) = 0$.

Let $B$ be a Borel set. The set $B \cap S$ is countable, and the event $\{X \in B \cap S\}$ is the disjoint union of the events $\{X = x\}$ for $x \in B \cap S$. Countable additivity gives $\mathbb{P}(X \in B \cap S) = \sum_{x \in B \cap S} p_X(x)$. The terms are nonnegative, so the sum does not depend on the order of the terms (N1, Chapter 4). Also $\mathbb{P}(X \in B \setminus S) \le \mathbb{P}(X \notin S) = 0$, so $\mathbb{P}(X \in B) = \mathbb{P}(X \in B \cap S)$. With $B = \mathbb{R}$ we get $\sum_{x \in S} p_X(x) = \mathbb{P}(X \in S) = 1$.

For the converse, @def:discrete-probability-space of Chapter 1 gives a probability space $(S, \mathcal{P}(S), \mathbb{P})$ with $\mathbb{P}(\{x\}) = p(x)$. On it, let $X(\omega) = \omega$. Every function on a countable space with all subsets as events is a random variable, $\mathbb{P}(X \in S) = 1$, and $\mathbb{P}(X = x) = \mathbb{P}(\{x\}) = p(x)$.
:::

::: lean prop:pmf-sums-to-one
:::

The distribution function of a discrete random variable is a sum of jumps:
$$ F_X(x) = \sum_{s \in S, \, s \le x} p_X(s) . $$
When the values can be listed in increasing order, as for the dice, $F_X$ is a staircase, as in @fig:rv-cdf-discrete.

## Examples

Most of the discrete distributions of this course come from coins and dice. Chapter 5 studies them in detail. Here are four, which we name now and meet again often.

::: example ex:rv-pmf-examples (Four discrete distributions)
1. A single toss with the chance $p$ of a head, with $X = 1$ for a head and $X = 0$ for a tail: $p_X(1) = p$ and $p_X(0) = 1 - p$. This is the Bernoulli distribution with the parameter $p$.
2. The number $X$ of heads in $n$ independent tosses, each with the chance $p$ of a head. Each sequence with $k$ heads has the probability $p^k (1 - p)^{n-k}$, and there are $\binom{n}{k}$ such sequences, so
$$ p_X(k) = \binom{n}{k} p^k (1 - p)^{n-k}, \qquad k = 0, 1, \ldots, n . $$
The binomial theorem gives $\sum_k p_X(k) = (p + (1 - p))^n = 1$. This is the binomial distribution. @fig:rv-pmf-bars (a) shows it for $n = 4$ and $p = \frac12$.
3. The toss $T$ of the first head, with $p_T(n) = (1 - p)^{n-1} p$ for $n \ge 1$. The geometric series gives $\sum_{n \ge 1} (1 - p)^{n-1} p = \frac{p}{1 - (1 - p)} = 1$. This is the geometric distribution. @fig:rv-pmf-bars (b) shows it for $p = \frac12$.
4. For $\lambda > 0$, the function $p(k) = e^{-\lambda} \frac{\lambda^k}{k!}$ on $\{0, 1, 2, \ldots\}$ is a pmf, because $\sum_k \frac{\lambda^k}{k!} = e^{\lambda}$. This is the Poisson distribution. It counts rare events, such as typing errors on a page, and Chapter 5 explains why.
:::

::: figure fig:rv-pmf-bars {fig=p1-pmf-bars width=1.0}
Two probability mass functions as bars. (a) The number of heads in four tosses of a fair coin, with $p(k) = \binom{4}{k} / 16$. (b) The toss of the first head with a fair coin, with $p(n) = 2^{-n}$: infinitely many bars, each half the one before, with the total height 1.
:::

A discrete random variable may have a dense set of values. List the rational numbers of $[0, 1]$ as $q_1, q_2, q_3, \ldots$ and let $X$ take the value $q_n$ with the probability $2^{-n}$. Then $X$ is discrete, and its distribution function jumps at every rational number of $[0, 1]$. So $F_X$ is constant on no subinterval of $[0, 1]$, however short. So "discrete" means a countable set of values, not values that are far apart.

The uniform point of $[0, 1]$ is not discrete. Each value has the probability 0, so for any countable set $S$, countable additivity gives $\mathbb{P}(X \in S) = \sum_{x \in S} 0 = 0$, not 1. The traffic light wait $W$ of @sec:rv-distribution-functions is not discrete either: it has the value 0 with the probability $\frac13$, and the rest of its probability is spread over $(0, 2]$ with no further jumps.

::: example ex:rv-two-dice-pmf (A worked example: functions of dice)
Roll two dice. Find the pmf of the difference $D = \lvert X_1 - X_2 \rvert$, and the probability that $D$ is at least 3.

The value $D = 0$ comes from the six pairs $(k, k)$. For $d = 1, \ldots, 5$, the pairs with $X_1 - X_2 = d$ are $(d + 1, 1), \ldots, (6, 6 - d)$, which makes $6 - d$ pairs, and the pairs with $X_2 - X_1 = d$ give $6 - d$ more. So
$$ p_D(0) = \frac{6}{36}, \qquad p_D(d) = \frac{2(6 - d)}{36} \quad (d = 1, \ldots, 5) . $$
The sum is $\frac{6 + 10 + 8 + 6 + 4 + 2}{36} = 1$. By @prop:pmf-sums-to-one, $\mathbb{P}(D \ge 3) = p_D(3) + p_D(4) + p_D(5) = \frac{6 + 4 + 2}{36} = \frac13$.
:::

::: pitfall pit:rv-pmf-cdf (A pmf is not a distribution function)
The pmf $p_X(x) = \mathbb{P}(X = x)$ and the distribution function $F_X(x) = \mathbb{P}(X \le x)$ are different functions. The pmf of a die is $\frac16$ at each of 1 to 6, and $F_X(3) = \frac12$, not $\frac16$. Also, a pmf is zero at all points but countably many. For a random variable that is not discrete, such as the uniform point, the pmf is zero everywhere and tells you nothing.
:::

::: check chk:rv-discrete
1. Find the constant $c$ for which $p(k) = c \cdot 3^{-k}$, $k = 0, 1, 2, \ldots$, is a pmf, and find $\mathbb{P}(X \ge 2)$ for a random variable with this pmf.
2. For the number $X$ of heads in four tosses of a fair coin, find $\mathbb{P}(X \text{ is even})$.
3. Is the random variable $\max(X, \frac12)$ discrete when $X$ is uniform in $[0, 1]$? Is $\lfloor 10 X \rfloor$?
:::
