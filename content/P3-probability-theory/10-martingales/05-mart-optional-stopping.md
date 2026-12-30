---
title: The optional stopping theorem
---

A martingale keeps its mean at each fixed time. The **optional stopping theorem** says that it also keeps it at a stopping time, if nothing is unbounded. Some condition is needed: the walk stopped at its first visit to $1$ has the value $1$ there, although it starts at $0$.

## The theorem

::: theorem thm:mart-optional-stopping (Optional stopping theorem)
Let $(X_n)$ be a submartingale and $\tau$ a stopping time.

1. Bounded times: if $\sigma$ is a stopping time with $\tau \le \sigma \le N$ for a constant $N$, then $\mathbb{E}[X_\sigma \mid \mathcal{F}_\tau] \ge X_\tau$, and so $\mathbb{E}[X_\sigma] \ge \mathbb{E}[X_\tau] \ge \mathbb{E}[X_0]$.
2. Unbounded times: $X_\tau$ is integrable and $\mathbb{E}[X_\tau] \ge \mathbb{E}[X_0]$ in each of these cases.
   - (a) $\mathbb{E}[\tau] < \infty$, and $\lvert X_n - X_{n-1} \rvert \le c$ for each $n \ge 1$ and a constant $c$.
   - (b) $\tau < \infty$ almost surely, and $\lvert X_{\tau \wedge n} \rvert \le K$ for each $n$ and a constant $K$.

For a supermartingale the inequalities turn around. For a martingale they are equalities: $\mathbb{E}[X_\sigma \mid \mathcal{F}_\tau] = X_\tau$ in part 1, and $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$ in part 2.
:::

::: proof
1. First the means. Let $\pi \le \sigma \le N$ be stopping times, and $H_k = \mathbf{1}\{\pi < k \le \sigma\} = \mathbf{1}\{\pi \le k - 1\} - \mathbf{1}\{\sigma \le k - 1\}$, which is predictable and in $[0, 1]$. The sum $\sum_{k=1}^N H_k (X_k - X_{k-1})$ telescopes to $X_\sigma - X_\pi$. By @thm:mart-transform, $\mathbb{E}[X_\sigma - X_\pi] = \mathbb{E}[(H \cdot X)_N] \ge \mathbb{E}[(H \cdot X)_0] = 0$. The variables $X_\pi$ and $X_\sigma$ are integrable, since $\lvert X_\pi \rvert \le \sum_{k \le N} \lvert X_k \rvert$.

Now the conditional form. $X_\tau$ is $\mathcal{F}_\tau$-measurable by @prop:mart-stopping-rules. Let $A \in \mathcal{F}_\tau$, and let $\pi = \tau$ on $A$ and $\pi = \sigma$ on $A^c$. Then
$$ \{\pi \le n\} = \big(A \cap \{\tau \le n\}\big) \cup \big(A^c \cap \{\sigma \le n\}\big) \in \mathcal{F}_n , $$
since $A \in \mathcal{F}_\tau$ and $A^c \in \mathcal{F}_\tau \subseteq \mathcal{F}_\sigma$. So $\pi$ is a stopping time with $\pi \le \sigma \le N$, and $\mathbb{E}[X_\sigma - X_\pi] \ge 0$. But $X_\sigma - X_\pi = (X_\sigma - X_\tau) \mathbf{1}_A$. So $\mathbb{E}[X_\sigma \mathbf{1}_A] \ge \mathbb{E}[X_\tau \mathbf{1}_A]$ for each $A \in \mathcal{F}_\tau$. Let $Y = \mathbb{E}[X_\sigma \mid \mathcal{F}_\tau]$ and take $A = \{Y < X_\tau\}$. Then $\mathbb{E}[(Y - X_\tau) \mathbf{1}_A] \ge 0$, and the variable under the mean is $< 0$ on $A$. So $\mathbb{P}(A) = 0$. Part 1 for the pair $0 \le \tau$ gives $\mathbb{E}[X_\tau] \ge \mathbb{E}[X_0]$.

2. In both cases $\tau < \infty$ almost surely, so $X_{\tau \wedge n} \to X_\tau$ almost surely. By part 1 with the bounded times $0 \le \tau \wedge n$, $\mathbb{E}[X_{\tau \wedge n}] \ge \mathbb{E}[X_0]$. In case (a),
$$ \lvert X_{\tau \wedge n} \rvert \le \lvert X_0 \rvert + \sum_{k=1}^{\tau \wedge n} \lvert X_k - X_{k-1} \rvert \le \lvert X_0 \rvert + c \tau , $$
and the right side is integrable. In case (b) the bound is $K$. In both cases dominated convergence (N6, @thm:mct-dominated) gives $\mathbb{E}[X_\tau] = \lim_n \mathbb{E}[X_{\tau \wedge n}] \ge \mathbb{E}[X_0]$, and the dominating variable makes $X_\tau$ integrable. For a supermartingale apply the theorem to $-X$, and for a martingale to $X$ and $-X$.
:::

::: lean thm:mart-optional-stopping
:::

For the walk stopped at its first visit to $1$, (a) fails since $\mathbb{E}[\tau] = \infty$, and (b) fails since the stopped walk has no lower bound. Both conditions make $(X_{\tau \wedge n})$ uniformly integrable (@prop:pexp-bounded-lp-ui), and Chapter 11 shows that this condition suffices. The method is: find a martingale that contains the unknown, check a condition, and solve $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$.

## The gambler's ruin

A walk starts at $i \in \{0, \ldots, N\}$, and its steps $\xi_k$ are independent, $+1$ with probability $p$ and $-1$ with probability $q = 1 - p$. Let $\tau$ be the first time the walk $S_n = i + \xi_1 + \cdots + \xi_n$ is $0$ or $N$. Let $r_i = \mathbb{P}(S_\tau = 0)$ and $k_i = \mathbb{E}[\tau]$. P1, @prop:gamblers-ruin found both by first-step analysis. Four martingales give them without recurrences.

::: proposition prop:mart-gambler-ruin (Ruin by martingales) {lean="none: this library has not defined the model of the gambler's ruin yet, a walk that stops at the two ends"}
In the gambler's ruin with $0 < p < 1$, $\mathbb{E}[\tau] < \infty$, and with $\rho = q/p$:

1. if $p = \frac12$, then $r_i = 1 - \frac{i}{N}$ and $k_i = i(N - i)$;
2. if $p \ne \frac12$, then $r_i = \dfrac{\rho^i - \rho^N}{1 - \rho^N}$ and $k_i = \dfrac{N(1 - r_i) - i}{p - q}$.
:::

::: proof
From each point of $(0, N)$, $N$ up-steps in a row end the game. So $\mathbb{P}(\tau > mN) \le (1 - p^N)^m$, and $\mathbb{E}[\tau] = \sum_{n \ge 0} \mathbb{P}(\tau > n) \le N \sum_{m \ge 0} (1 - p^N)^m < \infty$. The stopped walk stays in $[0, N]$, and $S_\tau$ is $0$ or $N$.

1. $S_n$ is a martingale (@prop:mart-examples, part 1), and the stopped walk is bounded. Condition (b) gives $i = \mathbb{E}[S_\tau] = N(1 - r_i)$. Next, $S_n^2 - n$ is a martingale (part 2, shifted by the constant start $i$). By part 1 of @thm:mart-optional-stopping, $\mathbb{E}[S_{\tau \wedge n}^2] = i^2 + \mathbb{E}[\tau \wedge n]$. As $n \to \infty$, monotone convergence on the right and bounded convergence on the left give $\mathbb{E}[S_\tau^2] = i^2 + \mathbb{E}[\tau]$. So $k_i = N^2(1 - r_i) - i^2 = Ni - i^2$.

2. $\mathbb{E}[\rho^{\xi_k}] = p \frac{q}{p} + q \frac{p}{q} = 1$, so $\rho^{S_n} = \rho^i \prod_{k \le n} \rho^{\xi_k}$ is a martingale (part 3 of @prop:mart-examples). Stopped, it lies between $\min(1, \rho^N)$ and $\max(1, \rho^N)$. Condition (b) gives $\rho^i = r_i + (1 - r_i) \rho^N$, which is the formula for $r_i$. Next, $S_n - (p - q) n$ is a martingale with increments bounded by $2$, and $\mathbb{E}[\tau] < \infty$. Condition (a) gives $i = \mathbb{E}[S_\tau] - (p - q)\mathbb{E}[\tau] = N(1 - r_i) - (p - q) k_i$.
:::

The formulas agree with P1, @prop:gamblers-ruin. The Go functions `RuinProb` and `MeanDuration` compute them, and the test checks them against the linear equations of first-step analysis. `SimulateRuin` plays $200\,000$ games with seed $2$ from $i = 10$, with $N = 20$.

| $p$ | $r_{10}$ | simulated | $k_{10}$ | simulated |
| --- | --- | --- | --- | --- |
| $0.50$ | $0.5000$ | $0.5016$ | $100.00$ | $99.84$ |
| $0.49$ | $0.5987$ | $0.6003$ | $98.70$ | $98.49$ |
| $0.45$ | $0.8815$ | $0.8823$ | $76.30$ | $76.24$ |

A bias of $0.01$ raises the ruin probability from $\frac12$ to $0.60$. @fig:mart-ruin shows all starts.

::: figure fig:mart-ruin {fig=p3-mart-ruin width=1.0 panels=2}
The gambler's ruin with $N = 20$ for $p = 0.5$, $0.49$ and $0.45$. (a) The ruin probability $r_i$ against the start $i$. (b) The mean duration $k_i$, in units of $100$. The curves are the formulas of @prop:mart-gambler-ruin, and the dots are simulations of $2000$ games from each even start, with numpy seed $2$.
:::

## Waiting for a word

Monkeys type independent letters, each uniform on an alphabet of $m$ letters. Let $\tau$ be the first time at which the last $L$ letters form a given word $w = w_1 \cdots w_L$. A casino of gamblers finds $\mathbb{E}[\tau]$. Call $j \in \{1, \ldots, L\}$ an overlap of $w$ when the first $j$ letters of $w$ are its last $j$ letters, $w_1 \cdots w_j = w_{L-j+1} \cdots w_L$. The length $L$ is always an overlap.

::: proposition prop:mart-abracadabra (The waiting time of a word) {lean="none: this library has not defined the casino of gamblers who bet on the letters of the word yet"}
$\mathbb{E}[\tau] = \sum_j m^j$, where the sum runs over the overlaps $j$ of $w$.
:::

::: proof
Before letter $n$, a new gambler arrives with $1$ and bets it at fair odds on letter $n$ being $w_1$: he then has $m$ or $0$. If he wins, he bets all on letter $n + 1$ being $w_2$, and so on, until he loses or has bet on all $L$ letters. His fortune is a product of independent factors of mean $1$, so it is a martingale.

Let $M_n$ be the sum of the fortunes after letter $n$ minus the $n$ units the gamblers brought, a martingale with $M_0 = 0$. At most $L$ gamblers are active at each time, each with at most $m^L$, so $\lvert M_n - M_{n-1} \rvert \le 1 + L m^L$. The letters in the disjoint blocks $\{kL + 1, \ldots, kL + L\}$ spell $w$ with probability $m^{-L}$ each, independently, so $\mathbb{P}(\tau > kL) \le (1 - m^{-L})^k$ and $\mathbb{E}[\tau] < \infty$. Condition (a) of @thm:mart-optional-stopping gives $\mathbb{E}[M_\tau] = 0$.

At time $\tau$ no gambler has finished earlier, since $\tau$ is the first appearance of $w$. The gambler who arrived before letter $\tau - j + 1$ has seen the last $j$ letters of $w$. He holds $m^j$ if they are the first $j$ letters of $w$, and $0$ otherwise. All earlier gamblers have $0$. So $M_\tau = \sum_j m^j - \tau$, with the sum over the overlaps, and $\mathbb{E}[\tau] = \sum_j m^j$.
:::

For ABRACADABRA on $26$ letters, the overlaps are $1$, $4$ and $11$, as @fig:mart-abracadabra shows. So the mean waiting time is $26^{11} + 26^4 + 26 = 3\,670\,344\,487\,444\,778$, a little more than $26^{11}$. For a fair coin, the Go function `WaitingTime` of @alg:mart-waiting-word gives the exact means, and `SimulateWaiting` estimates them from $200\,000$ runs with seed $3$.

| word | HT | HH | HTH | HHH | HTHT |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{E}[\tau]$ | $4$ | $6$ | $10$ | $14$ | $20$ |
| simulated | $3.994$ | $6.012$ | $9.994$ | $13.976$ | $19.977$ |

HH and HT are equally likely at each place, but HH takes longer. Its appearances cluster, since after HH the next letter gives HH again with probability $\frac12$. Both words appear equally often in the long run, so the clusters of HH leave longer gaps.

::: figure fig:mart-abracadabra {fig=p3-mart-abracadabra width=1.0}
The word ABRACADABRA at the moment $\tau$ of its first appearance, with the times $\tau - 10, \ldots, \tau$ under the letters. The brackets mark the three gamblers who still hold money. The one who arrived before the first letter holds $26^{11}$, the one before the second ABRA holds $26^4$, and the one before the last A holds $26$.
:::

::: algorithm alg:mart-waiting-word (The waiting time of a word) {lean="none: checked by the Go tests"}
```go file=examples/P3/martingale/martingale.go region=waiting-word
// Overlaps returns the lengths j = 1, ..., len(w) for which the first j letters
// of w equal its last j letters. The length len(w) is always one of them.
func Overlaps(w string) []int {
    var out []int
    for j := 1; j <= len(w); j++ {
        if w[:j] == w[len(w)-j:] {
            out = append(out, j)
        }
    }
    return out
}

// WaitingTime returns the mean number of letters until the word w first
// appears in a sequence of independent letters, uniform on an alphabet of m
// letters. By the casino of gamblers it is the sum of m^j over the overlaps j.
func WaitingTime(w string, m uint64) uint64 {
    var t uint64
    for _, j := range Overlaps(w) {
        p := uint64(1)
        for range j {
            p *= m
        }
        t += p
    }
    return t
}
```
:::

::: check chk:mart-optional-stopping
1. For the fair walk from $0$ and $\tau$ the first time at $-a$ or $b$, with $a, b > 0$ integers, find $\mathbb{P}(S_\tau = b)$ and $\mathbb{E}[\tau]$.
2. Find the mean waiting time for HTTH and for HHTT with a fair coin.
3. Which conditions of @thm:mart-optional-stopping does the doubling strategy without a bound violate?
:::
