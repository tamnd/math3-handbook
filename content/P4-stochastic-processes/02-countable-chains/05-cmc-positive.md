---
title: Positive and null recurrence
---

A recurrent state comes back with the probability $1$, but the mean time to come back can be infinite. P1 called a recurrent state positive recurrent when its mean return time $m_x$ is finite (@def:positive-recurrent). The other case gets its own name here, since on a countable set it happens to chains as simple as the walk on $\mathbb{Z}$.

::: definition def:cmc-null-recurrent (Null recurrent state)
A recurrent state $x$ is a **null recurrent state** if $m_x = \mathbb{E}_x[\tau_x^+] = \infty$.
:::

::: lean def:cmc-null-recurrent
:::

By @eq:cmc-visit-fraction a null recurrent state is visited infinitely often, but at a rate that tends to $0$. The theorem of this section ties positive recurrence to stationary laws.

::: theorem thm:cmc-positive-recurrence (Stationary laws and positive recurrence) {lean="none: the proof needs recurrence theory and the strong Markov property for chains, which Mathlib does not have"}
Let $P$ be irreducible. The following are equivalent.

1. Some state is positive recurrent.
2. Every state is positive recurrent.
3. $P$ has a stationary law.

In this case the stationary law $\pi$ is unique, and
$$ \pi(x) = \frac{1}{m_x} \quad \text{for each } x \in S . $$ {#eq:cmc-kac}
:::

::: proof
Let $x$ be positive recurrent. By @prop:markov-recurrence-class all states are recurrent. By @thm:cmc-invariant-measure $\mu_x$ is invariant, and by @eq:cmc-excursion-mass its total mass is $m_x < \infty$. So $\mu_x / m_x$ is a stationary law, and 1 implies 3.

Let $\pi$ be a stationary law. Suppose first that the chain is transient. For all $x$ and $y$, the first passage decomposition (@eq:mkv-first-passage) gives $\sum_n P^n(x, y) \le 1 + \sum_n P^n(y, y)$, which is finite by @thm:recurrence-criterion. So $P^n(x, y) \to 0$ as $n \to \infty$. In $\pi(y) = \sum_x \pi(x) P^n(x, y)$ each term is at most $\pi(x)$, and $\sum_x \pi(x) = 1$. By dominated convergence for sums, $\pi(y) = 0$ for each $y$, which is impossible. So the chain is recurrent. Fix $x$. By @thm:cmc-invariant-measure, $\pi = \pi(x) \mu_x$ with $\pi(x) > 0$. Sum over $S$ with @eq:cmc-excursion-mass: $1 = \pi(x) m_x$. So $m_x = 1/\pi(x) < \infty$ for each $x$, and 3 implies 2. The same identity gives @eq:cmc-kac and the uniqueness. Statement 2 implies statement 1 at once.
:::

The formula @eq:cmc-kac is **Kac's formula**: the mean return time to a state is the inverse of its stationary probability. P1 proved it for finite chains (@thm:stationary-exists-unique). For the rain chain it gives $m_{\text{wet}} = 1343/269 \approx 4.993$, as @ex:cmc-rain-excursions computed from the excursions, and $m_{\text{dry}} = 1343/1074 \approx 1.2505$.

By @thm:cmc-positive-recurrence, positive recurrence is a class property, and so is null recurrence. So an irreducible chain is of exactly one of three kinds: transient, null recurrent or positive recurrent. The theorem also gives a test. An irreducible recurrent chain is positive recurrent exactly when an invariant measure has a finite total mass, since all its invariant measures are multiples of one (@thm:cmc-invariant-measure).

## The simple random walk

For the simple random walk on $\mathbb{Z}$ the invariant measure $\lambda(x) = 1$ has an infinite total mass, so the walk is null recurrent, as in @ex:markov-walk-null. The tail of the return time shows how slowly it comes back.

::: proposition prop:cmc-srw-null (The return time of the walk on Z) {lean="none: this library has not stated the null recurrence and the law of the return time yet"}
For the simple random walk on $\mathbb{Z}$ and each $n \ge 1$,
$$ \mathbb{P}_0(\tau_0^+ > 2n) = \binom{2n}{n} 4^{-n} , \qquad \frac{1}{2 \sqrt{n}} \le \binom{2n}{n} 4^{-n} \le \frac{1}{\sqrt{2n + 1}} . $$ {#eq:cmc-srw-tail}
In particular $m_0 = \infty$, and $0$ is null recurrent.
:::

::: proof
Let $u_n = P^{2n}(0, 0) = \binom{2n}{n} 4^{-n}$ and $g_n = \mathbb{P}_0(\tau_0^+ = 2n)$. The return time is even, and the first passage decomposition (@eq:mkv-first-passage) reads $u_n = \sum_{m=1}^{n} g_m u_{n-m}$ for $n \ge 1$. With $U(s) = \sum_{n \ge 0} u_n s^n$ and $G(s) = \sum_{n \ge 1} g_n s^n$ for $0 \le s < 1$, this says $U = 1 + G U$. Newton's binomial series gives $\binom{2n}{n} 4^{-n} = (-1)^n \binom{-1/2}{n}$, so $U(s) = (1 - s)^{-1/2}$ and $G(s) = 1 - (1 - s)^{1/2}$. Let $t_n = \mathbb{P}_0(\tau_0^+ > 2n) = 1 - g_1 - \cdots - g_n$. Then
$$ \sum_{n \ge 0} t_n s^n = \frac{1 - G(s)}{1 - s} = (1 - s)^{-1/2} = U(s) , $$
and the coefficients agree: $t_n = u_n$.

For the bounds write $u_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$. Since $(2k - 1)(2k + 1) \le (2k)^2$, each factor of $u_n^2$ satisfies $\big(\frac{2k - 1}{2k}\big)^2 \le \frac{2k - 1}{2k + 1}$, and the product of the right sides telescopes to $\frac{1}{2n + 1}$. Since $(2k - 1)^2 \ge 2k (2k - 2)$, each factor with $k \ge 2$ is at least $\frac{2k - 2}{2k} = \frac{k - 1}{k}$, and the factor with $k = 1$ is $\frac14$. So $u_n^2 \ge \frac14 \cdot \frac1n$. In particular $\mathbb{P}_0(\tau_0^+ = \infty) = \lim_n t_n = \lim_n u_n = 0$, so $0$ is recurrent. Finally $m_0 = \sum_{k \ge 0} \mathbb{P}_0(\tau_0^+ > k) \ge \sum_{n \ge 1} \frac{1}{2\sqrt{n}} = \infty$.
:::

Stirling's formula gives $\binom{2n}{n} 4^{-n} \sim 1/\sqrt{\pi n}$ (@fig:cmc-return-tail). So the walk is still away from $0$ after $2n$ steps with the probability about $1/\sqrt{\pi n}$. Half of the excursions are back by the time $2$, but about one in $56$ is still away after $2000$ steps.

::: figure fig:cmc-return-tail {fig=p4-cmc-return-tail width=1.0}
The tail $\mathbb{P}_0(\tau_0^+ > 2n)$ of the return time of the simple random walk, on log scales. The line is the exact value $\binom{2n}{n} 4^{-n}$, which for large $n$ approaches $1/\sqrt{\pi n}$, a line with the slope $-\frac12$. The dots are the fractions of $10^5$ excursions from numpy seed $6$ that last longer than $2n$.
:::

## Birth and death chains

A birth and death chain on $\mathbb{N}$ moves at each step by at most $1$. It has
$$ P(k, k + 1) = p_k , \qquad P(k, k - 1) = q_k , \qquad P(k, k) = 1 - p_k - q_k , $$ {#eq:cmc-birth-death}
with $q_0 = 0$, $p_k > 0$ for $k \ge 0$, $q_k > 0$ for $k \ge 1$ and $p_k + q_k \le 1$ for all $k$ (@fig:cmc-birth-death). It is irreducible. The reflected walk @eq:cmc-reflected-walk is the case $p_k = p$, $q_k = 1 - p$. P3 found the stationary laws of the same chains in continuous time (@prop:mkv-birth-death-stationary).

::: figure fig:cmc-birth-death {fig=p4-cmc-birth-death width=1.0}
A birth and death chain on $\mathbb{N}$. From $k$ it steps up with the probability $p_k$, down with the probability $q_k$, and stays with the probability $r_k = 1 - p_k - q_k$.
:::

::: proposition prop:cmc-birth-death (Positive recurrence of birth and death chains) {lean="none: this library has not stated the part on positive recurrence yet"}
Let $w_0 = 1$ and $w_k = \prod_{j=1}^{k} p_{j-1} / q_j$ for $k \ge 1$. Then $w$ is an invariant measure of @eq:cmc-birth-death. The chain is positive recurrent if and only if $\sum_k w_k < \infty$, and then $\pi(k) = w_k / \sum_j w_j$.
:::

::: proof
By the definition, $w_k p_k = w_{k+1} q_{k+1}$ for each $k \ge 0$. At $y \ge 1$ the sum in @eq:cmc-invariant is
$$ w_{y-1} p_{y-1} + w_y (1 - p_y - q_y) + w_{y+1} q_{y+1} = w_y q_y + w_y (1 - p_y - q_y) + w_y p_y = w_y , $$
and at $y = 0$ it is $w_0 (1 - p_0) + w_1 q_1 = w_0$. So $w$ is invariant. If $\sum_k w_k < \infty$, then $w / \sum_k w_k$ is a stationary law, and the chain is positive recurrent by @thm:cmc-positive-recurrence. Conversely, let the chain be positive recurrent with the stationary law $\pi$. It is recurrent, so by @thm:cmc-invariant-measure $w = c \pi$ for some $c > 0$, and $\sum_k w_k = c$.
:::

For the reflected walk $w_k = r^k$ with $r = p/(1 - p)$. So it is positive recurrent exactly when $p < \frac12$, with $\pi(k) = (1 - r) r^k$, which is $\frac13 (\frac23)^k$ for $p = 0.4$. By @eq:cmc-kac, $m_0 = 1/(1 - r) = (1 - p)/(1 - 2p)$, as @eq:cmc-reflected-m0 found from the excursions.

When the sum of the $w_k$ has no closed form, we cut it at a state $K$. If $p_k / q_{k+1} \le r < 1$ for each $k \ge K$, then $w_{k+1} \le r \, w_k$ there, and the tail $\sum_{k > K} w_k$ is at most $T = w_K r / (1 - r)$. Let $W = w_0 + \cdots + w_K$, and let $\pi_K$ be the law $w_k / W$ on $\{0, \ldots, K\}$. Then $\pi_K \ge \pi$ on $\{0, \ldots, K\}$, and the total variation distance is $d_{TV}(\pi_K, \pi) = 1 - W / \sum_j w_j \le T / (W + T)$.

::: algorithm alg:cmc-stationary-truncated (The stationary law of a birth and death chain, truncated)
```go file=examples/P4/chains/chains.go region=stationary-truncated
// StationaryTruncated returns the stationary law of the birth and death chain on {0, 1, 2, ...} with the up
// probabilities p(k) and the down probabilities q(k), cut at the state K, and a bound on its total variation
// distance from the true law. The caller gives r < 1 with p(k) / q(k+1) <= r for each k >= K. The weights are
// w_0 = 1 and w_k = w_{k-1} p(k-1) / q(k); their tail beyond K is at most T = w_K r / (1 - r), and the distance is
// at most T / (W + T), where W = w_0 + ... + w_K.
func StationaryTruncated(p, q func(k int) float64, K int, r float64) (pi []float64, bound float64) {
    w := make([]float64, K+1)
    w[0] = 1
    W := 1.0
    for k := 1; k <= K; k++ {
        w[k] = w[k-1] * p(k-1) / q(k)
        W += w[k]
    }
    for k := range w {
        w[k] /= W
    }
    T := w[K] * W * r / (1 - r)
    return w, T / (W + T)
}
```
:::

::: lean alg:cmc-stationary-truncated
:::

::: example ex:cmc-birth-death-truncated (A chain that is pulled back)
Let $p_k = 1/(k + 2)$ for $k \ge 0$ and $q_k = \frac12$ for $k \ge 1$. Then $w_k = 2^k / (k + 1)!$, and $\sum_k w_k = (e^2 - 1)/2$, so $\pi(0) = 2/(e^2 - 1) \approx 0.31304$. For $k \ge 10$ we have $p_k / q_{k+1} = 2/(k + 2) \le \frac16$. With $K = 10$ and $r = \frac16$, `StationaryTruncated` gives $\pi_K(0) \approx 0.31304$, and the bound on the distance is below $2 \cdot 10^{-6}$. For the reflected walk with $p = 0.4$ and $r = \frac23$ the bound is $(\frac23)^{K+1}$, which is the exact distance.
:::

::: check chk:cmc-positive
1. Use @eq:cmc-kac to find the mean return time to $0$ of the reflected walk with $p = 0.25$.
2. Let $p_k = p$ and $q_k = q$ for $k \ge 1$, with $p_0 = p$ and $p + q \le 1$. For which $p$ and $q$ is the chain @eq:cmc-birth-death positive recurrent?
3. From @eq:cmc-srw-tail, give an upper bound for $\mathbb{P}_0(\tau_0^+ > 200)$ for the simple random walk.
:::
