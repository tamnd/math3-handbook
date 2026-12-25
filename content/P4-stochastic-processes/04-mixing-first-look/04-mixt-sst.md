---
title: Strong stationary times
---

At the time $\tau$ in @fig:mixt-hypercube each bit of the state has been replaced by a fair one. So the state is not only close to uniform, it is exactly uniform, whatever the start was and whatever the value of $\tau$ is. Such a time is even better than a coupling.

To use random choices that the path $(X_t)$ does not show, we let the chain live with a [[filtration]] $(\mathcal{F}_t)$. The process $(X_t)$ is a chain with respect to $(\mathcal{F}_t)$ if $X_t$ is $\mathcal{F}_t$-measurable and
$$ \mathbb{P}(X_{t + 1} = y \mid \mathcal{F}_t) = P(X_t, y) \quad \text{almost surely, for all } t \text{ and } y . $$ {#eq:mixt-filtration}
On the hypercube $\mathcal{F}_t$ contains the coordinates and the bits of the first $t$ steps.

::: definition def:mixt-sst (Strong stationary time)
Let $(X_t)$ be a chain with respect to $(\mathcal{F}_t)$ from the start $x$. A [[stopping-time|stopping time]] $\tau$ for $(\mathcal{F}_t)$ is a **strong stationary time** if $\mathbb{P}_x(\tau < \infty) = 1$ and
$$ \mathbb{P}_x(\tau = t, \, X_t = y) = \mathbb{P}_x(\tau = t) \, \pi(y) \qquad \text{for all } t \ge 0 \text{ and } y \in S . $$ {#eq:mixt-sst}
:::

::: lean def:mixt-sst
:::

The condition says two things: the state $X_\tau$ has the law $\pi$, and it is independent of $\tau$. Both are needed. The bound comes in a stronger form than for couplings, with a new distance.

::: definition def:mixt-separation (Separation distance)
The **separation distance** of the chain at the time $t$ is
$$ s(t) = \max_{x, y \in S} \Big( 1 - \frac{P^t(x, y)}{\pi(y)} \Big) . $$
:::

::: lean def:mixt-separation
:::

So $s(t) \le \varepsilon$ means that $P^t(x, y) \ge (1 - \varepsilon) \pi(y)$ for all $x$ and $y$. No state has much less than its share. Separation is a stricter measure than total variation: if one state cannot be reached in $t$ steps, then $s(t) = 1$, although $d(t)$ may be small.

::: theorem thm:mixt-sst-bound (The strong stationary time bound) {lean="none: this library has not stated the bound by strong stationary times yet"}
Suppose that for each start $x$ there is a strong stationary time $\tau_x$. Then for each $t \ge 0$
$$ d(t) \le s(t) \le \max_{x \in S} \mathbb{P}_x(\tau_x > t) . $$
:::

::: proof
*The second inequality.* Let $\tau = \tau_x$. First we show that the state stays stationary after $\tau$, so that for $r \le t$
$$ \mathbb{P}_x(\tau = r, \, X_t = y) = \mathbb{P}_x(\tau = r) \, \pi(y) . $$ {#eq:mixt-after-tau}
The event $\{\tau = r, X_r = z\}$ is in $\mathcal{F}_r$. So by @eq:mixt-filtration, used $t - r$ times, the left side is $\sum_z \mathbb{P}_x(\tau = r, X_r = z) P^{t - r}(z, y)$. By @eq:mixt-sst this equals $\mathbb{P}_x(\tau = r) \sum_z \pi(z) P^{t - r}(z, y) = \mathbb{P}_x(\tau = r) \, \pi(y)$. Sum @eq:mixt-after-tau over $r \le t$:
$$ P^t(x, y) \ge \mathbb{P}_x(\tau \le t, \, X_t = y) = \mathbb{P}_x(\tau \le t) \, \pi(y) . $$ {#eq:mixt-sst-lower}
Divide by $\pi(y)$. Then $1 - P^t(x, y)/\pi(y) \le \mathbb{P}_x(\tau > t)$.

*The first inequality.* By @eq:mixt-tv,
$$ d_{TV}(P^t(x, \cdot), \pi) = \sum_y \pi(y) \Big( 1 - \frac{P^t(x, y)}{\pi(y)} \Big)^+ \le s(t) , $$
since $s(t) \ge 0$: the numbers $P^t(x, y)$ and $\pi(y)$ have the same sum over $y$, so some ratio is at most 1.
:::

::: example ex:mixt-cube-sst (The hypercube again)
Let $\tau$ be the time when all coordinates of the lazy walk on $\{0, 1\}^n$ have been picked. Given all the choices of coordinates, $\tau$ is fixed, and the last bits put into the $n$ places are independent and fair. So the state at $\tau$ is uniform, given $\tau$. This is @eq:mixt-sst, and @thm:mixt-sst-bound gives $s(t) \le n(1 - \frac1n)^t$. The bound of @prop:mixt-hypercube holds for the separation distance too.
:::

::: pitfall pit:mixt-hitting-top (A uniform state is not enough)
On the cycle let $U$ be a uniform state, drawn at the time $0$ and independent of the walk, and let $\tau$ be the first time with $X_\tau = U$. Then $X_\tau = U$ is uniform. But $\tau$ is not a strong stationary time: given $\tau = 0$, the state is the start. In general @eq:mixt-sst must be checked for each value of $\tau$.
:::

## Top to random

Take the top card of a deck of $n$ cards and put it back at a uniformly chosen one of the $n$ places, the top included. This top-to-random shuffle is a chain on the $n!$ orders. Each order can be reached, and each order stays with probability $\frac1n$, so the chain is irreducible and aperiodic. The matrix also has column sums 1: an order can come from exactly $n$ orders, one for each place of its last moved card. So the uniform law is stationary.

::: proposition prop:mixt-top-to-random (The top-to-random shuffle) {lean="none: the proof needs the mixing bound by a strong stationary time, which is not in Lean yet"}
Let $B$ be the card that starts at the bottom, and let $\tau$ be one step after the first time that $B$ is on the top. Then $\tau$ is a strong stationary time, with the law of the coupon collector's time for $n$ kinds. Hence
$$ d(t) \le s(t) \le n \Big( 1 - \frac1n \Big)^t \le n e^{-t/n} \qquad \text{and} \qquad t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil n \log n + n \log \frac1\varepsilon \Big\rceil . $$
For $n \ge 4$ also $t_{\mathrm{mix}}(\frac14) > n \log n - 2.4 \, n$.
:::

::: proof
Plan: show that the cards below $B$ are in uniform order at each time, given the history of the place of $B$. For the lower bound, look at the last four cards.

*A strong stationary time.* Let $K_t$ be the number of cards below $B$ at the time $t$, up to the time when $B$ is on the top. Then $K_0 = 0$, and $K$ goes up by 1 or stays. We claim that for each $t$ before $\tau$, given $K_0, \ldots, K_t$ and given the cards above $B$ in their order, all $K_t!$ orders of the cards below $B$ are equally likely. This holds at $t = 0$. In one step the top card is put above or below $B$. If it is put above, then nothing below $B$ changes. If it is put below, with $K_t = k$, then it takes each of the $k + 1$ places below $B$ with the same probability, whatever the order of the $k$ cards is. So the $(k + 1)!$ orders are equally likely.

When $B$ is on the top, $K = n - 1$, and the other $n - 1$ cards are in uniform order, given the time. In the next step $B$ is put at a uniform place, independently of the past. So at the time $\tau$ all $n!$ orders are equally likely, given $\tau$. This is @eq:mixt-sst, with the filtration of the chain itself.

*The law of $\tau$.* With $k$ cards below $B$ and $k \le n - 2$, the top card goes below $B$ with probability $\frac{k + 1}{n}$. So $\tau$ is the sum of independent geometric times with the success probabilities $\frac1n, \frac2n, \ldots, \frac{n - 1}{n}$, and the last step adds 1, a geometric time with the probability $\frac nn$. A collector who has $n - j$ of $n$ kinds waits a geometric time with the probability $\frac jn$ for a new one. So $\tau$ has the law of the collector's time, and the tail bound in the proof of @prop:mixt-hypercube applies.

*The lower bound.* Let $C$ be the card that starts fourth from the bottom, and let $\sigma$ be the first time that $C$ is on the top. Up to $\sigma$ the last four cards of the start have not been moved by hand, so they are still in their first relative order. Under the uniform law this event has the probability $\frac{1}{4!}$. So $d(t) \ge \mathbb{P}(\sigma \ge t) - \frac{1}{24}$. As above, $\sigma$ is a sum of independent geometric times with the probabilities $\frac jn$ for $j = 4, \ldots, n - 1$. Its mean and variance satisfy
$$ \mathbb{E}[\sigma] = \sum_{j = 4}^{n - 1} \frac nj \ge n \log \frac n4 , \qquad \operatorname{Var}(\sigma) \le \sum_{j \ge 4} \frac{n^2}{j^2} \le \frac{n^2}{3} . $$
Let $t \le n \log n - 2.4 n$. Since $\log 4 < 1.4$, the mean of $\sigma$ is larger than $t + n$. By Chebyshev's inequality $\mathbb{P}(\sigma < t) \le \frac13$. So $d(t) \ge 1 - \frac13 - \frac1{24} = \frac58 > \frac14$.
:::

So the shuffle needs about $n \log n$ steps, up to an error of order $n$ (@fig:mixt-top-to-random). For $n = 52$ the bounds are $80 < t_{\mathrm{mix}}(\frac14) \le 278$. @exr:mixt-random-to-top finds the exact distance, and with it the exact value 179. A player who moves one card at a time needs 179 moves to bring the distance to $\frac14$ or less, and the riffle needs 8 shuffles.

::: figure fig:mixt-top-to-random {fig=p4-mixt-top-to-random width=1.0}
A simulated top-to-random shuffle of 8 cards. The columns are the times, with the top of the deck at the top. The card 8, in dark blue, starts at the bottom. The cards below it, in light blue, are in uniform order at each time. The card 8 is on the top at the time 22, so $\tau = 23$.
:::

::: check chk:mixt-sst
1. Does the first time that $B$ is on the top satisfy @eq:mixt-sst?
2. Let $s(t) \le \varepsilon$. Show that $\mathbb{E}_x[f(X_t)] \ge (1 - \varepsilon) \pi(f)$ for each function $f \ge 0$, where $\pi(f) = \sum_y \pi(y) f(y)$.
3. A constant time $\tau = m$ is a strong stationary time for each start. What does this say about $P^m$?
:::
