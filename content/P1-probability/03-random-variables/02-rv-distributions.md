---
title: Distributions
---

Go back to the sum $S$ of two dice. For each set $B$ of numbers we can ask for $\mathbb{P}(S \in B)$. The answer depends only on the eleven numbers $\mathbb{P}(S = k)$ for $k = 2, \ldots, 12$. @fig:rv-pushforward shows how they come about: each of the 36 outcomes carries the mass $\frac{1}{36}$, and $S$ moves this mass to the point $S(\omega)$ of the line. The six outcomes with the sum 7 put the mass $\frac{6}{36}$ on the point 7.

::: figure fig:rv-pushforward {fig=p1-distribution-pushforward width=1.0}
The distribution of the sum $S$ of two dice. (a) The 36 outcomes, each with the probability $\frac{1}{36}$; the six outcomes with the sum 7 are in the accent. (b) The sum moves the mass of each outcome to the point $S(\omega)$, so the point $k$ gets the mass $\frac{6 - \lvert k - 7 \rvert}{36}$.
:::

After this move, the outcomes are no longer needed. To find $\mathbb{P}(4.5 < S \le 7)$ we add the masses of the points 5, 6 and 7 and get $\frac{4 + 5 + 6}{36} = \frac{15}{36}$. We never look at the grid again. This new probability on the line is the distribution of $S$.

## The distribution of a random variable

::: definition def:distribution (Distribution)
Let $X$ be a random variable on $(\Omega, \mathcal{F}, \mathbb{P})$. The **distribution** of $X$, also called its **law**, is the function $\mu_X$ on the Borel sets given by
$$ \mu_X(B) = \mathbb{P}(X \in B) = \mathbb{P}\big(X^{-1}(B)\big), \qquad B \in \mathcal{B}(\mathbb{R}) . $$
When $\mu_X = \mu$, we say that $X$ has the distribution $\mu$ and write $X \sim \mu$.
:::

::: lean def:distribution
:::

The values $\mu_X(B)$ exist because $X$ is measurable: each $X^{-1}(B)$ is an event. This is the second reason for the definition of @sec:rv-random-variables.

::: proposition prop:rv-distribution-is-probability (A distribution is a probability on the line)
The distribution $\mu_X$ of a random variable $X$ is a probability measure on $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$.
:::

::: proof
Each value $\mu_X(B)$ is a probability, so it lies in $[0, 1]$. Next, $\mu_X(\mathbb{R}) = \mathbb{P}(X^{-1}(\mathbb{R})) = \mathbb{P}(\Omega) = 1$. Let $B_1, B_2, \ldots$ be pairwise disjoint Borel sets. Their preimages are pairwise disjoint too: an outcome $\omega$ in $X^{-1}(B_j) \cap X^{-1}(B_k)$ would have $X(\omega)$ in $B_j \cap B_k = \varnothing$. The preimage of a union is the union of the preimages. So countable additivity of $\mathbb{P}$ gives
$$ \mu_X\Big(\bigcup_n B_n\Big) = \mathbb{P}\Big(\bigcup_n X^{-1}(B_n)\Big) = \sum_n \mathbb{P}\big(X^{-1}(B_n)\big) = \sum_n \mu_X(B_n) . $$
These are the two axioms of @def:probability-space.
:::

::: lean prop:rv-distribution-is-probability
:::

So a random variable carries the probability space $(\Omega, \mathcal{F}, \mathbb{P})$ to a new probability space $(\mathbb{R}, \mathcal{B}(\mathbb{R}), \mu_X)$. Every question about $X$ by itself is a question about $\mu_X$. Questions about two random variables at the same time, such as "is $X < Y$?", need more: Chapter 7 studies them.

::: example ex:rv-distributions (Distributions)
1. Let $X$ be the number of heads in three tosses of a fair coin. Its distribution puts the masses $\frac18$, $\frac38$, $\frac38$ and $\frac18$ on the points 0, 1, 2 and 3, and $\mu_X(B)$ is the sum of the masses of the points of $B$. For example $\mu_X([1.5, 10]) = \frac38 + \frac18 = \frac12$.
2. Let $\omega$ be uniform in $[0, 1]$ and $X(\omega) = \omega$. Then $\mu_X([c, d]) = d - c$ for $0 \le c \le d \le 1$, so $\mu_X$ is the uniform probability on $[0, 1]$, now seen as a probability on $\mathbb{R}$ that gives $\mathbb{R} \setminus [0, 1]$ the probability 0.
3. With the same $\omega$, let $Y(\omega) = 1 - \omega$. For $0 \le c \le d \le 1$, the event $\{c \le Y \le d\}$ is $\{1 - d \le \omega \le 1 - c\}$, of length $d - c$. So $Y$ has the same distribution as $X$, although $Y(\omega) \ne X(\omega)$ for each $\omega \ne \frac12$.
:::

Example 3 shows an important point. Two random variables with the same distribution are called identically distributed. They need not be equal, and they may even be never equal. The numbers $X$ of heads and $Y$ of tails in three tosses have the same distribution, but $X + Y = 3$ is odd, so $\mathbb{P}(X = Y) = 0$.

## Every distribution comes from a random variable

Conversely, start with a probability measure $\mu$ on $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$. Is there a random variable with the distribution $\mu$? Yes, and the construction is short.

::: proposition prop:rv-canonical (The canonical random variable)
Let $\mu$ be a probability measure on $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$. On the probability space $(\mathbb{R}, \mathcal{B}(\mathbb{R}), \mu)$, the identity function $X(\omega) = \omega$ is a random variable with $X \sim \mu$.
:::

::: proof
For each Borel set $B$, the preimage $X^{-1}(B) = B$ is in $\mathcal{B}(\mathbb{R})$, so $X$ is measurable, and $\mu_X(B) = \mu(X^{-1}(B)) = \mu(B)$.
:::

::: lean prop:rv-canonical
:::

This is why a probability book can say "let $X$ be a random variable with the distribution $\mu$" without naming a probability space: one always exists. In @sec:rv-quantiles we build another one, on the uniform space $[0, 1]$, which a computer can use.

::: example ex:rv-first-head (A worked example: the first head)
A coin shows a head with the probability $p \in (0, 1)$ at each toss, and the tosses are independent, in the model of infinite coin tossing of @thm:cp-coin-tossing. Let $T$ be the number of the toss with the first head. The first head comes at toss $n$ when the first $n - 1$ tosses are tails and toss $n$ is a head, so $\mathbb{P}(T = n) = (1 - p)^{n-1} p$ for $n = 1, 2, \ldots$. The event "no head ever" has the probability 0, as in Chapter 1. On that event we set $T = 0$, so that $T$ has a real value everywhere. Each set $\{T = n\}$ is an event, and $\{T \le x\}$ is a countable union of such sets, so $T$ is a random variable. For each Borel set $B$, countable additivity gives
$$ \mu_T(B) = \sum_{n \in B, \, n \ge 1} (1 - p)^{n-1} p . $$
For example, with $B = [5, \infty)$ we get $\mu_T(B) = \sum_{n \ge 5} (1 - p)^{n-1} p = (1 - p)^4$, the probability that the first four tosses are tails. For a fair coin this is $\frac{1}{16}$.
:::

The two distributions $\mu_X$ and $\mu_Y$ do not tell us how $X$ and $Y$ depend on each other. The simplest case is no dependence at all. We say that random variables $X_1, \ldots, X_n$ on one probability space are independent when the events $\{X_1 \le x_1\}, \ldots, \{X_n \le x_n\}$ are mutually independent for all real numbers $x_1, \ldots, x_n$. The numbers shown by $n$ dice, or the results of $n$ tosses in the model of @thm:cp-coin-tossing, are independent in this sense. Chapter 7 studies the definition, and shows that the events $\{X_i \in B_i\}$ for Borel sets $B_i$ are then mutually independent too. In this chapter we use only the definition, in some examples and exercises.

::: pitfall pit:rv-distribution-not-variable (The distribution does not fix the variable)
The distribution of $X$ says how likely each set of values is. It says nothing about which outcome gives which value. So from "$X$ and $Y$ have the same distribution" you cannot conclude $X = Y$, or $X + Y = 2X$, or that $X$ and $Y$ are related at all. For the heads and tails of three tosses, $X + Y = 3$, while $2X$ takes the values 0, 2, 4 and 6.
:::

::: check chk:rv-distributions
1. Let $S$ be the sum of two dice. Find $\mu_S(\{2, 3, 12\})$ and $\mu_S([0, 4.5])$.
2. Let $\omega$ be uniform in $[0, 1]$ and $X(\omega) = 2\omega$. Find $\mu_X([0.5, 1])$ and $\mu_X([1, 5])$. Is $\mu_X$ the uniform probability on $[0, 2]$?
3. Give two random variables on the sample space of one die roll that have the same distribution but are different functions.
:::
