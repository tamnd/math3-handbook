---
title: Stationary distributions
---

In @fig:n-step the law of the weather after $n$ days settles at $\frac{1}{46}(21, 13, 12)$. A law that the chain keeps once it has it is a stationary law. This section shows that a finite irreducible chain has exactly one, and it connects that law to the mean return times.

::: definition def:stationary-distribution (Stationary distribution)
A law $\pi$ on $S$ is a **stationary distribution**, or stationary law, of the transition matrix $P$ if
$$ \sum_{i \in S} \pi(i) \, P(i, j) = \pi(j) \quad \text{for each } j \in S . $$ {#eq:markov-stationary}
In the row form this is $\pi P = \pi$.
:::

If $X_0$ has the law $\pi$, then $X_1$ has the law $\pi P = \pi$ by @thm:chapman-kolmogorov, and by induction each $X_n$ has the law $\pi$. More is true. By @prop:markov-path, the sequence $X_1, X_2, \dots$ is a chain with the transition matrix $P$ and the initial law $\pi P = \pi$. So it has the same law as $X_0, X_1, \dots$: a chain started from $\pi$ looks the same from each time on. The chain still moves; only its law stays fixed.

Equation @eq:markov-stationary is a balance of flows. Think of $\pi(i)$ as an amount of sand at $i$, and move the fraction $P(i, j)$ of it to $j$ at each step. The sand that arrives at $j$ is $\sum_i \pi(i) P(i, j)$, and the law is stationary when this equals the sand that was there.

::: example ex:markov-weather-stationary (The stationary law of the weather)
For the weather chain the equations @eq:markov-stationary are
$$ \pi_0 = 0.7 \pi_0 + 0.3 \pi_1 + 0.2 \pi_2 , \quad \pi_1 = 0.2 \pi_0 + 0.4 \pi_1 + 0.3 \pi_2 , \quad \pi_2 = 0.1 \pi_0 + 0.3 \pi_1 + 0.5 \pi_2 . $$
The three equations add up to $\pi_0 + \pi_1 + \pi_2 = \pi_0 + \pi_1 + \pi_2$, so one of them follows from the other two. Use the first two and the condition $\pi_0 + \pi_1 + \pi_2 = 1$. The first gives $3 \pi_0 = 3 \pi_1 + 2 \pi_2$, and the second gives $6 \pi_1 = 2 \pi_0 + 3 \pi_2$. Their solution is proportional to $(21, 13, 12)$, so
$$ \pi = \left(\tfrac{21}{46}, \tfrac{13}{46}, \tfrac{12}{46}\right) \approx (0.4565, 0.2826, 0.2609) . $$
Check the third equation: $0.1 \cdot 21 + 0.3 \cdot 13 + 0.5 \cdot 12 = 2.1 + 3.9 + 6 = 12$.
:::

::: example ex:markov-ehrenfest-stationary (The Ehrenfest urns)
For the Ehrenfest chain with $M$ balls, the law $\pi(k) = \binom{M}{k} 2^{-M}$ is stationary. This is the [[binomial-distribution|binomial law]] with the parameters $M$ and $\frac12$ (@def:binomial): each ball is in the left urn with probability $\frac12$, independently. To check @eq:markov-stationary, the state $k$ is reached from $k - 1$ and from $k + 1$:
$$ \binom{M}{k - 1} \frac{M - k + 1}{M} + \binom{M}{k + 1} \frac{k + 1}{M} = \binom{M}{k} \frac{k}{M} + \binom{M}{k} \frac{M - k}{M} = \binom{M}{k} , $$
with the identities $\binom{M}{k-1}(M - k + 1) = \binom{M}{k} k$ and $\binom{M}{k+1}(k + 1) = \binom{M}{k}(M - k)$. For $M = 3$ the law is $\frac18 (1, 3, 3, 1)$.
:::

## Existence and uniqueness

A finite irreducible chain comes back to each state quickly. The next lemma makes this precise. For a state $k$, recall the hitting time $H_k = H_{\{k\}}$ of Section 4 and the return time $T_k$ of Section 5.

::: lemma lem:markov-geometric-tail (Hitting times have geometric tails)
Let the chain be irreducible on a finite set $S$, and let $k$ be a state. There are an integer $m \ge 1$ and a number $\varepsilon > 0$ with $\mathbb{P}_i(H_k > tm) \le (1 - \varepsilon)^t$ for each state $i$ and each $t \ge 0$. In particular, $\mathbb{E}_i[H_k] \le \frac{m}{\varepsilon}$ and $\mathbb{E}_k[T_k] < \infty$.
:::

::: proof
For each $i$ choose $m_i$ with $P^{m_i}(i, k) > 0$. Let $m$ be the largest $m_i$, at least 1, and let $\varepsilon$ be the smallest $P^{m_i}(i, k)$. Then $\mathbb{P}_i(H_k \le m) \ge \mathbb{P}_i(X_{m_i} = k) \ge \varepsilon$ for each $i$. Now induct on $t$. The event $\{H_k > tm\}$ is the disjoint union of the events $A_l = \{H_k > tm, X_{tm} = l\}$, and each $A_l$ depends only on $X_0, \dots, X_{tm}$. Given $A_l$, the chain starts again at $l$ by @prop:markov-restart, and it avoids $k$ for $m$ more steps with probability at most $1 - \varepsilon$. So
$$ \mathbb{P}_i(H_k > (t + 1) m) \le \sum_l \mathbb{P}_i(A_l) (1 - \varepsilon) = \mathbb{P}_i(H_k > tm) (1 - \varepsilon) . $$
By the tail formula, $\mathbb{E}_i[H_k] = \sum_{s \ge 0} \mathbb{P}_i(H_k > s)$. Group the $s$ in blocks of $m$: the block $tm \le s < (t + 1) m$ adds at most $m (1 - \varepsilon)^t$, and the geometric series (@prop:ser-geometric) gives the bound $\frac{m}{\varepsilon}$. Finally, by first step analysis, $\mathbb{E}_k[T_k] = 1 + \sum_j P(k, j) \mathbb{E}_j[H_k] \le 1 + \frac{m}{\varepsilon}$.
:::

::: theorem thm:stationary-exists-unique (Existence and uniqueness of the stationary law)
An irreducible chain on a finite set $S$ has exactly one stationary distribution $\pi$. It has $\pi(k) > 0$ for each $k$, and
$$ \pi(k) = \frac{1}{\mathbb{E}_k[T_k]} . $$ {#eq:markov-kac}
:::

::: proof
Existence. Fix a state $k$, and for each $j$ let $\nu(j)$ be the mean number of visits to $j$ in one excursion from $k$, at the times $0, 1, \dots, T_k - 1$:
$$ \nu(j) = \sum_{n=0}^{\infty} \mathbb{P}_k(X_n = j, \ n < T_k) . $$
Then $\nu(k) = 1$, since the only visit to $k$ before $T_k$ is at the time 0. Also $\sum_j \nu(j) = \sum_n \mathbb{P}_k(T_k > n) = \mathbb{E}_k[T_k]$ by the tail formula, and this is finite by @lem:markov-geometric-tail.

Now count the visits at the times $1, \dots, T_k$ in place of $0, \dots, T_k - 1$. The chain is at $k$ at the times 0 and $T_k$, and at no time in between, so the count does not change for any $j$:
$$ \nu(j) = \sum_{n=1}^{\infty} \mathbb{P}_k(X_n = j, \ n \le T_k) . $$
The event $\{n \le T_k\}$ says that $X_1, \dots, X_{n-1}$ are not $k$. So $\{X_{n-1} = i, \ n \le T_k\}$ depends only on $X_0, \dots, X_{n-1}$, and given it, $X_n = j$ has the probability $P(i, j)$ by @prop:markov-restart. Split by the value $i$ of $X_{n-1}$:
$$ \nu(j) = \sum_{n=1}^{\infty} \sum_i \mathbb{P}_k(X_{n-1} = i, \ n - 1 < T_k) \, P(i, j) = \sum_i \nu(i) \, P(i, j) . $$
So $\pi = \nu / \mathbb{E}_k[T_k]$ is a stationary law, with $\pi(k) = \frac{1}{\mathbb{E}_k[T_k]}$.

Uniqueness. Let $\pi$ be any stationary law, and run the chain with $X_0 \sim \pi$. Fix $k$. For $s \ge 0$ let $b_s = \mathbb{P}_\pi(X_0 \ne k, X_1 \ne k, \dots, X_s \ne k)$, and let $b_{-1} = 1$. For $n \ge 1$,
$$ \mathbb{P}_\pi(X_0 = k, X_1 \ne k, \dots, X_{n-1} \ne k) = \mathbb{P}_\pi(X_1 \ne k, \dots, X_{n-1} \ne k) - b_{n-1} = b_{n-2} - b_{n-1} , $$
where the last step uses that $X_1, X_2, \dots$ has the same law as $X_0, X_1, \dots$. The left side is $\pi(k) \mathbb{P}_k(T_k \ge n)$. Add over $n = 1, \dots, N$; the right side telescopes:
$$ \pi(k) \sum_{n=1}^{N} \mathbb{P}_k(T_k \ge n) = 1 - b_{N-1} . $$
As $N \to \infty$, the left side tends to $\pi(k) \mathbb{E}_k[T_k]$ by the tail formula. On the right, $b_{N-1} \le \sum_i \pi(i) \mathbb{P}_i(H_k > N - 1)$, which tends to 0 by @lem:markov-geometric-tail. So $\pi(k) \mathbb{E}_k[T_k] = 1$ for each $k$. This fixes $\pi$, so the stationary law is unique, and it is the law of the existence part.
:::

The formula @eq:markov-kac is Kac's lemma, after Mark Kac, who proved it in 1947 for general stationary processes [@kac1947]. It turns a law into a time: a state with the stationary probability $\pi(k)$ is visited once every $\frac{1}{\pi(k)}$ steps on average. In the weather chain, a rainy day is followed by the next rainy day after $\frac{46}{12} \approx 3.83$ days on average, and a sunny day by the next sunny day after $\frac{46}{21} \approx 2.19$ days.

::: example ex:markov-ehrenfest-return (Why the gas does not go back)
In the Ehrenfest chain with $M$ balls, the state 0 has $\pi(0) = 2^{-M}$. By @eq:markov-kac, the chain needs $2^M$ steps on average to come back to the state with all balls in the right urn. For $M = 3$ this is 8 steps. For $M = 100$ it is $2^{100} \approx 1.3 \cdot 10^{30}$ steps. The chain is recurrent, so it comes back for sure, but at one step per second the wait is about $4 \cdot 10^{22}$ years. The Ehrenfests used this model to show that a gas can return to an ordered state in theory and still never do so in practice [@ehrenfest1907].
:::

## Computing the stationary law

For a small chain, solve the linear equations @eq:markov-stationary with the condition $\sum_i \pi(i) = 1$, as in @ex:markov-weather-stationary. For a large chain, move a law forward until it stops changing. Section 7 proves that the law converges when the chain is aperiodic.

::: algorithm alg:power-iteration (Power iteration)
Input: a transition matrix $P$ on the states $0, \dots, m - 1$, a tolerance $\delta > 0$, a largest number of steps. Output: an approximation of the stationary law.

1. Let $\mu$ be the uniform law, $\mu(i) = \frac1m$.
2. Repeat:
3. | Compute $\mu' = \mu P$, that is, $\mu'(j) = \sum_i \mu(i) P(i, j)$.
4. | If $\frac12 \sum_j |\mu'(j) - \mu(j)| < \delta$, return $\mu'$.
5. | Set $\mu = \mu'$.
:::

The quantity in step 4 is the distance of Section 7 between two laws. The method `PowerIteration` of the Go package is the algorithm, with `Forward` for step 3.

```go file=examples/P1/markov/markov.go region=power
n := c.N()
mu := make([]float64, n)
for i := range mu {
    mu[i] = 1 / float64(n)
}
for k := 1; k <= maxIter; k++ {
    next := c.Forward(mu)
    if TV(next, mu) < tol {
        return next, k
    }
    mu = next
}
return mu, maxIter
```

For the weather chain with $\delta = 10^{-12}$, the method stops after 35 steps, and its answer agrees with $\frac{1}{46}(21, 13, 12)$ to 11 decimals. The error shrinks by the factor $0.4732$ at each step, the second eigenvalue of Section 2, and $0.4732^{35} \approx 4 \cdot 10^{-12}$.

## Infinite state spaces

On an infinite set $S$ an irreducible chain need not have a stationary law. The simple random walk on $\mathbb{Z}$ has none. Equation @eq:markov-stationary for it reads $\pi(j) = \frac12 \pi(j - 1) + \frac12 \pi(j + 1)$, so $\pi(j + 1) - \pi(j) = \pi(j) - \pi(j - 1)$: the differences are constant, and $\pi(j) = a + bj$. A law is nonnegative for all $j$, so $b = 0$, and then $\sum_j \pi(j)$ is 0 or $\infty$, never 1. The general answer is this: an irreducible chain on a countable set has a stationary law if and only if its states are positive recurrent, and then the law is unique and given by @eq:markov-kac [@norris1997]. The walk on $\mathbb{Z}$ is null recurrent (@ex:markov-walk-null), and this is why it has no stationary law.

::: pitfall pit:markov-stationary-not-limit
A stationary law need not be a limit. The Ehrenfest chain has the stationary law $\frac18(1, 3, 3, 1)$ for $M = 3$, but from the state 0 the law of $X_n$ does not converge: at even times the chain is in $\{0, 2\}$, and at odd times in $\{1, 3\}$. Also, a reducible chain can have many stationary laws. In the chain of @ex:markov-classes, the point mass at 5 is stationary, and so is the uniform law on $\{3, 4\}$.
:::

::: check chk:markov-stationary
1. Find the stationary law of the chain of @ex:markov-three, and the mean return time to the state 1.
2. A two state chain has $P(0, 1) = a$ and $P(1, 0) = b$, with $0 < a, b \le 1$. Find its stationary law.
3. Use @eq:markov-kac to find the mean return time to the state 1 of the Ehrenfest chain with $M = 3$.
:::
