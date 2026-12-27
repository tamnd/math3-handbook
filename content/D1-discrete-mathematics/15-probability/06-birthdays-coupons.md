---
title: Trials, birthdays and coupons
---

This section applies the tools of the chapter to four classic experiments. Independent trials give the binomial and the geometric distributions. The birthday problem and the coupon collector are two questions about random draws with repetition, and both have answers that surprise most people.

## The binomial distribution

Take $n$ independent trials, each with the success probability $q$, in the product space of Section 3. Let $X$ be the number of successes.

::: proposition prop:dp-binomial (The binomial distribution)
For $k = 0, 1, \dots, n$,
$$ \mathbb{P}(X = k) = \binom{n}{k} q^k (1 - q)^{n - k} . $$
The mean of $X$ is $nq$ and its variance is $nq(1 - q)$.
:::

::: proof
An outcome is a word of length $n$ over $\{0, 1\}$, and a word with $k$ ones has the weight $q^k (1 - q)^{n - k}$. By @thm:count-subsets there are $\binom{n}{k}$ such words. The mean and the variance are from @ex:dp-variance-trials.
:::

::: lean prop:dp-binomial
:::

The probabilities add up to $(q + (1 - q))^n = 1$ by the binomial theorem. This distribution is the binomial distribution $\operatorname{Bin}(n, q)$, and @fig:binomial-bars draws it for $n = 10$.

::: figure fig:binomial-bars {fig=d1-binomial-bars width=1.0}
The binomial distributions for $n = 10$ and the success probabilities $q = 0.2$, $0.5$ and $0.8$. Each bar is $\mathbb{P}(X = k)$. The peak lies near the mean $nq$, marked by a triangle. The case $q = 0.8$ is the case $q = 0.2$ in a mirror, since successes and failures swap.
:::

## Waiting for a success

Now let $W$ be the number of the trial with the first success, in a long run of trials. The first success comes after trial $k$ exactly when the first $k$ trials fail, so
$$ \mathbb{P}(W > k) = (1 - q)^k \qquad \text{and} \qquad \mathbb{P}(W = k) = (1 - q)^{k - 1} q . $$ {#eq:dp-geometric}
This is the geometric distribution. In a space of $n$ trials, $W$ is defined only when some trial succeeds. So we look at $W_n = \min(W, n + 1)$, which is $n + 1$ when all $n$ trials fail. A sum of indicators gives its mean.

::: proposition prop:dp-tail-sum (Means from tails)
A random variable $Y$ with values in $\{0, 1, \dots, m\}$ has $\mathbb{E}[Y] = \sum_{k=0}^{m-1} \mathbb{P}(Y > k)$. In particular
$$ \mathbb{E}[W_n] = \sum_{k=0}^{n} (1 - q)^k = \frac{1 - (1 - q)^{n+1}}{q} . $$
:::

::: proof
At each outcome, $Y = \sum_{k=0}^{m-1} \chi_{\{Y > k\}}$, since exactly $Y$ of the indicators are 1: those with $k < Y$. Take the expectation by linearity. For $W_n$, with $m = n + 1$, the event $\{W_n > k\}$ is "the first $k$ trials fail" for $k \le n$, and the geometric sum gives the closed form.
:::

::: lean prop:dp-tail-sum
:::

As $n$ grows, $\mathbb{E}[W_n]$ increases to $1/q$. So in the long run you wait $1/q$ trials for a success with the probability $q$: 6 rolls of a die for a 6, on average. A space with infinitely many outcomes holds the whole sequence of trials and gives $\mathbb{E}[W] = 1/q$ exactly. P1 builds such spaces, and we use the value $1/q$ below.

## The birthday problem

How many people must be in a room before two of them probably share a birthday? Assume $N$ equally likely birthdays, $N = 365$, and independent people. The $n$ birthdays form a word of length $n$ over $N$ letters, all words with the same weight $N^{-n}$.

::: proposition prop:birthday (The birthday problem)
The probability that $n$ people have $n$ different birthdays is
$$ q_n = \frac{N (N - 1) \cdots (N - n + 1)}{N^n} = \prod_{i=0}^{n-1} \Bigl(1 - \frac{i}{N}\Bigr) \le \exp\Bigl(-\frac{n(n - 1)}{2N}\Bigr) . $$ {#eq:dp-birthday}
The expected number of pairs of people with the same birthday is $\binom{n}{2} / N$.
:::

::: proof
The words with $n$ different letters are the injections from $n$ people into $N$ days, and there are $N^{\underline{n}}$ of them by @thm:count-injections. Divide by $N^n$. For the bound, use $1 - x \le e^{-x}$ for each factor, and $0 + 1 + \dots + (n - 1) = n(n - 1)/2$. For the pairs, let $A_{ij}$ be the event that persons $i$ and $j$ share a birthday. Its probability is $1/N$, and @eq:dp-count-mean adds up $\binom{n}{2}$ such terms.
:::

::: lean prop:birthday
:::

For $N = 365$ the probability $1 - q_n$ of a shared birthday passes $1/2$ at $n = 23$, where it is about $0.507$. With 23 people there are $\binom{23}{2} = 253$ pairs, and each pair matches with the probability $1/365$, so $0.69$ pairs match on average. @fig:birthday-curve shows the whole curve, which rises fast: for 50 people a shared birthday is almost sure. The bound shows the reason. A collision becomes likely once $n^2$ is comparable with $N$, so after about $\sqrt{N}$ draws, not $N$.

::: figure fig:birthday-curve {fig=d1-birthday-curve width=0.9}
The probability $1 - q_n$ that $n$ people include two with the same birthday, for $N = 365$. The dashed curve, the lower bound $1 - \exp(-n(n-1)/730)$ from @eq:dp-birthday, lies almost on it. The dots are estimates from @alg:simulate-finite with $T = 20\,000$ runs. The probability passes $1/2$ at $n = 23$.
:::

The simulation draws birthdays until one repeats:

```go file=examples/D1/simulate/simulate.go region=birthday
seen := make([]bool, days)
for i := 0; i < n; i++ {
    d := r.IntN(days) // the birthday of person i
    if seen[d] {
        return true
    }
    seen[d] = true
}
return false
```

## The coupon collector

Each box of a cereal holds one of $n$ kinds of coupons, each kind with the probability $1/n$, independently. How many boxes must you buy, on average, to collect all $n$ kinds? Let $T$ be this number of boxes. We write $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$ for the $n$-th harmonic number.

::: proposition prop:coupon-collector (The coupon collector) {lean="none: Lean adds only the means of the n waiting times, since the space of infinite runs of boxes and the random variable T are not built"}
The expected number of boxes is $\mathbb{E}[T] = n H_n$.
:::

::: proof
Split the boxes into stages. Stage $i$, for $i = 0, 1, \dots, n - 1$, starts when you hold $i$ kinds and ends with the box that brings a new kind. Let $T_i$ be the number of boxes in stage $i$, so $T = T_0 + T_1 + \dots + T_{n-1}$. In stage $i$ each box brings a new kind with the probability $(n - i)/n$, independently of the earlier boxes. So $T_i$ is a waiting time for a success with this probability, and its mean is $n/(n - i)$. By linearity,
$$ \mathbb{E}[T] = \sum_{i=0}^{n-1} \frac{n}{n - i} = n \Bigl(\frac{1}{n} + \frac{1}{n - 1} + \dots + \frac{1}{1}\Bigr) = n H_n . $$
:::

The last stages are the slow ones: the last kind by itself takes $n$ boxes on average. Chapter 16 shows that $H_n$ lies between $\ln n$ and $\ln n + 1$, so $\mathbb{E}[T]$ is close to $n \ln n$. For $n = 50$ kinds, $\mathbb{E}[T] = 50 H_{50} \approx 225$. @fig:coupon-collector compares the formula with a simulation.

::: figure fig:coupon-collector {fig=d1-coupon-collector width=0.9}
(a) The expected number of boxes $n H_n$ for $n$ kinds of coupons (solid), the curve $n \ln n$ (dashed), and simulated means of 2000 runs (dots). (b) For $n = 10$, the means $10/(10 - i)$ of the ten stages, which add up to $10 H_{10} \approx 29.3$; the last stage is the longest.
:::

The simulation counts draws until every kind has appeared:

```go file=examples/D1/simulate/simulate.go region=coupons
have := make([]bool, n)
kinds, draws := 0, 0
for kinds < n {
    c := r.IntN(n) // the kind of the next coupon
    draws++
    if !have[c] {
        have[c] = true
        kinds++
    }
}
return draws
```

::: check chk:dp-trials
1. A fair coin is tossed 6 times. Find the probability of exactly 3 heads, and of at least one head.
2. How many people do you need before the expected number of pairs with the same birthday is at least 1?
3. Find $\mathbb{E}[T]$ for the coupon collector with $n = 4$.
:::
