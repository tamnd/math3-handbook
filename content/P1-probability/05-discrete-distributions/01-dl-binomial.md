---
title: Bernoulli and binomial
---

A quiz has 10 questions, each with four answers, and exactly one answer is right. A student who knows nothing picks an answer at random for each question. The pass mark is 5. What is the chance that the student passes? Each question is a trial with two results, right or wrong, and the chance of a right answer is $\frac14$ each time, whatever happened at the other questions. The number of right answers is a sum of 10 such trials. This section gives its distribution.

## One trial

The simplest random variable takes two values. We call the value 1 a success and the value 0 a failure, whatever the experiment is.

::: definition def:bernoulli (Bernoulli distribution)
Let $0 \le p \le 1$. A random variable $X$ has the **Bernoulli distribution** with the parameter $p$ if $\mathbb{P}(X = 1) = p$ and $\mathbb{P}(X = 0) = 1 - p$. We write $X \sim \operatorname{Ber}(p)$.
:::

::: lean def:bernoulli
:::

The indicator $\mathbf{1}_A$ of an event $A$ with $\mathbb{P}(A) = p$ has the law $\operatorname{Ber}(p)$, and each Bernoulli variable is the indicator of the event $\{X = 1\}$. Chapter 4 computed $\mathbb{E}[\mathbf{1}_A] = p$ and $\operatorname{Var}(\mathbf{1}_A) = p(1 - p)$ (@ex:exp-variance-examples). Examples are a toss of a coin with the head probability $p$, a newborn that is a girl, and a lamp that fails in its first year. Each one is a Bernoulli trial once we say which result is the success.

## Many trials

Now repeat the trial $n$ times, independently. Chapter 2 built a probability space for this: in the model of @thm:cp-coin-tossing the events $H_1, H_2, \ldots$ "success at trial $i$" are mutually independent, each with the probability $p$. Let $X$ be the number of successes among the first $n$ trials.

::: definition def:binomial (Binomial distribution)
Let $n \ge 1$ be an integer and $0 \le p \le 1$. A random variable $X$ has the **binomial distribution** with the parameters $n$ and $p$ if
$$ \mathbb{P}(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \qquad k = 0, 1, \ldots, n . $$
We write $X \sim \operatorname{Bin}(n, p)$.
:::

::: lean def:binomial
:::

The number of successes in $n$ independent trials, each with the success probability $p$, has this law. A run of trials with exactly $k$ successes is a word of $n$ letters with $k$ ones. Each such word has the probability $p^k (1 - p)^{n-k}$, by independence, and there are $\binom{n}{k}$ such words, one for each choice of the places of the successes. The binomial theorem shows that the probabilities add up to $(p + 1 - p)^n = 1$, so the definition gives a probability mass function. The law $\operatorname{Bin}(1, p)$ is $\operatorname{Ber}(p)$.

::: example ex:dl-quiz (A worked example: the quiz)
Let $X \sim \operatorname{Bin}(10, \frac14)$ be the number of right answers of the student who guesses. Then
$$ \mathbb{P}(X = 2) = \binom{10}{2} \Big(\frac14\Big)^2 \Big(\frac34\Big)^8 = 45 \cdot \frac{3^8}{4^{10}} \approx 0.282 . $$
The chance to pass is $\mathbb{P}(X \ge 5) = \sum_{k=5}^{10} \binom{10}{k} 4^{-k} (\frac34)^{10-k} \approx 0.078$. So a student who guesses passes about one time in thirteen. The most likely score is 2, and the mean score is $10 \cdot \frac14 = 2.5$, by @thm:binomial-mean-variance below.
:::

A non-example: draw 10 cards from a deck of 52, one after another and without putting them back, and count the hearts. Each card is a heart with the probability $\frac14$, but the draws are not independent: after three hearts, the next card is a heart with the probability $\frac{10}{49}$, not $\frac{13}{49}$. So the count of hearts is not binomial. Its law is hypergeometric, and @sec:dl-hypergeometric shows that it is close to $\operatorname{Bin}(10, \frac14)$ when the deck is large.

## Mean and variance

The binomial count is a sum of $n$ indicators, one for each trial. Linearity gives the mean at once, $np$, as Chapter 4 showed. Here we compute the mean and the variance from the probabilities. The method uses one identity of binomial coefficients, and it works for other laws too.

::: theorem thm:binomial-mean-variance (Mean and variance of the binomial law)
If $X \sim \operatorname{Bin}(n, p)$, then $\mathbb{E}[X] = np$ and $\operatorname{Var}(X) = np(1 - p)$.
:::

::: proof
For $1 \le k \le n$ we have $k \binom{n}{k} = n \binom{n-1}{k-1}$, since both sides count the ways to choose a team of $k$ from $n$ people and a captain in the team. So, with $j = k - 1$,
$$ \mathbb{E}[X] = \sum_{k=1}^{n} n \binom{n-1}{k-1} p^k (1-p)^{n-k} = np \sum_{j=0}^{n-1} \binom{n-1}{j} p^j (1-p)^{n-1-j} = np , $$
because the last sum is the total of the $\operatorname{Bin}(n - 1, p)$ probabilities. In the same way $k(k-1) \binom{n}{k} = n(n-1) \binom{n-2}{k-2}$ for $2 \le k \le n$, and the same steps give $\mathbb{E}[X(X-1)] = n(n-1) p^2$. (For $n = 1$ both sides are 0.) So, by @prop:variance-formula,
$$ \operatorname{Var}(X) = \mathbb{E}[X(X - 1)] + \mathbb{E}[X] - \mathbb{E}[X]^2 = n(n-1)p^2 + np - n^2 p^2 = np(1 - p) . $$
:::

::: lean thm:binomial-mean-variance
:::

The standard deviation $\sqrt{np(1-p)}$ grows like $\sqrt{n}$, while the mean grows like $n$. So the fraction $X/n$ of successes has the mean $p$ and the standard deviation $\sqrt{p(1-p)/n}$, which tends to 0. This is the first sign of the law of large numbers of Chapter 10.

## The shape

@fig:dl-binomial-shapes shows binomial probability mass functions. For $p = \frac12$ the bars are symmetric about $\frac{n}{2}$, since $\binom{n}{k} = \binom{n}{n-k}$. For small $p$ the mass sits near 0 and the right side is long. As $n$ grows the bars spread out like $\sqrt{n}$ and take the shape of a bell. Chapter 11 explains the bell.

::: figure fig:dl-binomial-shapes {fig=p1-binomial-shapes width=1}
Binomial probability mass functions. (a) $n = 10$ with $p = 0.1$, $0.5$ and $0.8$: the mass moves to the right as $p$ grows, and the mode is $\lfloor (n+1)p \rfloor$. (b) $p = 0.3$ with $n = 10$, $30$ and $100$, as dots joined by lines: the probabilities spread out and take the shape of a bell around $np$.
:::

::: proposition prop:dl-binomial-mode (The binomial probabilities rise, then fall)
Let $X \sim \operatorname{Bin}(n, p)$ with $0 < p < 1$, and let $b(k) = \mathbb{P}(X = k)$. Then $b(k + 1) > b(k)$ when $k < (n + 1)p - 1$, and $b(k+1) < b(k)$ when $k > (n + 1)p - 1$. So $b$ is largest at $k = \lfloor (n + 1) p \rfloor$, and also at $(n+1)p - 1$ when $(n+1)p$ is an integer.
:::

::: proof
For $0 \le k < n$,
$$ \frac{b(k + 1)}{b(k)} = \frac{\binom{n}{k+1}}{\binom{n}{k}} \cdot \frac{p}{1 - p} = \frac{(n - k) \, p}{(k + 1)(1 - p)} . $$
This ratio is larger than 1 exactly when $(n - k) p > (k + 1)(1 - p)$, that is, when $k < (n+1)p - 1$. So the values rise while $k < (n+1)p - 1$ and fall after. The largest value is at the first $k$ with $k \ge (n+1)p - 1$, which is $\lceil (n+1)p - 1 \rceil$. This equals $\lfloor (n+1)p \rfloor$ when $(n+1)p$ is not an integer. When it is an integer, the ratio at $k = (n+1)p - 1$ is 1, and both $k$ and $k + 1$ give the largest value.
:::

::: lean prop:dl-binomial-mode
:::

For the quiz, $(n + 1)p = \frac{11}{4}$, so the mode is 2, as @ex:dl-quiz found.

::: pitfall pit:dl-binomial-conditions (Check the two conditions)
A count is binomial only if the trials are independent and the success probability is the same at each trial. The number of rainy days in a week fails the first condition, because rain tends to last. The number of heads in tosses of 10 different coins fails the second, if the coins have different biases. The mean of a sum of indicators is still the sum of the means, by linearity, but the probabilities and the variance change.
:::

::: check chk:dl-binomial
1. A fair die is rolled 6 times. Find the probability of exactly two sixes, and the mean number of sixes.
2. Which is more likely: at least one six in 4 rolls of a die, or at least one double six in 24 rolls of two dice?
3. Let $X \sim \operatorname{Bin}(n, p)$. Show that $n - X \sim \operatorname{Bin}(n, 1 - p)$.
:::
