---
title: The M/M/1 queue
---

Customers arrive at one server as a Poisson process of rate $\lambda = 2$ per minute, and the service times are independent with the law $\operatorname{Exp}(\mu)$, $\mu = 3$. They wait in a line and are served in the order of arrival. The Go function `MM1` runs this queue from empty with seed $9$.

| run to | mean number $L$ | mean time $W$ | arrivals per minute | fraction of time with $0, 1, 2, 3, 4$ in the system |
| --- | --- | --- | --- | --- |
| $10^3$ | $1.7278$ | $0.8762$ | $1.9720$ | $0.3682$, $0.2225$, $0.1473$, $0.0927$, $0.0626$ |
| $10^6$ | $1.9958$ | $0.9986$ | $1.9986$ | $0.3339$, $0.2222$, $0.1479$, $0.0986$, $0.0658$ |

The fractions approach $\frac13 (\frac23)^k$, the mean number approaches $2$, and the mean time approaches $1$. In both runs the product of the arrival rate and $W$ is within $0.0002$ of $L$. This section explains the three facts.

::: algorithm alg:mkv-mm1 (An event-driven M/M/1 queue) {lean="none: checked by the Go tests"}
```go file=examples/P3/markov/markov.go region=mm1
// MM1 runs an M/M/1 queue that starts empty, with arrivals at rate lambda
// and service at rate mu, up to the time T. It serves the customers in
// order of arrival. It returns the time average of the number in the
// system, the mean time in the system of the customers who leave by T, the
// number of arrivals per unit time, and the fraction of time with k in the
// system for k = 0, ..., 4.
func MM1(rng *rand.Rand, lambda, mu, T float64) (meanQ, meanW, rate float64, frac [5]float64) {
    t := 0.0
    var queue []float64 // arrival times of the customers in the system
    nextA := rng.ExpFloat64() / lambda
    nextD := math.Inf(1)
    area, sumW, left, arrived := 0.0, 0.0, 0, 0
    for {
        next := math.Min(nextA, nextD)
        if next > T {
            next = T
        }
        n := len(queue)
        area += float64(n) * (next - t)
        if n < 5 {
            frac[n] += next - t
        }
        t = next
        if t >= T {
            break
        }
        if nextA <= nextD {
            queue = append(queue, t)
            arrived++
            if len(queue) == 1 {
                nextD = t + rng.ExpFloat64()/mu
            }
            nextA = t + rng.ExpFloat64()/lambda
        } else {
            sumW += t - queue[0]
            left++
            queue = queue[1:]
            if len(queue) > 0 {
                nextD = t + rng.ExpFloat64()/mu
            } else {
                nextD = math.Inf(1)
            }
        }
    }
    for i := range frac {
        frac[i] /= T
    }
    return area / T, sumW / float64(left), float64(arrived) / T, frac
}

```
:::

Let $Q_t$ be the number of customers in the system, with the one in service, at the time $t$. This is the **M/M/1 queue**: the first M says that the arrivals are memoryless, the second that the services are, and $1$ is the number of servers. In a state $k \ge 1$ the next arrival comes after a time with the law $\operatorname{Exp}(\lambda)$, and the service under way ends after an independent time with the law $\operatorname{Exp}(\mu)$. This follows from the memoryless property (P1, @thm:exponential-memoryless). The first of the two comes after a time with the law $\operatorname{Exp}(\lambda + \mu)$, and it is an arrival with the probability $\lambda / (\lambda + \mu)$ (@prop:mkv-superposition). So $(Q_t)$ is a birth and death chain with $\lambda_k = \lambda$ and $\mu_k = \mu$. Its rates are bounded by $\lambda + \mu$, so the construction of @def:mkv-continuous-chain works on the infinite set $\{0, 1, 2, \ldots\}$.

::: theorem thm:mkv-mm1 (The M/M/1 queue)
Let $\rho = \lambda / \mu$. If $\rho < 1$, there is exactly one law $\pi$ with $\pi Q = 0$, the geometric law
$$ \pi(k) = (1 - \rho) \rho^k \quad (k \ge 0) , $$
with the mean $\rho / (1 - \rho) = \lambda / (\mu - \lambda)$. If $\rho \ge 1$, there is no law $\pi$ with $\pi Q = 0$.
:::

::: proof
By @prop:mkv-birth-death-stationary, a law with $\pi Q = 0$ has $\pi(k) = \pi(0) \rho^k$. The sum $\sum_k \rho^k$ is finite exactly when $\rho < 1$, and then $\pi(0) = 1 - \rho$. The mean is $\sum_k k (1 - \rho) \rho^k = \rho / (1 - \rho)$.
:::

::: lean thm:mkv-mm1
:::

For $\lambda = 2$ and $\mu = 3$, $\rho = \frac23$, $\pi(k) = \frac13 (\frac23)^k$ and the mean is $2$, as in the table. The server is busy for the fraction $1 - \pi(0) = \rho$ of the time. For $\rho > 1$ the queue tends to $\infty$. For $\rho = 1$ it returns to $0$ again and again, but the mean time to return is infinite. @fig:mkv-queue shows a path and the time fractions.

::: figure fig:mkv-queue {fig=p3-mkv-queue width=1.0 panels=2}
The M/M/1 queue with $\lambda = 2$ and $\mu = 3$, from numpy seed $9$. (a) The number in the system against the time, up to $t = 100$, from an empty queue. (b) The fractions of time with $k$ in the system in a run up to $t = 100\,000$, for $k \le 8$, with the geometric law $\frac13 (\frac23)^k$ as dots.
:::

The time fractions of one long run tend to $\pi$. This is the ergodic theorem for chains in continuous time, which P4 proves [@norris1997, Chapter 3]. The mean time in the system follows from a rule that holds for almost any queue.

::: proposition prop:mkv-little (Little's law) {lean="none: the proof needs bounds on the area under the path of the queue, which this library has not proved yet"}
Consider a queue that starts empty, and in which the customers leave in the order of their arrival, as with one server. Let $a_n$ be the arrival time and $W_n$ the time in the system of the $n$-th customer, and let $Q_t$ be the number in the system at the time $t$. Suppose that, along a path, $a_n / n \to 1 / \lambda$ and $\frac1n \sum_{i=1}^{n} W_i \to W$ with $0 < \lambda, W < \infty$. Then
$$ L = \lim_{T \to \infty} \frac1T \int_0^T Q_t \, dt \quad \text{exists, and} \quad L = \lambda W . $$
:::

::: proof
Customer $i$ is in the system during $[a_i, a_i + W_i)$, so $Q_t$ counts the $i$ with $t$ in this interval. Let $A(T)$ be the number of arrivals by $T$, and $D(T)$ the number of customers who leave by $T$. By the order of departure these are the first $D(T)$ customers. Integrating $Q_t$ over $[0, T]$ adds the time that each customer spends in the system before $T$, so
$$ \sum_{i \le D(T)} W_i \le \int_0^T Q_t \, dt \le \sum_{i \le A(T)} W_i . $$
Now $A(T) / T \to \lambda$, since $a_n / n \to 1 / \lambda$, and so the right side over $T$ tends to $\lambda W$. Since $\frac1n \sum_{i \le n} W_i$ converges, $W_n / n \to 0$, so the departure times $a_n + W_n$ also satisfy $(a_n + W_n) / n \to 1 / \lambda$. So $D(T) / T \to \lambda$ too, and the left side over $T$ tends to $\lambda W$.
:::

For the M/M/1 queue with $\rho < 1$, $L = \rho / (1 - \rho)$ and the arrival rate is $\lambda$. The ergodic theory of P4 also shows that the mean $W$ of the times in the system exists. Granting this, the proposition gives
$$ W = \frac{L}{\lambda} = \frac{1}{\mu - \lambda} . $$
For $\lambda = 2$ and $\mu = 3$ this is $1$, against $0.9986$ in the long run. The inequalities of the proof hold for each $T$, so $L$ and the product of the arrival rate and $W$ differ only by the customers still in the system at $T$. That is why they agree so closely in the table.

P4 goes further. It treats networks of queues, where the customers who leave one server join another, and queues with general arrival and service laws. These are not Markov chains, and renewal theory takes the place of the Q-matrix.

::: check chk:mkv-queue
1. For $\lambda = 2$ and $\mu = 3$, find the probability that an observer at a random time sees at least $3$ customers.
2. What happens to $L$ and $W$ as $\lambda$ rises to $\mu$? Find $L$ for $\rho = 0.9$ and $\rho = 0.99$.
3. A shop has on average $10$ customers inside, and $40$ customers enter per hour. How long does a customer stay, on average?
:::
