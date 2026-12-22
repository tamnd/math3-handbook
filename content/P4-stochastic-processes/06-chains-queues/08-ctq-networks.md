---
title: Reversal and networks
---

What do the departures of a queue look like? They depend on arrivals, services and the length of the line, and a direct computation is long. Reversed time gives the answer at once: a departure is an arrival in the reversed film.

## Reversed chains {#sec:ctq-reversal}

::: definition def:ctq-reversal (Time reversal)
Let $Q$ be irreducible and positive recurrent with the stationary law $\pi$. The reversed Q-matrix has the entries
$$ \hat q(x, y) = \frac{\pi(y) \, q(y, x)}{\pi(x)} \quad (x, y \in S) . $$
Let $X_0 \sim \pi$ and $T > 0$. The **time reversal of the chain** on $[0, T]$ is the process $\hat X_t = \lim_{s \uparrow T - t} X_s$ for $0 \le t < T$, with $\hat X_T = X_0$.
:::

The left limits make the path of $\hat X$ continuous from the right. At a fixed time $t$ they change nothing, since the probability of a jump at a fixed time is $0$.

::: proposition prop:ctq-reversal (The reversed chain)
The matrix $\hat Q$ is an irreducible Q-matrix with $\hat q(x) = q(x)$ and $\pi \hat Q = 0$, and it is non-explosive. The process $\hat X$ is the minimal chain with the Q-matrix $\hat Q$ and the initial law $\pi$ on $[0, T]$. In particular, if [[detailed-balance|detailed balance]] $\pi(x) q(x, y) = \pi(y) q(y, x)$ holds for all $x \ne y$, then $\hat X$ has the same law as $X$ on $[0, T]$.
:::

::: proof
The balance equation @eq:ctq-balance gives $\sum_{y \ne x} \hat q(x, y) = \sum_{y \ne x} \pi(y) q(y, x) / \pi(x) = q(x)$, which is $-\hat q(x, x)$. So $\hat Q$ is a Q-matrix with $\hat q(x) = q(x)$. Also $\sum_x \pi(x) \hat q(x, y) = \pi(y) \sum_x q(y, x) = 0$. A path with positive rates for $Q$ is one for $\hat Q$ in the opposite direction, so $\hat Q$ is irreducible.

Take states $y_0, \ldots, y_n$ and times $0 = t_0 < t_1 < \cdots < t_n < t_{n+1} = T$. As in @eq:ctq-path-weight, the path of $X$ that visits these states and jumps at $t_1, \ldots, t_n$ has the density
$$ \pi(y_0) \prod_{k=1}^{n} q(y_{k-1}, y_k) \, \exp\Big( -\sum_{k=0}^{n} q(y_k) (t_{k+1} - t_k) \Big) . $$
The path of $\hat X$ then visits $y_n, \ldots, y_0$ with jumps at $T - t_n < \cdots < T - t_1$. The chain with the matrix $\hat Q$ from the law $\pi$ gives this reversed path the density
$$ \pi(y_n) \prod_{k=1}^{n} \hat q(y_k, y_{k-1}) \, \exp\Big( -\sum_{k=0}^{n} q(y_k) (t_{k+1} - t_k) \Big) . $$
By definition $\pi(y_k) \hat q(y_k, y_{k-1}) = \pi(y_{k-1}) q(y_{k-1}, y_k)$. We use this for $k = n, n - 1, \ldots, 1$, and the two densities are equal. So $\hat X$ and the chain with the matrix $\hat Q$ give the same probability to each event with finitely many jumps up to $T$. For $\hat X$ these probabilities add to $1$, since $X$ does not explode. So they add to $1$ for the other chain, and it does not explode before $T$ from the law $\pi$. Here $\pi > 0$ and $T$ is arbitrary, so $\hat Q$ is non-explosive.
:::

A birth and death chain with a stationary law satisfies detailed balance (P3, @eq:mkv-detailed-balance). So a stationary M/M/c queue looks the same in both directions of time. @fig:ctq-reversal shows this for one server. The arrivals of one picture are the departures of the other.

::: figure fig:ctq-reversal {fig=p4-ctq-reversal width=1.0 panels=2}
(a) A path of the stationary M/M/1 queue with $\lambda = 2$ and $\mu = 3$ on $[0, 10]$, from numpy seed $@@seed-reversal@@$, with its departures marked on the axis. (b) The same path in reversed time. The marks are now the arrivals. By the detailed balance of the queue, (b) is a path of the same chain.
:::

## Burke's theorem {#sec:ctq-burke}

::: lemma lem:ctq-arrivals (Arrivals in a queue)
Let $X$ be a birth and death chain that does not explode, with the same birth rate $\lambda_k = \lambda > 0$ in all states. Then the times of its upward jumps form a Poisson process of rate $\lambda$ that is independent of $X_0$.
:::

::: proof
Build the chain with two kinds of clocks. One clock rings for births, with independent gaps of the law $\operatorname{Exp}(\lambda)$, and it does not depend on $X_0$. When the chain enters a state $k \ge 1$, a new clock with the law $\operatorname{Exp}(\mu_k)$ starts for a death. The chain jumps when the first of the two rings. By the memoryless property, at each jump time the rest of the birth clock has the law $\operatorname{Exp}(\lambda)$ and is independent of the past. So the holding time in $k$ is the minimum of independent variables with the laws $\operatorname{Exp}(\lambda)$ and $\operatorname{Exp}(\mu_k)$. It exceeds $s$, and then ends with a birth, with the probability
$$ \int_s^\infty \lambda e^{-(\lambda + \mu_k) u} \, du = e^{-(\lambda + \mu_k) s} \cdot \frac{\lambda}{\lambda + \mu_k} . $$
So the holding time has the law $\operatorname{Exp}(\lambda + \mu_k)$, and it is independent of the direction of the jump. These are the rules of the minimal chain. The births come from the birth clock, which is a Poisson process (P3, @thm:mkv-poisson-increments).
:::

::: theorem thm:ctq-burke (Burke's theorem)
Let $X$ be a stationary M/M/c queue with the arrival rate $\lambda$, where $\rho < 1$ or $c = \infty$. Let $D_t$ be the number of departures in $(0, t]$. Then $(D_t)$ is a Poisson process of rate $\lambda$, and for each $t$ the departures $(D_s)_{s \le t}$ up to $t$ are independent of $X_t$.
:::

::: proof
Fix $T$. By @prop:ctq-reversal and detailed balance, $\hat X$ on $[0, T]$ has the law of the same stationary queue. A departure of $X$ at the time $s$ is an upward jump of $\hat X$ at the time $T - s$. By @lem:ctq-arrivals the upward jumps of $\hat X$ form a Poisson process of rate $\lambda$ on $[0, T]$, independent of $\hat X_0$. Reversed time keeps the numbers of points in disjoint intervals independent and Poisson, so $D$ is a Poisson process on $[0, T]$. Up to a null event $\hat X_0 = X_T$. So $(D_s)_{s \le T}$ is independent of $X_T$. Since $T$ is arbitrary, the theorem follows.
:::

We call this **Burke's theorem**. The rate of the departures does not depend on $\mu$. This is less strange than it looks: in equilibrium the server is idle for the fraction $1 - \rho$ of the time. The mixture of busy and idle periods is exactly such that the output has no memory.

::: pitfall pit:ctq-burke (Past departures, not future ones)
The departures after $t$ are not independent of $X_t$: from an empty queue the next one comes later. In a simulation of the M/M/1 queue with $\lambda = 2$ and $\mu = 3$, from seed $1$, we counted the departures in about $80\,000$ intervals of length $5$. The correlation of the count with the state at the end of the interval was $0.0002$. With the state at the start it was $0.516$. The mean of the counts was $10.02$ and the variance $10.05$, and a Poisson law with the mean $10$ has the variance $10$.
:::

Now let the departures of one stationary queue go to a second one, with its own independent services. By Burke's theorem the second queue has Poisson arrivals of rate $\lambda$, so its own stationary law is that of @prop:ctq-mmc. Its state at $t$ depends on the departures of the first queue up to $t$, and these are independent of the state of the first queue at $t$. So the two numbers at the same time are independent, although each customer of the second queue came from the first (@exr:ctq-series).

## Jackson networks {#sec:ctq-jackson}

In a network customers can also come back to an earlier station. Then the flows inside the network are no longer covered by Burke's theorem, but the product form survives.

::: definition def:ctq-jackson (Jackson network)
A **Jackson network** has stations $1, \ldots, N$. Station $i$ has $c_i$ servers with the service rate $\mu_i$, and it gets customers from outside as a Poisson process of rate $\alpha_i \ge 0$. A customer who is done at $i$ goes to station $j \ne i$ with the probability $r_{ij}$, and leaves the network with the probability $r_{i0} = 1 - \sum_j r_{ij}$. All arrivals, services and routes are independent. The network is open if a customer can leave from each station, perhaps after several moves.
:::

The state is $x = (x_1, \ldots, x_N)$, the numbers of customers at the stations. We set $r_{ii} = 0$ and write $\mu_i(k) = \mu_i \min(k, c_i)$ and $e_i$ for the $i$-th unit vector. The rates are
$$ q(x, x + e_i) = \alpha_i, \quad q(x, x - e_i + e_j) = \mu_i(x_i) r_{ij}, \quad q(x, x - e_i) = \mu_i(x_i) r_{i0} . $$ {#eq:ctq-jackson-rates}
If the network is in balance, customers pass through station $i$ at a rate $\lambda_i$ with
$$ \lambda_j = \alpha_j + \sum_{i=1}^{N} \lambda_i r_{ij} \quad (j = 1, \ldots, N) . $$ {#eq:ctq-traffic}
These are the traffic equations. In an open network they have exactly one solution. Indeed, let $R = (r_{ij})$. From each station a customer has left after $N$ moves with a positive probability. So the row sums of $R^N$ are below $1$, and $R^n \to 0$ at a geometric rate. Then $I - R$ is invertible, and $\lambda = \alpha (I - R)^{-1} = \alpha \sum_n R^n \ge 0$.

::: proposition prop:ctq-jackson (Product form)
Let a Jackson network be open, and let the solution of @eq:ctq-traffic satisfy $0 < \lambda_i < c_i \mu_i$ for each $i$. Then the chain with the rates @eq:ctq-jackson-rates is irreducible, non-explosive and positive recurrent. Its stationary law is
$$ \pi(x) = \prod_{i=1}^{N} \pi_i(x_i) , $$
where $\pi_i$ is the stationary law of the M/M/$c_i$ queue with the arrival rate $\lambda_i$ and the service rate $\mu_i$.
:::

::: proof
The rates are at most $\sum_i (\alpha_i + c_i \mu_i)$, so there is no explosion. From each state the network can become empty, since the customers can leave one after the other. From the empty state it can reach each $x$: since $\lambda_i > 0$, a customer from outside can reach station $i$, and the customers can be brought in one after the other. So the chain is irreducible. By @thm:ctq-invariant it remains to show that $\pi Q = 0$.

We guess the reversed chain. Let $\hat q$ be the rates @eq:ctq-jackson-rates of the network with the same stations and
$$ \hat \alpha_i = \lambda_i r_{i0}, \qquad \hat r_{ij} = \lambda_j r_{ji} / \lambda_i, \qquad \hat r_{i0} = \alpha_i / \lambda_i . $$
By @eq:ctq-traffic, $\hat r_{i0} + \sum_j \hat r_{ij} = 1$. We check that for all $x \ne y$
$$ \pi(x) q(x, y) = \pi(y) \hat q(y, x) . $$ {#eq:ctq-kelly}
By @eq:ctq-mmc-law, $\pi_i(k) \mu_i(k) = \lambda_i \pi_i(k - 1)$ for $k \ge 1$. So for a state $w$ we have $\pi(w + e_i) \, \mu_i(w_i + 1) = \lambda_i \pi(w)$. There are three kinds of jumps.

- From $w$ to $w + e_i$: the left side is $\pi(w) \alpha_i$, and the right side is $\pi(w + e_i) \mu_i(w_i + 1) \hat r_{i0} = \lambda_i \pi(w) \alpha_i / \lambda_i$.
- From $w + e_i$ to $w$: the left side is $\lambda_i \pi(w) r_{i0}$, and the right side is $\pi(w) \hat \alpha_i$.
- From $w + e_i$ to $w + e_j$: the left side is $\lambda_i \pi(w) r_{ij}$, and the right side is $\lambda_j \pi(w) \hat r_{ji} = \pi(w) \lambda_i r_{ij}$.

The total rates out of $x$ also agree. They are $\sum_i \alpha_i + \sum_i \mu_i(x_i)$ for $q$ and $\sum_i \lambda_i r_{i0} + \sum_i \mu_i(x_i)$ for $\hat q$, and the sum of @eq:ctq-traffic over $j$ gives $\sum_i \lambda_i r_{i0} = \sum_i \alpha_i$. Sum @eq:ctq-kelly over $x \ne y$:
$$ \sum_{x \ne y} \pi(x) q(x, y) = \pi(y) \sum_{x \ne y} \hat q(y, x) = \pi(y) \hat q(y) = \pi(y) q(y) . $$
This is $\pi Q = 0$.
:::

::: algorithm alg:ctq-jackson (Traffic equations and product form)
```go file=examples/P4/queues/queues.go region=jackson
// Traffic solves the traffic equations l[j] = alpha[j] + sum over i of l[i] r[i][j] of an open network by iteration.
func Traffic(alpha []float64, r [][]float64) []float64 {
    l := append([]float64(nil), alpha...)
    for change := 1.0; change > 1e-14; {
        change = 0
        for j := range l {
            v := alpha[j]
            for i := range l {
                v += l[i] * r[i][j]
            }
            change = max(change, math.Abs(v-l[j])/(1+v))
            l[j] = v
        }
    }
    return l
}

// MMC is the stationary probability of k customers at a station with c servers and the offered load a < c.
func MMC(c int, a float64, k int) float64 {
    sum, term := 0.0, 1.0
    for i := 0; i < c; i++ {
        sum += term
        term *= a / float64(i+1)
    }
    p := 1 / (sum + term/(1-a/float64(c)))
    for i := 1; i <= k; i++ {
        p *= a / float64(min(i, c))
    }
    return p
}

// ProductForm is the stationary probability of the state x of the network with the rates l, mu and c servers.
func ProductForm(l, mu []float64, c, x []int) float64 {
    p := 1.0
    for i := range x {
        p *= MMC(c[i], l[i]/mu[i], x[i])
    }
    return p
}
```
:::

The function `Traffic` starts at $\alpha$ and repeats @eq:ctq-traffic. The steps increase to the solution. For two stations in series, with the rate $3$ from outside into the first, it returns $3$ for both.

::: figure fig:ctq-jackson {fig=p4-ctq-jackson width=1.0}
A network of three stations, with rates per hour. The help desk passes a quarter of its callers to the technicians. The technicians send half of theirs to the billing office, and this office sends half of its callers back to the help desk.
:::

::: example ex:ctq-jackson (A help desk with two more stations)
In @fig:ctq-jackson the outside rates per hour are $\alpha = (36, 0, 3)$, and $r_{12} = \frac14$, $r_{23} = \frac12$ and $r_{31} = \frac12$. The traffic equations are $\lambda_1 = 36 + \frac12 \lambda_3$, $\lambda_2 = \frac14 \lambda_1$ and $\lambda_3 = 3 + \frac12 \lambda_2$, with the solution $\lambda = (40, 10, 8)$. Station $1$ is the help desk with three agents at $20$ per hour. The other stations have one agent each, with the rates $15$ and $16$ per hour. So the offered loads are $2$, $\frac23$ and $\frac12$, and all are below the numbers of agents. The probability that nobody is in the network is $\frac19 \cdot \frac13 \cdot \frac12 = \frac{1}{54}$. At station $1$ the mean number is that of the busy agents plus that of the waiting callers, $a + C(3, a) \frac{\rho}{1 - \rho} = 2 + \frac89 = \frac{26}{9}$. At the other two it is $2$ and $1$.

The Go code runs the network with `Run` for $10\,000$ hours, from seed $1$. The mean numbers were $2.89$, $2.07$ and $1.01$. All agents of station $1$ were busy and station $2$ was not empty during the fraction $0.301$ of the time. The product form gives $\frac49 \cdot \frac23 \approx 0.2963$.
:::

The independence holds for the numbers at one time. The states at different times are dependent, and the proposition does not say that the flows between the stations are Poisson processes.

::: check chk:ctq-networks
1. A chain on three states has the rates $q(1, 2) = q(2, 3) = q(3, 1) = 1$ and no others. Find $\pi$ and $\hat Q$.
2. A stationary M/M/2 queue has $\lambda = 3$ and $\mu = 2$. What is the probability that nobody leaves during a time of length $1$?
3. In @ex:ctq-jackson the technicians work at the rate $10$ per hour. What changes?
:::
