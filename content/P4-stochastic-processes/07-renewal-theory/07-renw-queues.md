---
title: Little's law and the M/G/1 queue
---

P3 proved Little's law $L = \lambda W$ for customers who leave in the order of arrival, when the arrival rate $\lambda$ and the mean time $W$ in the system exist as limits (@prop:mkv-little). For a queue that empties again and again, renewal theory proves that both limits exist, and it does not need the order.

## Little's law

Customer $i$ arrives at the time $a_i$, with $0 \le a_1 \le a_2 \le \cdots$, and is in the system for the time $W_i \ge 0$. The number in the system at the time $t$ is $Q_t = \#\{i : a_i \le t < a_i + W_i\}$, and $A(t) = \#\{i : a_i \le t\}$ counts the arrivals. We assume that the system regenerates when it is empty:

> There are a renewal process $(S_n)$ with $\mu < \infty$ and whole numbers $\nu_n \ge 1$ such that $\nu_n$ customers arrive in $[S_{n-1}, S_n)$, and they all leave by $S_n$. Let $V_n$ be the sum of their times $W_i$. The triples $(X_n, \nu_n, V_n)$ are i.i.d. with $\mathbb{E}[\nu_1] < \infty$ and $\mathbb{E}[V_1] < \infty$.

We call such a system a *queue with regeneration*. The number of servers and the order of service are free.

::: theorem thm:renw-little (Little's law) {lean="none: the proof rests on the renewal reward theorem, which is not in Lean yet"}
In a queue with regeneration the following limits exist almost surely:
$$ \lambda = \lim_{t \to \infty} \frac{A(t)}{t} = \frac{\mathbb{E}[\nu_1]}{\mu} , \qquad W = \lim_{n \to \infty} \frac1n \sum_{i=1}^n W_i = \frac{\mathbb{E}[V_1]}{\mathbb{E}[\nu_1]} , \qquad L = \lim_{t \to \infty} \frac1t \int_0^t Q_s \, ds = \frac{\mathbb{E}[V_1]}{\mu} . $$ {#eq:renw-little}
So $L = \lambda W$. This is **Little's law**.
:::

::: proof
*The rate.* $A(t)$ lies between $\nu_1 + \cdots + \nu_{N_t}$ and the same sum with the next term. After division by $t$ the two sums have the limit $\mathbb{E}[\nu_1] / \mu$ by @thm:renw-reward, since $\nu_{N_t + 1} / t \to 0$ as in the proof of @prop:renw-regenerative.

*The number.* The customers of cycle $n$ are in the system only during $[S_{n-1}, S_n)$. So $\int_{S_{n-1}}^{S_n} Q_s \, ds$ is the sum of their times, which is $V_n$. As in the proof of @prop:renw-regenerative the limit is $\mathbb{E}[V_1]/\mu$.

*The time in the system.* Count the customers instead of the time. The sums $M_k = \nu_1 + \cdots + \nu_k$ are a renewal process with the gaps $\nu_k$, and $V_k$ is a reward of its cycle $k$. The sum $\sum_{i \le n} W_i$ lies between the rewards of the cycles that are complete by $n$ and the same sum with one more cycle. So @thm:renw-reward gives the limit $\mathbb{E}[V_1] / \mathbb{E}[\nu_1]$ along the whole numbers $n$.

The product of the first two limits is the third.
:::

@fig:renw-little shows the idea of the proof. The area between the staircases of the arrivals and of the departures can be cut into columns, which gives $\int Q$, or into rows, which gives $\sum W_i$.

::: figure fig:renw-little {fig=p4-renw-little width=1.0}
Arrivals (upper staircase) and departures (lower staircase) in two cycles of a queue with one server. A column of the shaded area at the time $t$ has the height $Q_t$. A row has the length $W_i$ if the customers leave in the order of arrival. The area of each cycle is $V_n$.
:::

## The M/G/1 queue

The **M/G/1 queue** has one server. Customers arrive in a Poisson process of rate $\lambda$, and their service times $B_1, B_2, \ldots$ are i.i.d. with a general law on $(0, \infty)$, independent of the arrivals. The queue starts empty, and we serve in the order of arrival. The M stands for memoryless and the G for general. The load $\rho = \lambda \, \mathbb{E}[B_1]$ is the mean number of arrivals during one service, and we assume $\rho < 1$.

For a general law of $B$ the number in the system is no Markov process, since the past of the running service matters. Kendall looked at the queue only at the times when a customer leaves [@kendall1951]. Let $D_n$ be the number of customers that customer $n$ leaves behind. The next customer to leave is served after that, and during this service $J_{n+1}$ new customers arrive. So
$$ D_{n+1} = \max(D_n - 1, 0) + J_{n+1} , \qquad D_0 = 0 . $$ {#eq:renw-departures}
The $J_n$ are i.i.d., since they count arrivals in disjoint service periods. Given $B = b$, the number $J$ is Poisson with the mean $\lambda b$. So $(D_n)$ is a Markov chain on $\mathbb{N}$, the *embedded chain*. Chapter 3 studied it for Poisson $J$, the case of a constant service time. Here
$$ \mathbb{E}[J] = \rho , \qquad \mathbb{E}[J(J - 1)] = \lambda^2 \, \mathbb{E}[B^2] . $$ {#eq:renw-arrival-moments}

::: proposition prop:renw-pollaczek-khinchine (Pollaczek-Khinchine formula) {lean="none: the proof rests on the ergodic theory of Markov chains, which is not in Lean yet"}
Let $\rho < 1$ and $\mathbb{E}[B^2] < \infty$. The embedded chain is irreducible, aperiodic and positive recurrent. Its stationary law $\pi$ has $\pi(0) = 1 - \rho$ and the mean
$$ \sum_{j \ge 0} j \, \pi(j) = \rho + \frac{\lambda^2 \, \mathbb{E}[B^2]}{2 (1 - \rho)} . $$ {#eq:renw-pk}
This mean is also the long-run mean number $L$ in the system.
:::

::: proof
*Recurrence.* Since $B > 0$, each value of $J$ has a positive probability. So from $0$ the chain reaches each state in one step, and from $j \ge 1$ it goes to $j - 1$ in one step with a positive probability. The chain is irreducible, and it is aperiodic, since $P(0, 0) > 0$. For $V(j) = j$ and $j \ge 1$ the drift is $PV(j) - V(j) = \rho - 1 < 0$, and $PV(0) = \rho$. By Foster's criterion (@thm:drift-foster) the chain is positive recurrent.

*The stationary law.* Let $G(s) = \sum_j \pi(j) s^j$ and $K(s) = \mathbb{E}[s^J]$ for $0 \le s < 1$. If $D$ has the law $\pi$ and is independent of $J$, then $\max(D - 1, 0) + J$ has the law $\pi$. For $0 < s < 1$ this reads
$$ G(s) = \Big( \pi(0) + \frac{G(s) - \pi(0)}{s} \Big) K(s) , \qquad \text{so} \qquad G(s) \, \big( K(s) - s \big) = \pi(0) (1 - s) K(s) . $$ {#eq:renw-pk-transform}
Let $u = 1 - s$. By @eq:renw-arrival-moments, $K(1 - u) = 1 - \rho u + \frac12 \kappa u^2 + o(u^2)$ with $\kappa = \lambda^2 \mathbb{E}[B^2]$, as $u \to 0$. So $K(s) - s = (1 - \rho) u + \frac12 \kappa u^2 + o(u^2)$. Divide @eq:renw-pk-transform by $u$ and let $u \to 0$: $G(1) = 1$ gives $1 - \rho = \pi(0)$. Next,
$$ \frac{1 - G(s)}{u} = \frac{K(s) - s - (1 - \rho) u K(s)}{u \, (K(s) - s)} = \frac{\frac12 \kappa u^2 + \rho (1 - \rho) u^2 + o(u^2)}{(1 - \rho) u^2 + o(u^2)} \to \rho + \frac{\kappa}{2 (1 - \rho)} . $$
The left side is $\sum_j \pi(j) (1 + s + \cdots + s^{j-1})$, which increases to $\sum_j j \, \pi(j)$ as $s \to 1$, by monotone convergence. This proves @eq:renw-pk.

*The queue regenerates.* Let $S_n$ be the time at which the server becomes idle for the $n$-th time. The arrivals after $S_n$ are a new Poisson process, independent of the past, and the service times to come are new. So the cycles are i.i.d. The number $\nu_1$ of customers in a cycle is the return time of the embedded chain to $0$, so $\mathbb{E}[\nu_1] = 1/\pi(0) = 1/(1 - \rho)$ by @eq:cmc-kac. A cycle is an idle time with the mean $1/\lambda$ and $\nu_1$ services. The event $\{\nu_1 \ge i\}$ is decided before the service of customer $i$ begins, so as in Wald's identity $\mu = \frac1\lambda + \mathbb{E}[B] \, \mathbb{E}[\nu_1] = \frac{1}{\lambda (1 - \rho)}$. So the rate of the arrivals in @eq:renw-little is $\mathbb{E}[\nu_1]/\mu = \lambda$.

*The two means agree.* The customers that customer $i$ leaves behind are those who arrived during the time $W_i$. This time depends only on the arrivals up to $a_i$ and on the services $B_1, \ldots, B_i$, and so does the event $\{\nu_1 \ge i\}$. The later arrivals are independent of both. So $\mathbb{E}[D_i \mathbf{1}_{\{\nu_1 \ge i\}}] = \lambda \, \mathbb{E}[W_i \mathbf{1}_{\{\nu_1 \ge i\}}]$, and the sum over $i$ gives $\mathbb{E}[\sum_{i=1}^{\nu_1} D_i] = \lambda \, \mathbb{E}[V_1]$. Since $D_0 = D_{\nu_1} = 0$, the left side is $\mathbb{E}[\nu_1] \sum_j j \, \pi(j)$ by @eq:cmc-excursion-measure and @thm:cmc-invariant-measure. It is finite, so $\mathbb{E}[V_1] < \infty$ and @thm:renw-little applies. Hence $\sum_j j \, \pi(j) = \lambda \, \mathbb{E}[V_1] / \mathbb{E}[\nu_1] = \lambda W = L$.
:::

The service law enters only through its first two moments. At the same load, irregular services make a longer line (@fig:renw-mg1), and the reason is the inspection paradox. A customer who finds the server busy waits for the rest of a service that has already begun, and this rest has the mean $\mathbb{E}[B^2] / (2 \mathbb{E}[B])$. The factor $1/(1 - \rho)$ comes from the customers in front (@exr:renw-pk-wait).

::: algorithm alg:renw-mg1 (Simulate an M/G/1 queue)
The state is the list of the departure times of the customers in the system. The program finds $L$ as an area and $W$ as an average over customers.

```go file=examples/P4/renewal/renewal.go region=mg1
// MG1 returns the mean number L in the system up to the arrival of customer n, and the mean time W in the system of
// the n customers. The arrivals have the rate lambda.
func MG1(rng *rand.Rand, lambda float64, service Law, n int) (L, W float64) {
    arrival, free, area := 0.0, 0.0, 0.0
    var leave []float64 // the departure times of the customers in the system, in order
    for range n {
        next := arrival + rng.ExpFloat64()/lambda
        area += float64(len(leave)) * (next - arrival)
        for len(leave) > 0 && leave[0] <= next {
            area -= next - leave[0]
            leave = leave[1:]
        }
        arrival = next
        free = max(free, arrival) + service(rng) // the server is free again
        leave = append(leave, free)
        W += free - arrival
    }
    return area / arrival, W / float64(n)
}
```
:::

::: lean alg:renw-mg1
:::

For services with the mean 1 and the arrival rate $\lambda = 0.8$, a run with a million customers from the seed 4 gives

| law of the service | $\mathbb{E}[B^2]$ | $L$ by @eq:renw-pk | $L$, simulated | $\lambda W$, simulated |
| --- | --- | --- | --- | --- |
| constant | $1$ | $2.4$ | $2.404$ | $2.402$ |
| exponential | $2$ | $4$ | $3.963$ | $3.964$ |
| gamma with the shape $\frac12$ | $3$ | $5.6$ | $5.609$ | $5.609$ |

The last two columns come from the same path, so they agree better with each other than with the formula.

::: figure fig:renw-mg1 {fig=p4-renw-mg1 width=0.9}
The mean number $L$ in an M/G/1 queue against the load $\rho$, for three service laws with the same mean. The dots are the simulated values of the table.
:::

::: check chk:renw-queues
1. In a hospital 40 patients arrive a day, and a patient stays 6 days on average. How many beds are in use on average?
2. In an M/G/1 queue with $\rho = 0.5$, compare $L$ for constant and for exponential services.
3. Apply Little's law to the server only, not to the whole queue. What does it say about the fraction of time at which the server is busy?
:::
