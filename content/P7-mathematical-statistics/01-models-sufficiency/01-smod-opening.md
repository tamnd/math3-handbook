---
title: Ten counts and their sum
---

In ten seconds a detector counted
$$ 4, \ 2, \ 5, \ 3, \ 6, \ 1, \ 4, \ 3, \ 5, \ 3 $$ {#eq:smod-counts}
particles, together $36$. The usual model says that the counts $X_1, \ldots, X_{10}$ are independent, each with the Poisson law of mean $\lambda$. The rate $\lambda > 0$ is not known. We write $X = (X_1, \ldots, X_{10})$ and $S = X_1 + \cdots + X_{10}$.

Two people want to learn about $\lambda$. Anna has the ten counts. Ben has only the number $36$. Does Anna know more than Ben about the rate?

## The law of the counts given the sum

For whole numbers $x_1, \ldots, x_{10} \ge 0$ with the sum $s$ the model gives
$$ P_\lambda(X = x) = \prod_{i=1}^{10} e^{-\lambda} \frac{\lambda^{x_i}}{x_i!} = e^{-10\lambda} \, \frac{\lambda^s}{x_1! \cdots x_{10}!} . $$ {#eq:smod-poisson-joint}
The sum $S$ has the Poisson law of mean $10\lambda$, so $P_\lambda(S = s) = e^{-10\lambda} (10\lambda)^s / s!$. Divide the first number by the second. The factors $e^{-10\lambda}$ and $\lambda^s$ cancel:
$$ P_\lambda(X = x \mid S = s) = \frac{s!}{x_1! \cdots x_{10}!} \, 10^{-s} . $$ {#eq:smod-given-sum}
There is no $\lambda$ on the right side. The formula is the multinomial law: it is the law of the numbers of particles in ten boxes when $s$ particles fall into the boxes one by one, each into every box with the chance $\frac1{10}$.

::: example ex:smod-split (The chance of the ten counts)
For the counts in @eq:smod-counts and $s = 36$, @eq:smod-given-sum gives
$$ \frac{36!}{4! \, 2! \, 5! \, 3! \, 6! \, 1! \, 4! \, 3! \, 5! \, 3!} \cdot 10^{-36} = 1.44 \cdot 10^{-7} . $$
This number is the same for a weak source and for a strong one. It is small because there are many ways to split $36$ particles, and every single way has a small chance.
:::

## Ben makes his own counts

Ben can use @eq:smod-given-sum as a machine. He throws $36$ particles into ten boxes with a random number generator, and he gets ten new counts $X' = (X_1', \ldots, X_{10}')$. For every $\lambda$ and every $x$ with the sum $s$
$$ P_\lambda(X' = x) = P_\lambda(S = s) \, P_\lambda(X = x \mid S = s) = P_\lambda(X = x) . $$
So $X'$ has the same law as $X$, whatever $\lambda$ is. Ben does not know $\lambda$, and he does not need it. Each method that Anna uses on her counts to learn about $\lambda$ works for Ben on his new counts, with the same chances of success and of error. So Anna knows no more about $\lambda$ than Ben does.

This argument has a limit, and we shall meet it again. It holds inside the model. If Anna doubts that the counts are Poisson with one rate, her ten numbers help her and the number $36$ does not. For a source that gets weaker, the first counts tend to be larger than the last ones, and the sum does not show it. @sec:smod-computing turns this into a test of the model.

::: example ex:smod-tosses (Ten tosses)
A coin with an unknown chance $p$ of heads is tossed ten times, and there are $7$ heads. A sequence with $7$ heads has the chance $p^7 (1 - p)^3$, and there are $\binom{10}{7} = 120$ such sequences. So given the number of heads each of the $120$ orders has the chance $\frac{1}{120}$, for every $p$ with $0 < p < 1$. To make a new sequence, shuffle seven cards with an H and three cards with a T.
:::

## The questions of this chapter

1. For a sample from a density the event $S = s$ has the chance $0$. What does "the law of $X$ given $S$" mean for all parameter values at once? @sec:smod-sufficiency answers with one probability kernel, and gives a test that reads the density.
2. The pair $(S, X_1)$ has the property of Ben's number too. Which summary with this property is the shortest? This is the subject of @sec:smod-minimal.
3. In the Poisson model one number is enough for ten counts, and also for a thousand. Which families have this property? They are the exponential families of @sec:smod-exponential.
4. Can a function of the summary be useless, in the sense that its law does not depend on the parameter? @sec:smod-completeness and @sec:smod-basu show what follows if it cannot.

::: check chk:smod-opening
1. Find $P_\lambda(X_1 = 4, X_2 = 2 \mid X_1 + X_2 = 6)$ for two independent Poisson counts with the same mean.
2. Ben gets only the largest count, $6$. Explain with two counts with values in $\{0, 1\}$, each equal to $1$ with the chance $p$, why the largest count is not enough to make new counts.
3. The detector was moved after five seconds, so that the rate is $\lambda$ before and $\lambda'$ after. Which two numbers does Ben need now?
:::
