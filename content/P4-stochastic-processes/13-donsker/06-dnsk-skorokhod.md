---
title: A walk inside a Brownian path
---

Convergence in law says nothing about a single walk. For statements that hold almost surely we want the walk and the Brownian motion on one probability space, close to each other. So we ask: is there a random time $\tau$ at which $B_\tau$ has the law of a given step $\xi$?

## One step

The answer is simple without a further condition. Draw $\xi$ first, independently of $B$, and wait until $B$ reaches the level $\xi$. But by @prop:ctm-first-passage this time has an infinite mean if $\xi \ne 0$, and it is of no use for a walk. We want a time with the mean $\mathbb{E}[\xi^2]$.

If $\xi$ has only two values $u < 0 < v$ and the mean $0$, the exit time from $(u, v)$ solves the problem. By @prop:brown-exit
$$ \mathbb{P}(B_\tau = u) = \frac{v}{v - u} , \qquad \mathbb{P}(B_\tau = v) = \frac{-u}{v - u} , \qquad \mathbb{E}[\tau] = -uv . $$ {#eq:dnsk-two-levels}
For a general law we draw the two levels at random.

::: theorem thm:dnsk-skorokhod-embedding (Skorokhod embedding) {lean="none: the proof rests on optional stopping and the strong Markov property for Brownian motion, which are not in Lean yet"}
Let $\mu$ be a law on $\mathbb{R}$ with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$.

1. There is a pair $(U, V)$ of random variables with $U < 0 < V$ or $U = V = 0$ such that the following holds. Let $B$ be a Brownian motion independent of $(U, V)$, and let $\tau = \inf\{t \ge 0 : B_t \notin (U, V)\}$. Then $B_\tau$ has the law $\mu$, and $\mathbb{E}[\tau] = \sigma^2$.
2. On some probability space there are a Brownian motion $B$ and random times $0 = \tau_0 \le \tau_1 \le \tau_2 \le \cdots$, finite almost surely, with this property. The pairs $(\tau_k - \tau_{k-1}, \, B_{\tau_k} - B_{\tau_{k-1}})$, $k \ge 1$, are i.i.d., the first component has the mean $\sigma^2$, and the second has the law $\mu$.

The construction of $\tau$ is a **Skorokhod embedding** of $\mu$ into Brownian motion.
:::

::: proof
1. Let $c = \int v^+ \, \mu(dv)$. Since $\mu$ has the mean $0$, also $c = \int u^- \, \mu(du)$, and $c > 0$ since $\sigma^2 > 0$. Let $(U, V)$ be $(0, 0)$ with the probability $\mu(\{0\})$, and on $\{u < 0 < v\}$ let it have the law
$$ \pi(du, dv) = \frac{v - u}{c} \, \mu(du) \, \mu(dv) . $$ {#eq:dnsk-pair-law}
The total mass on this set is $\frac1c \big(c \, \mu(-\infty, 0) + c \, \mu(0, \infty)\big) = 1 - \mu(\{0\})$, so this is a law. If $U = V = 0$, then $\tau = 0$. Otherwise use @eq:dnsk-two-levels for given levels. For a Borel function $f \ge 0$ the factor $v - u$ cancels, and
$$ \mathbb{E}[f(B_\tau)] = f(0) \mu(\{0\}) + \frac1c \int_{u < 0} \int_{v > 0} \big(v f(u) - u f(v)\big) \, \mu(dv) \, \mu(du) = \int f \, d\mu . $$
In the same way
$$ \mathbb{E}[\tau] = \frac1c \int_{u < 0} \int_{v > 0} (v - u)(-uv) \, \mu(dv) \, \mu(du) = \int_{v > 0} v^2 \, \mu(dv) + \int_{u < 0} u^2 \, \mu(du) = \sigma^2 . $$
2. Take i.i.d. pairs $(U_k, V_k)$ with the law of part 1, and a Brownian motion $B$ independent of all of them. Let
$$ \tau_k = \inf\{t \ge \tau_{k-1} : B_t - B_{\tau_{k-1}} \notin (U_k, V_k)\} . $$
First let the levels be fixed numbers $u_k, v_k$. We show by induction that $\tau_k$ is an almost surely finite stopping time for $(\mathcal{F}_{t+})$. Let this hold for $\tau_{k-1}$. If $u_k = v_k = 0$, then $\tau_k = \tau_{k-1}$. If not, the process $Y_t = B_t - B_{\tau_{k-1} \wedge t}$ is continuous and adapted to $(\mathcal{F}_{t+})$, and it is $0$ up to $\tau_{k-1}$. So $\tau_k$ is the first time at which $Y$ is in the closed set $\mathbb{R} \setminus (u_k, v_k)$, and part 1 of @prop:ctm-hitting-times applies. By the strong Markov property (@thm:ctm-strong-markov) $B_{\tau_{k-1} + t} - B_{\tau_{k-1}}$ is a Brownian motion independent of $\mathcal{F}_{\tau_{k-1}+}$. The pair number $k$ is its exit time from $(u_k, v_k)$ with its exit point. So $\tau_k$ is finite almost surely, and the pair is independent of the earlier pairs, which are $\mathcal{F}_{\tau_{k-1}+}$-measurable.

   Hence for fixed levels the pairs are independent, and the pair number $k$ has the law $Q_{u_k, v_k}$ of the exit time and the exit point of $B$ for $(u_k, v_k)$. The levels are independent of $B$ and i.i.d., so by Fubini's theorem
$$ \mathbb{P}(\text{pair } j \text{ is in } A_j \text{ for } j \le k) = \prod_{j=1}^k \mathbb{E}\big[Q_{U_j, V_j}(A_j)\big] . $$
So the pairs are i.i.d., each with the law of $(\tau, B_\tau)$ in part 1.
:::

The values $S_k = B_{\tau_k}$ form a walk whose steps have the law $\mu$ (@fig:dnsk-embedding). The time $\tau$ is not a function of the path $B$, since the levels are drawn in addition. There are other constructions that use only the path [@morters2010].

::: example ex:dnsk-three-values (A law with three values)
Let $\mu$ have the values $-1, 0, 2$ with the probabilities $0.4, 0.4, 0.2$. The mean is $0$ and the variance is $0.4 + 0.8 = 1.2$. Here $c = 0.4$. The pair is $(0, 0)$ with the probability $0.4$ and $(-1, 2)$ with the probability $\frac{3}{0.4} \cdot 0.4 \cdot 0.2 = 0.6$. The exit from $(-1, 2)$ is at $-1$ with the probability $\frac23$ and takes the mean time $2$. So $\mathbb{P}(B_\tau = -1) = 0.6 \cdot \frac23 = 0.4$ and $\mathbb{E}[\tau] = 0.6 \cdot 2 = 1.2$ (@fig:dnsk-skorokhod).
:::

::: figure fig:dnsk-skorokhod {fig=p4-dnsk-skorokhod width=1.0 panels=2}
Skorokhod embeddings with random levels, simulated from numpy seed $4$. (a) The law of @ex:dnsk-three-values with the levels $-1$ and $2$: three paths up to their exit times. (b) The uniform law on $[-1, 1]$: three paths, each with its own pair of levels, drawn in the colour of the path.
:::

::: algorithm alg:dnsk-embed (Embedding a law with finitely many values) {lean="none: this library has only one identity of the weights, not the embedding"}
`Pair` draws the levels by @eq:dnsk-pair-law. `Embed` follows the path until its exit, with the test for a passage between two grid times from @alg:ctm-exit.

```go file=examples/P4/donsker/donsker.go region=embed
// Pair draws the two levels for the law with the values x and the
// probabilities p, which must have the mean 0. It returns 0, 0 with the
// probability of the value 0.
func Pair(rng *rand.Rand, x, p []float64) (u, v float64) {
    c := 0.0
    for i := range x {
        c += p[i] * max(x[i], 0)
    }
    r := rng.Float64()
    for i := range x {
        for j := range x {
            if x[i] < 0 && x[j] > 0 {
                if r -= p[i] * p[j] * (x[j] - x[i]) / c; r < 0 {
                    return x[i], x[j]
                }
            }
        }
    }
    return 0, 0
}

// Embed runs a Brownian path from 0 in steps of length h until it reaches u
// or v. It returns the end of the last step and the level.
func Embed(rng *rand.Rand, u, v, h float64) (t, level float64) {
    if u == 0 {
        return 0, 0
    }
    for a := 0.0; ; {
        b := a + math.Sqrt(h)*rng.NormFloat64()
        t += h
        if b >= v || b > u && crosses(rng, v-a, v-b, h) {
            return t, v
        }
        if b <= u || crosses(rng, a-u, b-u, h) {
            return t, u
        }
        a = b
    }
}
```
:::

In $20000$ runs with the time step $0.01$ and seed $3$, the values $-1, 0, 2$ come with the fractions 0.4013, 0.4009 and 0.1977, and the mean of $\tau$ is 1.199. The program gives the end of the time step as $\tau$, which is a little too late.

## The embedded walk is close to the path

::: proposition prop:dnsk-donsker-embedding (Donsker by embedding) {lean="none: the proof rests on the Skorokhod embedding, which is not in Lean yet"}
Let $\sigma^2 = 1$, and let $B$ and $\tau_k$ be as in part 2 of @thm:dnsk-skorokhod-embedding. Let $\widetilde{W}_n$ be the rescaled walk of $S_k = B_{\tau_k}$, and let $B^{(n)}_t = B_{nt} / \sqrt n$. Then each $B^{(n)}$ is a Brownian motion, and
$$ \max_{0 \le t \le 1} \lvert \widetilde{W}_n(t) - B^{(n)}_t \rvert \to 0 \qquad \text{in probability.} $$
:::

::: proof
The first claim is the scaling rule (@thm:brown-invariance). The time $\tau_k$ is a sum of $k$ i.i.d. variables with the mean $1$. By the strong law (@prop:slaw-iid-truncation) $\frac{\tau_k}{k} \to 1$ almost surely, and so
$$ \frac1n \max_{k \le n} \lvert \tau_k - k \rvert \to 0 \qquad \text{almost surely.} $$ {#eq:dnsk-times}
Let $0 < \delta \le \frac12$ and $n \ge \frac1\delta$, and suppose that the maximum in @eq:dnsk-times is at most $\delta n$. Let $\frac{k-1}{n} \le t \le \frac kn$. The value $\widetilde{W}_n(t)$ lies between the values at the ends of the interval, which are $B^{(n)}$ at the times $\frac{\tau_{k-1}}{n}$ and $\frac{\tau_k}{n}$. Both times lie in $[0, 2]$, and their distance to $t$ is at most $\delta + \frac1n \le 2 \delta$. So $\lvert \widetilde{W}_n(t) - B^{(n)}_t \rvert$ is at most the modulus of continuity of $B^{(n)}$ on $[0, 2]$ at $2 \delta$. The law of this modulus is the same for all $n$. Hence
$$ \limsup_{n \to \infty} \mathbb{P}\big(\lVert \widetilde{W}_n - B^{(n)} \rVert_\infty > \varepsilon\big) \le \mathbb{P}\big(\max\{\lvert B_s - B_t \rvert : s, t \le 2, \ \lvert s - t \rvert \le 2 \delta\} > \varepsilon\big) , $$
and the right side tends to $0$ as $\delta \to 0$, since the paths are continuous.
:::

This is a second proof of @thm:dnsk-donsker. All $B^{(n)}$ have the law of $B$, so $\widetilde{W}_n \Rightarrow B$ by @lem:dnsk-close. The law of $\widetilde{W}_n$ is the same for the embedded walk and for any other walk whose steps have the law $\mu$. The proof does not use the central limit theorem, so it proves that theorem again. It uses the strong law for the times $\tau_k$ in its place.

::: figure fig:dnsk-embedding {fig=p4-dnsk-embedding width=1.0}
A walk with the steps $\pm 1$ inside one simulated Brownian path from numpy seed $12$. Each point is $(\tau_k, B_{\tau_k})$ for $k \le 24$: the path has moved by $1$ since the last point. The dashed line is the walk with the point number $k$ at the time $k$.
:::

::: pitfall pit:dnsk-embedding (Which walk is close to the path?)
The proposition does not say that a given walk is close to a given Brownian motion. It builds a new pair on one space, in which the walk has the right law. For a given walk only statements about its law follow. This includes the probability of any event that is described by the walk, also "the limit exists".
:::

::: check chk:dnsk-skorokhod
1. Find the law of $(U, V)$ for a law with the two values $-1$ and $3$ and the mean $0$.
2. Let $\mu$ have the values $-1, 0, 1$ with the probabilities $\frac14, \frac12, \frac14$. How large is $\mathbb{E}[\tau]$, and how can you see it without the theorem?
3. Why does the walk need the condition $\mathbb{E}[\tau] < \infty$?
:::
