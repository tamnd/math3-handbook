---
title: Invariant measures
---

On a finite set an irreducible chain has one stationary law. P1 built it from the excursions: the expected number of visits to $y$ in an excursion from $x$, divided by the mean return time (@thm:stationary-exists-unique). On a countable set the same expected numbers still make sense, but their sum $m_x$ can be infinite. So we drop the condition that the total mass is $1$.

::: definition def:cmc-invariant-measure (Invariant measure of a chain)
Let $P$ be a transition matrix on a countable set $S$. An **invariant measure of a chain** with the matrix $P$ is a function $\lambda : S \to [0, \infty)$, not identically $0$, with
$$ \sum_{x \in S} \lambda(x) \, P(x, y) = \lambda(y) \quad \text{for each } y \in S . $$ {#eq:cmc-invariant}
In the row form this is $\lambda P = \lambda$.
:::

::: lean def:cmc-invariant-measure
:::

The sum in @eq:cmc-invariant has terms in $[0, \infty)$, so it has a value in $[0, \infty]$ for each $\lambda$, and the condition asks that the value is $\lambda(y)$. An invariant measure with $\sum_x \lambda(x) = 1$ is a stationary law (@def:stationary-distribution). If $\sum_x \lambda(x)$ is finite, then $\lambda / \sum_x \lambda(x)$ is a stationary law. If the sum is infinite, no multiple of $\lambda$ is a law. Induction on $n$ gives $\lambda P^n = \lambda$ for each $n$.

Fix a state $x$, and let $\tau_x^+$ be its first return time (@def:cmc-return-time). The excursion measure of $x$ counts the visits to each state in the first excursion from $x$:
$$ \mu_x(y) = \mathbb{E}_x\Big[\sum_{k=0}^{\tau_x^+ - 1} \mathbf{1}_{\{X_k = y\}}\Big] = \sum_{k=0}^{\infty} \mathbb{P}_x(X_k = y, \ k < \tau_x^+) . $$ {#eq:cmc-excursion-measure}
The second form follows from Tonelli's theorem for sums of nonnegative terms. It has $\mu_x(x) = 1$, since the only visit to $x$ before $\tau_x^+$ is at the time $0$. Summing over $y$ counts all the times before $\tau_x^+$, so
$$ \sum_{y \in S} \mu_x(y) = \mathbb{E}_x[\tau_x^+] = m_x . $$ {#eq:cmc-excursion-mass}

::: theorem thm:cmc-invariant-measure (The excursion measure is invariant) {lean="none: the invariant measure built from excursions needs recurrence theory for chains, which Mathlib does not have"}
Let $P$ be irreducible and recurrent, and let $x \in S$. Then $\mu_x$ is an invariant measure with $\mu_x(x) = 1$ and $0 < \mu_x(y) < \infty$ for each $y$. Each invariant measure $\lambda$ has $0 < \lambda(x) < \infty$ and $\lambda = \lambda(x) \, \mu_x$.
:::

::: proof
Write $\tau = \tau_x^+$. The chain is recurrent, so $\tau < \infty$ and $X_\tau = x = X_0$ almost surely under $\mathbb{P}_x$. So the visits to $y$ at the times $0, \ldots, \tau - 1$ and at the times $1, \ldots, \tau$ have the same number, and
$$ \mu_x(y) = \sum_{n=1}^{\infty} \mathbb{P}_x(X_n = y, \ n \le \tau) . $$
The event $\{n \le \tau\} = \{\tau \le n - 1\}^c$ lies in $\mathcal{F}_{n-1}$. By the Markov property at the time $n - 1$,
$$ \mathbb{P}_x(X_n = y, \ n \le \tau) = \sum_{z \in S} \mathbb{P}_x(X_{n-1} = z, \ n - 1 < \tau) \, P(z, y) . $$
Sum over $n \ge 1$ and change the order of the sums, which have nonnegative terms. With @eq:cmc-excursion-measure this gives $\mu_x(y) = \sum_z \mu_x(z) P(z, y)$, so $\mu_x P = \mu_x$.

Let $y \in S$. By irreducibility there are $n$ and $m$ with $P^n(x, y) > 0$ and $P^m(y, x) > 0$. Then $\mu_x(y) = (\mu_x P^n)(y) \ge \mu_x(x) P^n(x, y) > 0$, and $1 = \mu_x(x) = (\mu_x P^m)(x) \ge \mu_x(y) P^m(y, x)$. So $\mu_x(y) \le 1 / P^m(y, x) < \infty$.

Let $\lambda$ be an invariant measure, and first let $\lambda(x) = 1$. Split the sum in @eq:cmc-invariant at $z = x$, and do the same for each $\lambda(z)$ with $z \ne x$. After $n$ such steps,
$$ \lambda(y) = \sum_{k=1}^{n} \mathbb{P}_x(X_k = y, \ k \le \tau) + \sum_{z_1, \ldots, z_n \ne x} \lambda(z_n) P(z_n, z_{n-1}) \cdots P(z_1, y) \ge \sum_{k=1}^{n} \mathbb{P}_x(X_k = y, \ k \le \tau) , $$
since the $k$-th term of the first sum is the sum of $P(x, z_{k-1}) P(z_{k-1}, z_{k-2}) \cdots P(z_1, y)$ over $z_1, \ldots, z_{k-1} \ne x$. Let $n \to \infty$. By the first part of the proof the right side tends to $\mu_x(y)$, so $\lambda \ge \mu_x$. Now $\nu = \lambda - \mu_x$ takes values in $[0, \infty)$, satisfies $\nu P = \nu$, and $\nu(x) = 0$. For each $z$ choose $m$ with $P^m(z, x) > 0$. Then $0 = \nu(x) = (\nu P^m)(x) \ge \nu(z) P^m(z, x)$, so $\nu(z) = 0$. So $\lambda = \mu_x$.

The same argument with $\nu = \lambda$ shows that $\lambda(x) = 0$ forces $\lambda = 0$, which is not an invariant measure. So $\lambda(x) > 0$, and the case $\lambda(x) = 1$ applied to $\lambda / \lambda(x)$ gives $\lambda = \lambda(x) \mu_x$.
:::

So an irreducible recurrent chain has one invariant measure up to a positive factor. The choice of $x$ changes only the factor: $\mu_y = \mu_x / \mu_x(y)$. The listing estimates $\mu_x$ by running excursions and counting the visits.

::: algorithm alg:cmc-excursion-measure (Estimate the excursion measure) {lean="none: the proof that the method is correct rests on the fact that the excursions are independent and identically distributed, which is not in Lean yet"}
```go file=examples/P4/chains/chains.go region=excursion-measure
// ExcursionMeasure runs the chain from x until it has come back to x runs times. It returns the mean number of
// visits to each state y in one excursion, counting the time 0 and not the return, and the mean length of an
// excursion, which estimates the mean return time m_x.
func ExcursionMeasure(rng *rand.Rand, step Step, x, runs int) (mu map[int]float64, meanLen float64) {
    mu = map[int]float64{}
    steps := 0
    for r := 0; r < runs; r++ {
        y := x
        for {
            mu[y]++
            y = step(rng, y)
            steps++
            if y == x {
                break
            }
        }
    }
    for y := range mu {
        mu[y] /= float64(runs)
    }
    return mu, float64(steps) / float64(runs)
}
```
:::

::: example ex:cmc-reflected-invariant (The reflected walk)
For the reflected walk @eq:cmc-reflected-walk let $r = p / (1 - p)$. The measure $\lambda(k) = r^k$ is invariant. At $y \ge 1$ the sum in @eq:cmc-invariant is $r^{y-1} p + r^{y+1} (1 - p) = r^y \big((1 - p) + p\big) = r^y$, and at $y = 0$ it is $(1 - p) + r (1 - p) = 1$. For $p = 0.4$ the walk is recurrent, as @prop:cmc-birth-death shows, so $\mu_0(y) = (\frac23)^y$ by @thm:cmc-invariant-measure. The function `ExcursionMeasure` with seed $2$ and $10^5$ excursions gives $\mu_0(1) \approx 0.6706$ and $\mu_0(2) \approx 0.4441$, against $0.6667$ and $0.4444$. Its mean length $2.9996$ is close to $m_0 = \sum_y (\frac23)^y = 3$, as @eq:cmc-excursion-mass and @eq:cmc-reflected-m0 predict (@fig:cmc-invariant).
:::

::: figure fig:cmc-invariant {fig=p4-cmc-invariant width=1.0}
The mean number of visits to $y$ in an excursion from $0$ of the reflected walk with $p = 0.4$, from $20\,000$ excursions with numpy seed $4$ (bars), against $\mu_0(y) = (\frac23)^y$ (dots). Divided by $m_0 = 3$, the bars estimate the stationary law $\pi(y) = \frac13 (\frac23)^y$.
:::

A transient chain can also have invariant measures, but they need not be multiples of one another.

::: proposition prop:cmc-transient-invariant (Invariant measures of a transient walk)
Let $0 < p < 1$ with $p \ne \frac12$, and let $q = 1 - p$. The walk on $\mathbb{Z}$ with $P(x, x + 1) = p$ and $P(x, x - 1) = q$ is transient. Both $\lambda_1(x) = 1$ and $\lambda_2(x) = (p/q)^x$ are invariant measures, and neither is a multiple of the other.
:::

::: proof
Write $X_n = X_0 + \xi_1 + \cdots + \xi_n$ with i.i.d. steps $\xi_k = \pm 1$ of the mean $p - q \ne 0$. By the strong law (@thm:slaw-kolmogorov), $X_n / n \to p - q$ almost surely. So $\lvert X_n \rvert \to \infty$, and the walk visits $0$ finitely often. By @prop:markov-returns-geometric, the state $0$ is transient, and so is each state. At $y$ the sum in @eq:cmc-invariant is $\lambda(y - 1) p + \lambda(y + 1) q$. For $\lambda_1$ it is $p + q = 1$. For $\lambda_2$ it is $(p/q)^{y} (q + p) = (p/q)^y$. The ratio $\lambda_2 / \lambda_1$ is not constant, since $p \ne q$.
:::

::: lean prop:cmc-transient-invariant
:::

For $p = \frac12$ the two measures agree, and the walk is recurrent (@thm:polya-recurrence). By @thm:cmc-invariant-measure the counting measure is then its only invariant measure up to a factor, and $\mu_0(y) = 1$ for each $y$. An excursion of the simple random walk from $0$ visits each state $y$ once on average, however far $y$ is.

::: check chk:cmc-invariant
1. Find all invariant measures of the rain chain @eq:cmc-rain-chain.
2. Show that the walk on $\mathbb{Z}$ with $p = \frac12$ has no stationary law.
3. A chain on $\mathbb{N}$ moves from each $k$ to $k + 1$ with the probability $1$. Show that it has no invariant measure.
:::
