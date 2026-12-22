---
title: Many servers
---

Customers arrive as a Poisson process of rate $\lambda$, and $c$ servers work in parallel. The service times are independent with the law $\operatorname{Exp}(\mu)$. Customers wait in one line and are served in the order of arrival. The number $X_t$ of customers in the system is the **M/M/c queue**. As for one server in P3, the memoryless property makes it a [[birth-death-chain|birth and death chain]] on $\{0, 1, 2, \ldots\}$ with the rates
$$ \lambda_k = \lambda \ (k \ge 0), \qquad \mu_k = \mu \min(k, c) \ (k \ge 1) . $$ {#eq:ctq-mmc-rates}
If there are always enough servers, then $\mu_k = k \mu$ for all $k$, and we write $c = \infty$. The number $a = \lambda / \mu$ is the offered load, the mean number of customers who arrive during one service time. For $c < \infty$ the load of a server is $\rho = a / c$.

## Stationary laws {#sec:ctq-mmc-law}

::: proposition prop:ctq-mmc (Stationary law of the M/M/c queue)
The chain with the rates @eq:ctq-mmc-rates does not explode.

1. Let $c < \infty$. If $\rho < 1$, the chain is positive recurrent with the stationary law
$$ \pi(k) = \pi(0) \frac{a^k}{k!} \ (k \le c), \qquad \pi(k) = \pi(c) \, \rho^{k - c} \ (k \ge c) , $$ {#eq:ctq-mmc-law}
where $1/\pi(0) = \sum_{k=0}^{c-1} a^k/k! + \frac{a^c}{c! \, (1 - \rho)}$. If $\rho \ge 1$, the chain is not positive recurrent.
2. Let $c = \infty$. For each $a > 0$ the chain is positive recurrent, and its stationary law is $\operatorname{Poisson}(a)$.
:::

::: proof
After $n$ jumps the state is at most $Y_0 + n$, so $q(Y_n) \le \lambda + \mu (Y_0 + n)$ and $R = \sum_n 1/q(Y_n) = \infty$. By @thm:ctq-explosion there is no explosion. The chain is irreducible, so by @thm:ctq-invariant it is positive recurrent exactly when there is a law with $\pi Q = 0$. By P3, @prop:mkv-birth-death-stationary such a law has $\pi(k) = \pi(0) \prod_{j=1}^{k} \lambda / \mu_j$, and it exists exactly when these products have a finite sum.

For $k \le c$ the product is $a^k / k!$. For $c < \infty$ each further factor is $\lambda / (c \mu) = \rho$, so the sum from $k = c$ on is $\frac{a^c}{c!} \sum_{i \ge 0} \rho^i$. It is finite exactly when $\rho < 1$, and then it is $\frac{a^c}{c! (1 - \rho)}$. For $c = \infty$ the sum of all $a^k/k!$ is $e^a$, so $\pi(k) = e^{-a} a^k / k!$.
:::

For the help desk $a = 2$, $c = 3$ and $\rho = \frac23$. So $1/\pi(0) = 1 + 2 + 2 + \frac{8}{6} \cdot 3 = 9$, and $\pi = \frac19 (1, 2, 2, \frac43, \frac89, \ldots)$. For $c = 1$ the proposition gives the geometric law of P3, @thm:mkv-mm1.

::: figure fig:ctq-mmc {fig=p4-ctq-mmc width=1.0 panels=3}
The stationary law of the M/M/3 queue for three loads: (a) $\rho = 0.5$, (b) $\rho = \frac23$, the help desk, (c) $\rho = 0.9$. The darker bars are the states in which all three servers are busy, with their total probability.
:::

## The probability of waiting {#sec:ctq-erlang}

A customer waits if all $c$ servers are busy at the arrival.

::: proposition prop:ctq-erlang-c (Erlang's formula for waiting)
Let $c < \infty$ and $\rho = a / c < 1$. Let
$$ C(c, a) = \sum_{k \ge c} \pi(k) = \frac{a^c}{c! \, (1 - \rho)} \, \pi(0) . $$ {#eq:ctq-erlang-c}

1. From each initial law, the fraction of customers who find all servers busy tends to $C(c, a)$ almost surely.
2. If a customer arrives when the number in the system has the law $\pi$, then the waiting time $W$ of this customer has $\mathbb{P}(W > s) = C(c, a) \, e^{-(c \mu - \lambda) s}$ for $s \ge 0$. So $\mathbb{E}[W] = C(c, a) / (c \mu - \lambda)$.
3. Let $B_0 = 1$ and $B_k = a B_{k-1} / (k + a B_{k-1})$ for $k \ge 1$. Then $C(c, a) = B_c / (1 - \rho (1 - B_c))$.
:::

::: proof
The two forms of @eq:ctq-erlang-c agree by @eq:ctq-mmc-law.

(1) The customers who find all servers busy are the jumps $k \to k + 1$ with $k \ge c$. By @thm:ctq-ergodic they come at the rate $\lambda \sum_{k \ge c} \pi(k) = \lambda \, C(c, a)$, and all customers come at the rate $\lambda$.

(2) Let the customer find $k \ge c$ others. While all servers are busy, services end at the total rate $c \mu$, and the gaps between them are independent with the law $\operatorname{Exp}(c \mu)$. The customer waits until $k - c + 1$ services have ended. So $W > s$ means that a Poisson process of rate $c \mu$ has at most $k - c$ points in $[0, s]$. With $\pi(k) = C(c, a) (1 - \rho) \rho^{k - c}$ and $i = k - c$,
$$ \mathbb{P}(W > s) = C(c, a) (1 - \rho) \sum_{i=0}^{\infty} \rho^i \sum_{j=0}^{i} e^{-c \mu s} \frac{(c \mu s)^j}{j!} = C(c, a) \sum_{j=0}^{\infty} e^{-c \mu s} \frac{(\rho c \mu s)^j}{j!} , $$
where we summed over $i \ge j$ first. This is $C(c, a) e^{-c \mu (1 - \rho) s}$, and $c \mu (1 - \rho) = c \mu - \lambda$. Integrate over $s$ for the mean.

(3) Let $G_k = \sum_{j \le k} a^j / j!$ and $b_k = (a^k / k!) / G_k$. Then $b_0 = 1$, and $1/b_k = 1 + G_{k-1} \, k! / a^k = 1 + k / (a \, b_{k-1})$. This is the recursion for $B_k$, so $B_k = b_k$. By @prop:ctq-mmc,
$$ \frac{1}{C(c, a)} = 1 + (1 - \rho) \frac{G_{c-1}}{a^c / c!} = 1 + (1 - \rho) \Big( \frac{1}{B_c} - 1 \Big) , $$
which is the claim.
:::

The recursion for $B_k$ uses only sums, products and quotients of positive numbers, and $B_k$ stays in $(0, 1]$. The powers $a^c$ and the factorials of @eq:ctq-erlang-c would overflow for a few hundred servers.

::: algorithm alg:ctq-erlang (Erlang's formula and the number of agents)
```go file=examples/P4/queues/queues.go region=erlang
// ErlangC is the probability of waiting with c agents and the offered load a < c.
func ErlangC(c int, a float64) float64 {
    b := 1.0
    for k := 1; k <= c; k++ {
        b = a * b / (float64(k) + a*b)
    }
    rho := a / float64(c)
    return b / (1 - rho*(1-b))
}

// Agents is the smallest number of agents for which a caller waits with a probability below p.
func Agents(a, p float64) int {
    c := int(a) + 1
    for ErlangC(c, a) >= p {
        c++
    }
    return c
}
```
:::

For the help desk $B_1 = \frac23$, $B_2 = \frac25$ and $B_3 = \frac{4}{19}$, and so $C(3, 2) = \frac{4/19}{9/19} = \frac49$. This is the value near $0.444$ that the simulation of Section 6.1 found. The theory also gives the waiting times. The mean wait is $\frac49 / (1 - \frac23) = \frac43$ minutes, and the long simulation gave $1.330$. The probability to wait for more than $5$ minutes is $\frac49 e^{-5/3} \approx 0.0839$, and the simulation gave $0.0834$.

::: figure fig:ctq-erlang {fig=p4-ctq-erlang width=1.0}
The probability of waiting $C(c, a)$ against the number $c$ of agents, for the offered loads $a = 2$, $5$ and $10$. The formula needs $c > a$. The dots marked with rings are the smallest numbers of agents with a probability below $0.2$.
:::

Large groups of agents are more efficient. The table shows the smallest number of agents for which $C(c, a) < 0.2$, and the load of an agent.

| offered load $a$ | $2$ | $5$ | $20$ | $100$ | $500$ |
| --- | --- | --- | --- | --- | --- |
| agents $c$ | $4$ | $8$ | $26$ | $111$ | $525$ |
| load $\rho$ | $0.50$ | $0.63$ | $0.77$ | $0.90$ | $0.95$ |

For $a = 500$ only $25$ agents more than the work requires are enough. The number of busy servers in the M/M/∞ queue has the standard deviation $\sqrt{a} \approx 22$, so this reserve is close to one standard deviation.

::: check chk:ctq-mmc
1. Compute $C(2, 1)$ from the sum and from the recursion.
2. The help desk adds a fourth agent. What are the new load, the probability of waiting $C(4, 2)$ and the mean wait?
3. Why is there no condition on $a$ for infinitely many servers?
:::
