---
title: Rare events in time
---

Calls come to a help desk at random moments, about 3 per minute. Nobody decides when the calls come, and each caller acts independently of the others. How many calls come in two minutes, and how long do we wait for the next call? This section builds a model of such random moments from the binomial law, and then returns to the horse kicks.

## A model with small time slots

Cut the time axis into slots of length $1/n$, where $n$ is large. In each slot, an event (a call) comes with the probability $\lambda / n$, independently of the other slots. We ignore the chance of two events in one slot, which is small when $n$ is large. So the events of the slots are infinite coin tossing with $\mathbb{P}(\text{head}) = \lambda / n$, as in @thm:cp-coin-tossing, and the number $\lambda$ is the mean number of events per unit of time.

Let $N_n(t)$ be the number of events in the first $\lfloor nt \rfloor$ slots, that is, up to the time $t$. Let $T_n$ be the time of the first event: $T_n = j / n$ when the first event is in slot $j$.

::: proposition prop:dl-slots-limit (Counts and waits in the slot model)
Let $\lambda > 0$ and $t > 0$.

1. $N_n(t) \sim \operatorname{Bin}(\lfloor nt \rfloor, \lambda / n)$, and $\mathbb{P}(N_n(t) = k) \to e^{-\lambda t} (\lambda t)^k / k!$ for each $k$, as $n \to \infty$.
2. $n T_n \sim \operatorname{Geom}(\lambda / n)$, and $\mathbb{P}(T_n > t) \to e^{-\lambda t}$ as $n \to \infty$.
3. The counts of events in disjoint intervals of time are independent.
:::

::: proof
1. The count is the number of heads in $\lfloor nt \rfloor$ independent trials, each with the probability $\lambda / n$. Since $nt - 1 < \lfloor nt \rfloor \le nt$, the product $\lfloor nt \rfloor \cdot \lambda / n$ tends to $\lambda t$. Now apply @thm:poisson-limit along the numbers $m = \lfloor nt \rfloor$.
2. The slot of the first event is the number of the trial with the first head, which is $\operatorname{Geom}(\lambda / n)$. By @eq:dl-geometric-tail, $\mathbb{P}(T_n > t) = \mathbb{P}(n T_n > \lfloor nt \rfloor) = (1 - \lambda / n)^{\lfloor nt \rfloor}$. As in the proof of @thm:poisson-limit, $\lfloor nt \rfloor \log(1 - \lambda / n) \to -\lambda t$, so this tends to $e^{-\lambda t}$.
3. Disjoint intervals of time contain disjoint sets of slots, up to the slots at their ends. Events defined by disjoint blocks of independent trials are independent, by @exr:cp-blocks.
:::

::: lean prop:dl-slots-limit
:::

So in the limit the number of events in an interval of length $t$ is $\operatorname{Poisson}(\lambda t)$, the counts in disjoint intervals are independent, and the wait for the first event has the tail $e^{-\lambda t}$. This limit is the Poisson process. Chapter 6 takes the limit of the wait and finds the exponential distribution, the continuous partner of the geometric law (@prop:exponential-geometric-limit). The memoryless property of the geometric law survives the limit.

For the help desk, $\lambda = 3$ per minute. The number of calls in two minutes is $\operatorname{Poisson}(6)$, with the mean 6. The chance of no call for 20 seconds is $e^{-3/3} = e^{-1} \approx 0.37$. In the slot model with $n = 10$ slots per minute this chance is $(1 - 0.3)^{3} \approx 0.343$, and with $n = 100$ it is $0.97^{33} \approx 0.366$.

## The horse kicks

Return to the data of Bortkiewicz from the start of the chapter [@bortkiewicz1898]. An army corps had thousands of soldiers, and each one had a small chance of a fatal kick in a year. If the soldiers were roughly independent, the number of deaths in a corps-year should be close to Poisson. The table gives the counts of the 200 corps-years.

| deaths $k$ | 0 | 1 | 2 | 3 | 4 | total |
|---|---|---|---|---|---|---|
| corps-years | 109 | 65 | 22 | 3 | 1 | 200 |

To fit a Poisson law, we take its parameter equal to the sample mean, because $\mathbb{E}[X] = \lambda$ (@thm:poisson-mean-variance). The program below computes the number of observations, the sample mean and the sample variance of a table of counts.

```go file=examples/P1/horsekick/horsekick.go region=fit
s, s2 := 0.0, 0.0
for k, c := range counts {
    n += c
    s += float64(k * c)      // the total number of events
    s2 += float64(k * k * c) // the sum of the squares
}
mean = s / float64(n)
variance = s2/float64(n) - mean*mean
```

The total number of deaths is $65 + 2 \cdot 22 + 3 \cdot 3 + 4 \cdot 1 = 122$, so the mean is $122 / 200 = 0.61$. The sum of the squares is $65 + 4 \cdot 22 + 9 \cdot 3 + 16 \cdot 1 = 196$, so the sample variance is $196 / 200 - 0.61^2 = 0.6079$. The mean and the variance are nearly equal, as the Poisson law requires.

Next we compute the counts that $\operatorname{Poisson}(0.61)$ predicts among 200 corps-years. The last cell collects all values from $m - 1$ upward, so that the predicted counts add up to 200.

```go file=examples/P1/horsekick/horsekick.go region=expected
rest := float64(n)
for k := 0; k < m-1; k++ {
    e[k] = float64(n) * Poisson(lambda, k) // n times P(X = k)
    rest -= e[k]
}
e[m-1] = rest // n times P(X >= m-1)
```

| deaths $k$ | 0 | 1 | 2 | 3 | 4 or more |
|---|---|---|---|---|---|
| observed | 109 | 65 | 22 | 3 | 1 |
| predicted | 108.67 | 66.29 | 20.22 | 4.11 | 0.71 |

The agreement is close in every cell. A statistics course measures it with the sum of $(\text{observed} - \text{predicted})^2 / \text{predicted}$ over the cells. With the cells for 3 and more deaths merged, so that each predicted count is near 5 or more, the sum is about 0.32. A sum this small is typical when the model is right. @fig:dl-rare-events shows the same comparison.

The fit does not prove that the kicks were independent. It shows that the data agree with a model of many independent small chances, and that the mean is sufficient to describe them. This is the meaning of the title of Bortkiewicz's book, "the law of small numbers".

::: pitfall pit:dl-fit-not-proof (A good fit is not a mechanism)
Many models with mean 0.61 and many independent small chances give nearly the same law. So the Poisson fit cannot tell whether each soldier had the same chance, or whether the chances varied from corps to corps but stayed small. What the fit does exclude is strong grouping: then the variance would exceed the mean.
:::

::: check chk:dl-rare-events
1. Mistakes in a long text come at the rate of 0.5 per page, as in the slot model. Find the probability that 4 pages have no mistake, and the mean number of mistakes on them.
2. In the slot model, explain why the counts in $[0, 1]$ and in $[1, 2]$ are independent, while the counts in $[0, 2]$ and in $[1, 3]$ are not.
3. Use the fitted law $\operatorname{Poisson}(0.61)$ to predict the number of corps-years with at least 2 deaths. Compare with the data.
:::
