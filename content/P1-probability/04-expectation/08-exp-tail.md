---
title: The tail formula
---

Let $N$ be the number of tosses until the first head of a fair coin. In @sec:exp-discrete we found $\mathbb{E}[N] = 2$ with a Cauchy product. Here is a shorter way. Write $N$ as a sum of indicators: $N = \sum_{n \ge 1} \mathbf{1}_{\{N \ge n\}}$, since exactly the indicators with $n = 1, \ldots, N$ are 1. The first $n - 1$ tosses are tails with the probability $2^{-(n-1)}$, so
$$ \mathbb{E}[N] = \sum_{n=1}^{\infty} \mathbb{P}(N \ge n) = 1 + \tfrac12 + \tfrac14 + \cdots = 2 . $$
The step from the sum of indicators to the sum of probabilities is linearity for infinitely many terms, and it needs a proof. This section gives one, and it gives the same formula for variables with a density.

## The formula

::: proposition prop:tail-formula (The tail formula)
1. Let $N$ be a random variable with values in $\{0, 1, 2, \ldots\}$. Then, in $[0, \infty]$,
$$ \mathbb{E}[N] = \sum_{n=1}^{\infty} \mathbb{P}(N \ge n) . $$
2. Let $X \ge 0$ have a piecewise continuous density $f$ and the distribution function $F$. Then, in $[0, \infty]$,
$$ \mathbb{E}[X] = \int_0^\infty \big(1 - F(x)\big) \, dx = \int_0^\infty \mathbb{P}(X > x) \, dx . $$
:::

::: proof
Part 1. Let $p(k) = \mathbb{P}(N = k)$. Then $\mathbb{P}(N \ge n) = \sum_{k \ge n} p(k)$, by countable additivity. All the terms $p(k)$ with $1 \le n \le k$ are nonnegative, and a sum of nonnegative terms can be grouped in any manner. Group first by $n$ and then by $k$:
$$ \sum_{n=1}^{\infty} \sum_{k=n}^{\infty} p(k) = \sum_{k=1}^{\infty} \sum_{n=1}^{k} p(k) = \sum_{k=1}^{\infty} k \, p(k) = \mathbb{E}[N] . $$

Part 2. The distribution function $F$ is continuous, and $F' = f$ at each point where $f$ is continuous (N1, Chapter 11). On each piece where $f$ is continuous, the derivative of $-x(1 - F(x))$ is $x f(x) - (1 - F(x))$. Integrate over the pieces of $[0, M]$. The boundary terms of neighbouring pieces cancel, since $F$ is continuous, and we get
$$ \int_0^M x f(x) \, dx = \int_0^M \big(1 - F(x)\big) \, dx - M \big(1 - F(M)\big) . $$
If $\mathbb{E}[X] < \infty$, then $M (1 - F(M)) = \int_M^\infty M f(x) \, dx \le \int_M^\infty x f(x) \, dx$, which tends to 0 as $M \to \infty$. So the two integrals over $[0, M]$ have the same limit. If $\mathbb{E}[X] = \infty$, then $\int_0^M (1 - F) \ge \int_0^M x f(x) \, dx \to \infty$, and both sides are $\infty$.
:::

::: lean prop:tail-formula
:::

The formula holds for each random variable $X \ge 0$, as $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > x) \, dx$; the general proof is in N6. @fig:exp-tail-formula shows the meaning. The area between the graph of $F$ and the line $y = 1$ is the mean. In the discrete case, cut this area into columns of the width 1: the column over $[n - 1, n)$ has the height $\mathbb{P}(N \ge n)$. Cut it into rows instead: the row at the jump of $F$ at $k$ has the height $p(k)$ and the length $k$. The two ways to add up the area are the two sides of the proof of part 1.

::: figure fig:exp-tail-formula {fig=p1-tail-formula width=1}
The mean as the area above the distribution function and below 1. (a) The first head with a fair coin: the shaded area is $\sum_n \mathbb{P}(N \ge n) = 2$, cut into columns. (b) The exponential law with the rate 1: the area between $F(x) = 1 - e^{-x}$ and 1 is $\int_0^\infty e^{-x} \, dx = 1$.
:::

## Examples

::: example ex:exp-tail-examples (Means from tails)
1. The first head with the head probability $q$: $\mathbb{P}(N \ge n) = (1 - q)^{n - 1}$, so $\mathbb{E}[N] = \sum_{n \ge 1} (1 - q)^{n-1} = \frac1q$, by the geometric series. This is the result of @sec:exp-discrete without the Cauchy product.
2. Exponential with the rate $\lambda$: $\mathbb{P}(X > x) = e^{-\lambda x}$, so $\mathbb{E}[X] = \int_0^\infty e^{-\lambda x} \, dx = \frac1\lambda$, without integration by parts.
3. The larger $M$ of two dice: $\mathbb{P}(M \ge n) = 1 - \frac{(n-1)^2}{36}$ for $n = 1, \ldots, 6$, so $\mathbb{E}[M] = 6 - \frac{0 + 1 + 4 + 9 + 16 + 25}{36} = \frac{161}{36}$, as in @ex:exp-two-dice.
:::

For a variable with both signs, apply the formula to $X^+$ and $X^-$. This gives $\mathbb{E}[X] = \int_0^\infty (1 - F(x)) \, dx - \int_{-\infty}^0 F(x) \, dx$ when both integrals are finite: the area above $F$ on the right, minus the area below $F$ on the left.

## The St Petersburg game

A casino offers a game. A fair coin is tossed until the first head. If the head comes at toss $N$, you win $Y = 2^N$ euros. What price is fair (@fig:exp-st-petersburg)? Daniel Bernoulli published the problem in 1738, in the papers of the academy of St Petersburg [@bernoulli1738]. The payoff $2^n$ has the probability $2^{-n}$, so each toss adds 1 euro to the mean:
$$ \mathbb{E}[Y] = \sum_{n=1}^{\infty} 2^n \cdot 2^{-n} = 1 + 1 + 1 + \cdots = \infty . $$
In the language of tails: for $2^{k-1} < y \le 2^k$, the event $Y \ge y$ is the event $N \ge k$, with the probability $2^{1-k}$. So $\frac1y < \mathbb{P}(Y \ge y) \le \frac2y$, and the area under the tail diverges like the integral of $\frac1y$.

::: figure fig:exp-st-petersburg {fig=p1-st-petersburg width=1}
The St Petersburg game. (a) The probabilities $2^{-n}$ of the payoffs $2^n$ (bars) and the contributions $2^n \cdot 2^{-n} = 1$ of these payoffs to the mean (dots): the partial sums of the mean grow without bound. (b) The mean payoff of the first $n$ games in one simulated run (colour), against $\log_2 n$ (grey). The mean grows with $n$ and jumps at each rare large payoff.
:::

So no finite price is fair in the sense of the opening of this chapter. But few people would pay even 20 euros to play. Bernoulli's answer was to value money by its logarithm, not by its amount: the mean of $\log_2 Y = N$ is 2, a modest number. A second answer looks at the bank. A casino with $2^{30}$ euros, about a billion, cannot pay more. The payoff $\min(2^N, 2^{30})$ has the mean $\sum_{n=1}^{30} 1 + 2^{30} \cdot 2^{-30} = 31$ euros. A third answer, from William Feller in 1945 [@feller1945], asks what price for $n$ games is fair in the long run. It is about $\log_2 n$ euros for each game, as @exr:exp-st-petersburg shows. @fig:exp-st-petersburg (b) compares the mean payoff with $\log_2 n$.

::: pitfall pit:exp-tail-index (Where the tail sum starts)
The sum in part 1 starts at $n = 1$, with $\mathbb{P}(N \ge 1)$. A sum that starts at $n = 0$ adds $\mathbb{P}(N \ge 0) = 1$, and it gives $\mathbb{E}[N] + 1$. An equivalent form is $\mathbb{E}[N] = \sum_{n \ge 0} \mathbb{P}(N > n)$. Also, part 1 is for values in $\{0, 1, 2, \ldots\}$: for other values use part 2 or the general form.
:::

::: check chk:exp-tail
1. Use the tail formula to find the mean of a fair die.
2. Let $X \ge 0$ have $\mathbb{P}(X > x) = (1 + x)^{-2}$ for $x \ge 0$. Find $\mathbb{E}[X]$. Does the same formula with the exponent 1 give a finite mean?
3. In the St Petersburg game with a casino that can pay at most $2^{20}$ euros, find the mean payoff.
:::
