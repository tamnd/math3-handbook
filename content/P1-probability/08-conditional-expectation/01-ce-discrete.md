---
title: Conditioning on a discrete variable
---

Toss a fair coin four times. Let $X$ be the number of heads in the first two tosses and $Y$ the number of heads in all four. Before the game, $Y$ has the binomial probabilities $\frac{1}{16}, \frac{4}{16}, \frac{6}{16}, \frac{4}{16}, \frac{1}{16}$ on $0, 1, 2, 3, 4$. Now a friend watches the first two tosses and tells you that $X = 1$. What do you know about $Y$ now?

The value $Y = 0$ is now impossible, and so is $Y = 4$. One head is already in, and the last two tosses add 0, 1 or 2 heads with the probabilities $\frac14, \frac12, \frac14$. So given $X = 1$, the variable $Y$ takes the values 1, 2, 3 with the probabilities $\frac14, \frac12, \frac14$. We can read the same numbers from the joint probability mass function of Chapter 7. Of the 16 equally likely outcomes, 8 have $X = 1$. Among these 8, two have $Y = 1$, four have $Y = 2$ and two have $Y = 3$. Each probability is a conditional probability $\mathbb{P}(Y = y \mid X = 1)$ in the sense of @def:conditional-probability.

@fig:ce-table shows the computation on the whole table. The row $X = 1$ holds the probabilities $\frac{2}{16}, \frac{4}{16}, \frac{2}{16}$, and their sum is the marginal $p_X(1) = \frac{8}{16}$. Divide the row by its sum, and you get a new probability mass function on the values of $Y$.

::: figure fig:ce-table {fig=p1-conditional-table width=1}
A conditional probability mass function from a table. (a) The joint probability mass function of $X$ (heads in the first two of four tosses) and $Y$ (heads in all four), in units of $\frac{1}{16}$, with the marginals at the edges. (b) The row $X = 1$ divided by its sum $p_X(1) = \frac12$: the conditional probabilities $\frac14, \frac12, \frac14$, with the mean 2.
:::

## The definition

::: definition def:conditional-pmf (Conditional probability mass function)
Let $X$ and $Y$ be discrete random variables on one probability space, with the joint probability mass function $p_{X,Y}$, and let $x$ be a value with $p_X(x) > 0$. The **conditional probability mass function** of $Y$ given $X = x$ is the function
$$ p_{Y \mid X}(y \mid x) = \mathbb{P}(Y = y \mid X = x) = \frac{p_{X,Y}(x, y)}{p_X(x)} . $$
:::

We write $p_{Y \mid X}(\cdot \mid x)$ when we think of it as a function of $y$ for a fixed $x$. It is the probability mass function of $Y$ in the new world where we know that $X = x$.

::: proposition prop:ce-conditional-pmf (A conditional probability mass function is a probability mass function)
Let $p_X(x) > 0$. Then $p_{Y \mid X}(y \mid x) \ge 0$ for each $y$, and $\sum_y p_{Y \mid X}(y \mid x) = 1$, where the sum runs over the values of $Y$.
:::

::: proof
Each term is a quotient of a probability and a positive number, so it is nonnegative. The events $\{X = x, Y = y\}$ for the values $y$ of $Y$ are disjoint, and their union is $\{X = x\}$. By countable additivity, $\sum_y p_{X,Y}(x, y) = p_X(x)$; this is the formula for the marginal of @def:marginal. Divide by $p_X(x)$.
:::

The same proof shows more. By @thm:conditional-is-probability, $A \mapsto \mathbb{P}(A \mid X = x)$ is a probability measure, and $p_{Y \mid X}(\cdot \mid x)$ is the probability mass function of $Y$ under it. So every rule of Chapters 3 and 4 holds for the conditional distribution, with $\mathbb{P}(\cdot \mid X = x)$ in place of $\mathbb{P}$.

The definition gives three formulas that we use all the time. They are the rules of Chapter 2 for the partition of $\Omega$ into the events $\{X = x\}$. First, the multiplication rule:
$$ p_{X,Y}(x, y) = p_X(x) \, p_{Y \mid X}(y \mid x) . $$
Second, the law of total probability (@thm:total-probability):
$$ p_Y(y) = \sum_x p_{Y \mid X}(y \mid x) \, p_X(x) . $$
Third, Bayes's rule (@thm:bayes), which turns the conditional law of $Y$ given $X$ into the conditional law of $X$ given $Y$:
$$ p_{X \mid Y}(x \mid y) = \frac{p_{Y \mid X}(y \mid x) \, p_X(x)}{\sum_{x'} p_{Y \mid X}(y \mid x') \, p_X(x')} \quad \text{when } p_Y(y) > 0 . $$
In many models we know the conditional law and the law of $X$ first, and the joint law comes from the multiplication rule. In the game of the opening, the law of $N$ is uniform on $\{1, \dots, 6\}$, and given $N = n$ the number of heads $H$ is binomial with $n$ trials and the probability $\frac12$ (@def:binomial). So $p_{N,H}(n, h) = \frac16 \binom{n}{h} 2^{-n}$, and the law of total probability gives the formula for $\mathbb{P}(H = h)$ of the opening.

::: example ex:ce-pmf-examples (Conditional probability mass functions)
1. In the four tosses, the column $Y = 2$ of @fig:ce-table holds $\frac{1}{16}, \frac{4}{16}, \frac{1}{16}$ for $X = 0, 1, 2$, with the sum $\frac{6}{16}$. So given $Y = 2$, the variable $X$ takes the values 0, 1, 2 with the probabilities $\frac16, \frac23, \frac16$. Two heads in four tosses fall most often one in each half.
2. Roll two fair dice, and let $X$ be the first die and $S$ the sum. Given $S = 4$, the outcomes $(1, 3)$, $(2, 2)$ and $(3, 1)$ are left, each with the probability $\frac{1}{36}$. So $p_{X \mid S}(x \mid 4) = \frac13$ for $x = 1, 2, 3$, and 0 otherwise.
3. Let $X$ and $Y$ be independent (@def:independent-random-variables). Then $p_{X,Y}(x, y) = p_X(x) \, p_Y(y)$, so $p_{Y \mid X}(y \mid x) = p_Y(y)$: news about $X$ does not change the law of $Y$.
:::

Part 3 has a converse. If $p_{Y \mid X}(y \mid x) = p_Y(y)$ for all $y$ and all $x$ with $p_X(x) > 0$, then the multiplication rule gives $p_{X,Y}(x, y) = p_X(x) \, p_Y(y)$ for these $x$. For the other $x$ both sides are 0. So $X$ and $Y$ are independent exactly when no value of $X$ changes the conditional law of $Y$.

A non-example shows the limit of the definition. Let $X$ be the number of a fair die. Then $p_{Y \mid X}(\cdot \mid 7)$ has no meaning: the event $\{X = 7\}$ has the probability 0, and a quotient by 0 is not defined. For a discrete $X$ this costs nothing, because such values never occur. Section 2 shows that the problem is serious when $X$ has a density.

## The conditional expectation given a value

Once we have a conditional law, we can take its mean. In the four tosses, the conditional law of $Y$ given $X = 1$ has the mean $1 \cdot \frac14 + 2 \cdot \frac12 + 3 \cdot \frac14 = 2$. In the same way, the mean given $X = 0$ is 1 and the mean given $X = 2$ is 3.

::: definition def:conditional-expectation-value (Conditional expectation given a value)
Let $X$ and $Y$ be discrete, and let $p_X(x) > 0$. If $\sum_y |y| \, p_{Y \mid X}(y \mid x) < \infty$, the conditional expectation of $Y$ given $X = x$ is the number
$$ \mathbb{E}[Y \mid X = x] = \sum_y y \, p_{Y \mid X}(y \mid x) . $$
:::

It is the expectation of @def:expectation-discrete for the probability $\mathbb{P}(\cdot \mid X = x)$. So it is linear in $Y$, and the law of the unconscious statistician holds: $\mathbb{E}[h(Y) \mid X = x] = \sum_y h(y) \, p_{Y \mid X}(y \mid x)$ when this series converges absolutely. If $Y$ has an expectation, then each $\mathbb{E}[Y \mid X = x]$ exists, because $|y| \, p_{Y \mid X}(y \mid x) \le |y| \, p_Y(y) / p_X(x)$.

The important change of view is this. For each value $x$ with $p_X(x) > 0$ we get one number, so the result is a function of $x$:
$$ g(x) = \mathbb{E}[Y \mid X = x] . $$
Statisticians call $g$ the [regression function]{.idx} of $Y$ on $X$, after Francis Galton, who in 1886 drew the mean height of sons against the height of their fathers [@galton1886]. In the four tosses, $g(x) = x + 1$: you keep the heads you have seen, and you expect one more from the two tosses you have not seen. The function in the other direction is $\mathbb{E}[X \mid Y = y] = \frac{y}{2}$, which is no inverse of $g$. The two questions are different, as $\mathbb{P}(A \mid B)$ and $\mathbb{P}(B \mid A)$ were in Chapter 2.

::: example ex:ce-dice-max (The maximum of two dice given the first)
Roll two fair dice, let $X$ be the first and $M$ the larger of the two. Given $X = x$, the second die is below $x$ with the probability $\frac{x - 1}{6}$, and then $M = x$; it equals $x$ with the probability $\frac16$; and it is some $y > x$ with the probability $\frac16$ each. So
$$ \mathbb{E}[M \mid X = x] = x \cdot \frac{x}{6} + \sum_{y=x+1}^{6} \frac{y}{6} = \frac{x^2}{6} + \frac{42 - x(x + 1)}{12} = \frac{x^2 - x + 42}{12} . $$
This gives $\frac{42}{12} = 3.5$ for $x = 1$, as it must: then $M$ is the second die. For $x = 6$ it gives $6$.
:::

## A worked example: first-step analysis

Many expectations are easier to find by conditioning on the first step of a random experiment. Toss a fair coin until the first head, and let $T$ be the number of tosses. Let $X$ be the result of the first toss. Given $X = \text{head}$, $T = 1$. Given $X = \text{tail}$, the game starts again after one lost toss, so $T$ has the law of $1 + T'$, where $T'$ is a fresh copy of $T$. With $m = \mathbb{E}[T]$ this gives
$$ \mathbb{E}[T \mid X = \text{head}] = 1, \qquad \mathbb{E}[T \mid X = \text{tail}] = 1 + m . $$
Section 3 proves that $\mathbb{E}[T]$ is the mean of these two numbers with the weights $\mathbb{P}(X = \text{head}) = \mathbb{P}(X = \text{tail}) = \frac12$. So $m = \frac12 \cdot 1 + \frac12 (1 + m)$, and $m = 2$. We knew this from Chapter 4. The method needs no series, and it works where series are hard, as in @exr:ce-two-heads. One condition is hidden in it: the equation $m = 1 + \frac{m}{2}$ gives $m$ only when $m < \infty$. Here $T$ has the tail $\mathbb{P}(T > n) = 2^{-n}$, so $m$ is finite by @prop:tail-formula.

::: pitfall pit:ce-row-not-column (Divide by the right margin)
To condition on $X = x$, divide the row of $x$ by the row sum $p_X(x)$, not by $p_Y(y)$ and not by the sum of the whole table. A quick test: the numbers that you get must add up to 1 along the row. And $p_{Y \mid X}(y \mid x)$ is a function of $y$ for each fixed $x$; as a function of $x$ for a fixed $y$ it has no reason to add up to 1.
:::

::: check chk:ce-discrete
1. In the four tosses of this section, find the conditional law of $Y$ given $X = 0$ and of $X$ given $Y = 3$.
2. Two dice show $X$ and $X'$, and $S = X + X'$. Find $p_{X \mid S}(\cdot \mid 7)$ and $\mathbb{E}[X \mid S = 7]$.
3. Is $\sum_x p_{Y \mid X}(y \mid x)$ equal to 1? Test it on @fig:ce-table.
:::
