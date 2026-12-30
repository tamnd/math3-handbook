---
title: Chains in continuous time
---

A molecule switches between three forms $1$, $2$ and $3$. In form $1$ it turns into form $2$ at the rate $2$ and into form $3$ at the rate $1$. So it waits an exponential time of rate $3$, by @prop:mkv-superposition, and then it goes to $2$ with the probability $\frac23$ and to $3$ with the probability $\frac13$. The other forms work the same way, with the rates in the rows of
$$ Q = \begin{pmatrix} -3 & 2 & 1 \\ 1 & -2 & 1 \\ 1 & 2 & -3 \end{pmatrix} . $$ {#eq:mkv-q3}
The Go function `Gillespie` runs this rule up to the time $10^4$ with seed $7$. The molecule makes $24\,902$ jumps, and it spends the fractions $0.2513$, $0.5007$ and $0.2480$ of the time in the three forms, close to $\frac14$, $\frac12$ and $\frac14$.

::: definition def:mkv-q-matrix (Q-matrix)
Let $S$ be a countable set. A **Q-matrix** on $S$ is a matrix $Q = (q(x, y))_{x, y \in S}$ with $q(x, y) \ge 0$ for $x \ne y$ and $\sum_y q(x, y) = 0$ for each $x$. The number $q(x) = -q(x, x) = \sum_{y \ne x} q(x, y)$ is the rate of leaving $x$, and it is finite.
:::

::: lean def:mkv-q-matrix
:::

::: definition def:mkv-jump-chain (Jump chain and holding times)
The jump matrix of $Q$ has the entries $\Pi(x, y) = q(x, y) / q(x)$ for $y \ne x$ and $\Pi(x, x) = 0$ when $q(x) > 0$, and $\Pi(x, x) = 1$ when $q(x) = 0$. A Markov chain $(Y_n)$ with the matrix $\Pi$ is a **jump chain** of $Q$. Let $E_1, E_2, \ldots$ be independent with the law $\operatorname{Exp}(1)$, independent of $(Y_n)$. The **holding time** in the state $Y_{n-1}$ is $S_n = E_n / q(Y_{n-1})$, with $S_n = \infty$ when $q(Y_{n-1}) = 0$.
:::

::: lean def:mkv-jump-chain
:::

So $S_n$ has the law $\operatorname{Exp}(q(x))$ given $Y_{n-1} = x$. The jump times are $J_0 = 0$ and $J_n = S_1 + \cdots + S_n$.

::: definition def:mkv-continuous-chain (Markov chain in continuous time)
Let $Q$ be a Q-matrix on a finite set $S$, and let $(Y_n)$ and $(S_n)$ be as in @def:mkv-jump-chain, with $Y_0 \sim \mu$. The process
$$ X_t = Y_n \quad \text{for } J_n \le t < J_{n+1} $$
is the **Markov chain in continuous time** with the Q-matrix $Q$ and the initial law $\mu$.
:::

::: lean def:mkv-continuous-chain
:::

Since $S_n \ge E_n / \max_x q(x)$ and $\sum_n E_n = \infty$ by the strong law, $J_n \to \infty$ and $X_t$ is defined for all $t$. On an infinite set the jumps can pile up before a finite time, and then more care is needed [@norris1997, Chapter 2]. The construction is the algorithm of Gillespie [@gillespie1977].

::: algorithm alg:mkv-gillespie (A chain in continuous time from its Q-matrix) {lean="none: checked by the Go tests"}
```go file=examples/P3/markov/markov.go region=gillespie
// Gillespie runs the chain in continuous time with the Q-matrix q from the
// state x0 up to the time T. In the state x it waits an exponential time of
// rate -q[x][x], then jumps to y with probability q[x][y] / (-q[x][x]). The
// result holds the jump times (from 0) and the states entered at them.
func Gillespie(rng *rand.Rand, q [][]float64, x0 int, T float64) (times []float64, states []int) {
    t, x := 0.0, x0
    times, states = []float64{0}, []int{x0}
    for {
        rate := -q[x][x]
        if rate <= 0 {
            return times, states
        }
        t += rng.ExpFloat64() / rate
        if t > T {
            return times, states
        }
        u := rng.Float64() * rate
        y := -1
        for z, r := range q[x] {
            if z == x || r <= 0 {
                continue
            }
            y = z
            u -= r
            if u < 0 {
                break
            }
        }
        x = y
        times = append(times, t)
        states = append(states, x)
    }
}

```
:::

@fig:mkv-q-matrix draws the chain of @eq:mkv-q3 as a graph and runs it.

::: figure fig:mkv-q-matrix {fig=p3-mkv-q-matrix width=1.0 panels=2}
The chain with the Q-matrix @eq:mkv-q3. (a) The three states with an arrow from $x$ to $y$ for each rate $q(x, y) > 0$. (b) One path from the state $1$ up to the time $5$, from numpy seed $7$. The holding times are exponential, and the jumps follow the jump matrix.
:::

## The matrix exponential

::: theorem thm:mkv-matrix-exponential (Transition probabilities are $e^{tQ}$) {lean="none: this library has not computed the law of the chain built from the jump chain and the holding times yet"}
Let $(X_t)$ be a Markov chain in continuous time with the Q-matrix $Q$ on a finite set $S$. Then
$$ \mathbb{P}_x(X_t = y) = \big(e^{tQ}\big)(x, y) \quad \text{for all } x, y \in S \text{ and } t \ge 0 . $$
So $P(t) = e^{tQ}$ is a stochastic matrix, and $P(s + t) = P(s) P(t)$.
:::

::: proof
Let $p_t(x, y) = \mathbb{P}_x(X_t = y)$. If $q(x) = 0$, then $X_t = x$ for all $t$, and the row $x$ of $Q$ is $0$, so the row $x$ of $e^{tQ}$ is the row of $I$. Let $q(x) > 0$, and split at the first jump $J_1 = E_1 / q(x)$. On $\{J_1 > t\}$, $X_t = x$, and $\mathbb{P}_x(J_1 > t) = e^{-q(x) t}$. After $J_1$, the process is built by the same rule from $(Y_1, Y_2, \ldots)$ and $(E_2, E_3, \ldots)$. By the Markov property of $(Y_n)$ at time $1$ and the independence of the $E_n$, given $Y_1 = z$ it is the chain from $z$, independent of $J_1$. So
$$ p_t(x, y) = e^{-q(x) t} \, \mathbf{1}_{\{x = y\}} + \int_0^t q(x) e^{-q(x) s} \sum_{z \ne x} \Pi(x, z) \, p_{t-s}(z, y) \, ds . $$
Substitute $u = t - s$, use $q(x) \Pi(x, z) = q(x, z)$, and multiply by $e^{q(x) t}$:
$$ e^{q(x) t} p_t(x, y) = \mathbf{1}_{\{x = y\}} + \int_0^t e^{q(x) u} \sum_{z \ne x} q(x, z) \, p_u(z, y) \, du . $$
The integrand is bounded, so the right side is continuous in $t$. So $p_t$ is continuous, the integrand is continuous, and the right side is differentiable. The derivative gives
$$ \frac{d}{dt} p_t(x, y) = -q(x) p_t(x, y) + \sum_{z \ne x} q(x, z) \, p_t(z, y) = \big(Q P(t)\big)(x, y) . $$
So $P'(t) = Q P(t)$ with $P(0) = I$. Then $\frac{d}{dt}\big(e^{-tQ} P(t)\big) = e^{-tQ}\big(-Q P(t) + Q P(t)\big) = 0$, so $e^{-tQ} P(t) = I$ and $P(t) = e^{tQ}$ (A1, Chapter 9). The rows of $P(t)$ are laws, and $e^{(s+t)Q} = e^{sQ} e^{tQ}$.
:::

::: proposition prop:mkv-forward-backward (Forward and backward equations)
On a finite set, $P(t) = e^{tQ}$ satisfies the backward equation $P'(t) = Q P(t)$ and the forward equation $P'(t) = P(t) Q$, with $P(0) = I$. A law $\pi$ satisfies $\pi P(t) = \pi$ for all $t \ge 0$ if and only if $\pi Q = 0$.
:::

::: proof
The series $e^{tQ} = \sum_n t^n Q^n / n!$ can be differentiated term by term, and $Q$ commutes with each $Q^n$, so $P' = QP = PQ$. If $\pi Q = 0$, then $\frac{d}{dt} \pi P(t) = \pi Q P(t) = 0$, so $\pi P(t) = \pi P(0) = \pi$. If $\pi P(t) = \pi$ for all $t$, the derivative at $t = 0$ gives $\pi Q = 0$.
:::

::: lean prop:mkv-forward-backward
:::

The backward equation came from the first jump. The forward equation comes from the last jump before $t$: $\frac{d}{dt} p_t(x, y) = \sum_z p_t(x, z) q(z, y)$, the flow into $y$ minus the flow out of it. Kolmogorov wrote both equations in 1931 [@kolmogorov1931b].

For @eq:mkv-q3, $\pi = (\frac14, \frac12, \frac14)$ solves $\pi Q = 0$. Let $\Pi_\infty$ be the matrix whose three rows equal $\pi$. Then $Q = 4(\Pi_\infty - I)$, and $\Pi_\infty^2 = \Pi_\infty$, so
$$ e^{tQ} = e^{-4t} e^{4t \Pi_\infty} = e^{-4t}\big(I + (e^{4t} - 1) \Pi_\infty\big) = \Pi_\infty + e^{-4t}(I - \Pi_\infty) . $$
For example $\mathbb{P}_1(X_t = 1) = \frac14 + \frac34 e^{-4t}$. The Go function `ExpQ` computes $e^{tQ}$ by scaling and squaring. Its first row is $(0.3515, 0.4323, 0.2162)$ at $t = 0.5$ and $(0.2503, 0.4998, 0.2499)$ at $t = 2$. The function `TransitionAt` runs $10^5$ chains from the state $1$ to the time $0.5$ with seed $8$, and finds the fractions $0.3511$, $0.4335$ and $0.2155$. @fig:mkv-matrix-exponential draws the first row against $t$.

::: figure fig:mkv-matrix-exponential {fig=p3-mkv-matrix-exponential width=0.62}
The first row of $e^{tQ}$ for @eq:mkv-q3, the curves $\mathbb{P}_1(X_t = y)$ for $y = 1, 2, 3$ and $t \le 1.5$. They tend to $\frac14$, $\frac12$ and $\frac14$ at the rate $e^{-4t}$. The dots are the fractions of $4000$ runs of the chain from the state $1$, from numpy seed $8$.
:::

The convergence holds for each finite chain that can go from each state to each other one. Let $Q$ be such a Q-matrix, and let $c = \max_x q(x)$. The matrix $Q + cI$ has no negative entry, and $e^{hQ} = e^{-ch} \sum_n h^n (Q + cI)^n / n!$. So for each $h > 0$ all entries of $P(h)$ are positive. By P1, @thm:stationary-exists-unique and @thm:markov-convergence, the chain $X_0, X_h, X_{2h}, \ldots$ with the matrix $P(h)$ has a unique stationary law $\pi$, and $P(nh) \to \Pi_\infty$, the matrix whose rows equal $\pi$. For $t = nh + s$ with $0 \le s < h$, $P(t) - \Pi_\infty = P(s)\big(P(nh) - \Pi_\infty\big)$, since $P(s) \Pi_\infty = \Pi_\infty$. So $P(t)(x, y) \to \pi(y)$ as $t \to \infty$. Since $P(t)$ and $P(h)$ commute, $\pi P(t)$ is stationary for $P(h)$, so $\pi P(t) = \pi$ and $\pi Q = 0$ by @prop:mkv-forward-backward. Each law with $\pi' Q = 0$ has $\pi' P(h) = \pi'$, so $\pi' = \pi$.

## Birth and death chains

A **birth and death chain** on $S = \{0, 1, 2, \ldots\}$, or on $\{0, \ldots, N\}$, moves only to a neighbour. It has the rates $q(k, k + 1) = \lambda_k$ and $q(k, k - 1) = \mu_k$, with $\mu_0 = 0$, and with $\lambda_N = 0$ on $\{0, \ldots, N\}$. All other rates outside the diagonal are $0$. On an infinite $S$ we write $\pi Q = 0$ for the equations $\sum_x \pi(x) q(x, y) = 0$, each of which has at most three terms.

::: proposition prop:mkv-birth-death-stationary (Stationary laws of birth and death chains)
Let $\mu_k > 0$ for each $k \ge 1$ in $S$. A law $\pi$ on $S$ satisfies $\pi Q = 0$ if and only if
$$ \pi(k) \lambda_k = \pi(k + 1) \mu_{k+1} \quad \text{for each } k \text{ with } k + 1 \in S , $$ {#eq:mkv-detailed-balance}
that is, $\pi(k) = \pi(0) \prod_{j=1}^{k} \lambda_{j-1} / \mu_j$. So there is such a law exactly when $\sum_k \prod_{j=1}^{k} \lambda_{j-1} / \mu_j < \infty$, and then it is unique.
:::

::: proof
The column $0$ of $\pi Q = 0$ reads $-\pi(0) \lambda_0 + \pi(1) \mu_1 = 0$, which is @eq:mkv-detailed-balance for $k = 0$. The column $k \ge 1$ reads
$$ \pi(k - 1) \lambda_{k-1} - \pi(k) (\lambda_k + \mu_k) + \pi(k + 1) \mu_{k+1} = 0 . $$
If @eq:mkv-detailed-balance holds for $k - 1$, the first term cancels $\pi(k) \mu_k$, and what is left is @eq:mkv-detailed-balance for $k$. So by induction $\pi Q = 0$ gives @eq:mkv-detailed-balance. Conversely, @eq:mkv-detailed-balance for $k - 1$ and $k$ gives the column $k$. The product formula follows, and $\pi(0)$ is fixed by $\sum_k \pi(k) = 1$.
:::

::: lean prop:mkv-birth-death-stationary
:::

The equation @eq:mkv-detailed-balance says that the flow from $k$ to $k + 1$ equals the flow back, as in the detailed balance of P1, @def:reversible-chain.

::: check chk:mkv-continuous-time
1. Write the jump matrix of @eq:mkv-q3, and find the mean holding time in each state.
2. From $e^{tQ} = \Pi_\infty + e^{-4t}(I - \Pi_\infty)$, find $\mathbb{P}_1(X_t = 2)$, and check it against the value $0.4323$ at $t = 0.5$.
3. For @eq:mkv-q3, show that $\tilde\pi(x) = \pi(x) q(x) / \sum_z \pi(z) q(z)$ is stationary for the jump matrix. Which fraction of the jumps go to form $2$, and why is it less than $\frac12$?
:::
