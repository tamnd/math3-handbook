---
title: The maximum and the arcsine laws
---

@cor:dnsk-functionals can be read in two directions. If we know the law of $h(B)$, we get the limit for all walks. If we can compute the limit for one walk, we get the law of $h(B)$, and then the limit for all other walks. The maximum is an example of the first direction, the time above $0$ of the second.

## The maximum

::: proposition prop:dnsk-maximum (The maximum of a walk) {lean="none: the proof rests on limits of functionals of the walk and on the law of the maximum of Brownian motion, which are not in Lean yet"}
Let the steps be i.i.d. with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$. Then $\max_{0 \le k \le n} S_k / (\sigma \sqrt n)$ tends in law to $\lvert B_1 \rvert$. So for each $a \ge 0$
$$ \mathbb{P}\big(\max_{0 \le k \le n} S_k \le a \sigma \sqrt n\big) \to 2 \Phi(a) - 1 , $$
where $\Phi$ is the distribution function of $N(0, 1)$.
:::

::: proof
The functional $x \mapsto \max_t x(t)$ is continuous on $C[0, 1]$. A path that is linear between the times $\frac kn$ has its maximum at one of them. So $\max_{k \le n} S_k / (\sigma \sqrt n) = \max_t \widetilde{W}_n(t) \Rightarrow \max_{t \le 1} B_t$. The limit has the law of $\lvert B_1 \rvert$ by @cor:ctm-maximum. Its distribution function $2 \Phi(a) - 1$, $a \ge 0$, is continuous, so @prop:wconv-cdf gives the last claim.
:::

For the steps $\pm 1$ this is @eq:brown-walk-max-limit, which comes from an exact reflection of the walk. A walk with general steps jumps over the level, and an exact reflection is not possible. The theorem shows that the jump does not matter in the limit (@fig:dnsk-maximum).

The mean converges too. By Doob's $L^2$ inequality (@thm:mart-doob-lp) $\mathbb{E}[\max_k S_k^2] \le 4 n \sigma^2$, so the scaled maxima are uniformly integrable, and $\mathbb{E}[\max_{k \le n} S_k] / (\sigma \sqrt n) \to \sqrt{2/\pi} = 0.7979$ (@prop:wconv-ui-means).

::: example ex:dnsk-passage (How long until the walk reaches a level)
Let the steps have the variance $1$, and let $T$ be the first $k$ with $S_k \ge 10$. The events $\{T \le m\}$ and $\{\max_{k \le m} S_k \ge 10\}$ are the same. With $a = 10 / \sqrt m$ the proposition suggests
$$ \mathbb{P}(T \le m) \approx 2 \big(1 - \Phi(10 / \sqrt m)\big) . $$
For $m = 100$ this is $0.317$. It is $\frac12$ for $10 / \sqrt m = 0.6745$, that is, for $m \approx 220$. So about half of the walks need more than $220$ steps. The other end of the law is long: $\mathbb{P}(T > 10000) \approx 2 \Phi(0.1) - 1 = 0.080$.

For the steps $\pm 1$ the exact values are $\mathbb{P}(T \le 100) = 0.320$, $\mathbb{P}(T \le 220) = 0.501$ and $\mathbb{P}(T > 10000) = 0.080$. The approximation uses only the variance of the steps. It is good if the level is large compared with the steps, since the walk jumps over the level by at most about one step.
:::

::: example ex:dnsk-looks (A test with many looks)
A test of the hypothesis "the mean is $0$" takes $n$ observations with the known variance $\sigma^2$, and rejects if $\lvert S_n \rvert \ge 1.96 \, \sigma \sqrt n$. For large $n$ the probability of a false rejection is $0.05$. Now suppose that the observer looks at $S_k$ after each observation, and rejects as soon as $\lvert S_k \rvert \ge 1.96 \, \sigma \sqrt n$ for some $k \le n$. The functional $\max_t \lvert x(t) \rvert$ is continuous, so the probability tends to $\mathbb{P}(\max_{t \le 1} \lvert B_t \rvert \ge a)$ with $a = 1.96$.

The path reaches $a$ with the probability $2 \, \mathbb{P}(B_1 \ge a)$, and $-a$ with the same probability. If it reaches both levels, then the path reflected at the first of the two passages reaches $3a$ or $-3a$. This has a probability of at most $4 \, \mathbb{P}(B_1 \ge 3a) < 10^{-7}$. So the limit is $4 \, \mathbb{P}(B_1 \ge 1.96) = 0.100$ to three places. The looks double the number of false rejections, whatever the law of the observations is.
:::

::: figure fig:dnsk-maximum {fig=p4-dnsk-maximum width=1.0 panels=2}
The maximum of $\widetilde{W}_n$ in $20000$ simulated walks with the steps $E - 1$, from numpy seed $6$, for $n = 10$ and $n = 1000$, against the density of $\lvert B_1 \rvert$. In (a) the first bar is more than twice as high as the curve, since many walks have no positive value. It is cut at the upper edge.
:::

## The time above zero

How long is the walk above $0$? Let $A(x) = \lambda\{t \in [0, 1] : x(t) > 0\}$ as in @ex:dnsk-functionals. For the simple walk we can count. Let $u_{2k} = \binom{2k}{k} 2^{-2k}$ be the probability that the simple walk is at $0$ at the time $2k$.

::: lemma lem:dnsk-simple-walk (Time above zero of the simple walk) {lean="none: the discrete arcsine law needs a long combinatorial proof that is not in Lean yet"}
Let the steps be $\pm 1$, each with the probability $\frac12$. For $0 \le k \le n$,
$$ \mathbb{P}\big(A(\widetilde{W}_{2n}) = \tfrac kn\big) = u_{2k} \, u_{2n - 2k} . $$ {#eq:dnsk-discrete-arcsine}
:::

::: proof
Each edge of the graph of $S$ lies above or below the axis. So $2n A(\widetilde{W}_{2n})$ is the number of the edges above it. Let $b_{k,n}$ be the probability that $2k$ of the $2n$ edges are above.

For $k = 0$ no edge is above, so $\max_{j \le 2n} S_j = 0$. By @thm:brown-walk-reflection the probability is $\mathbb{P}(S_{2n} = 0) + \mathbb{P}(S_{2n} = 1) = u_{2n}$. For $k = n$ use the symmetry.

Let $1 \le k \le n - 1$, and assume the claim for all smaller $n$. There are edges on both sides, so the walk comes back to $0$. Let $f_{2r}$ be the probability that the first return is at the time $2r$. Before it all edges are on one side, on each side with the probability $\frac12$, and after it the walk starts afresh. So
$$ b_{k,n} = \frac12 \sum_{r=1}^k f_{2r} \, b_{k-r, n-r} + \frac12 \sum_{r=1}^{n-k} f_{2r} \, b_{k, n-r} = \frac12 u_{2n-2k} \sum_{r=1}^k f_{2r} u_{2k-2r} + \frac12 u_{2k} \sum_{r=1}^{n-k} f_{2r} u_{2n-2k-2r} . $$
A walk that is at $0$ at the time $2k \ge 2$ had a first return, so $\sum_{r=1}^k f_{2r} u_{2k-2r} = u_{2k}$. The same holds for $n - k$. So both terms are $\frac12 u_{2k} u_{2n-2k}$.
:::

::: proposition prop:dnsk-arcsine (Arcsine laws) {lean="none: the proof rests on limits of functionals of the walk, which are not in Lean yet"}
1. The time $A(B)$ that a Brownian motion spends above $0$ up to the time $1$ has the arcsine law.
2. Let the steps be i.i.d. with the mean $0$ and a variance in $(0, \infty)$. Let $N_n$ be the number of the $k \in \{1, \ldots, n\}$ with $S_k > 0$, and let $L_n$ be the largest $k \in \{1, \ldots, n\}$ with $S_{k-1} S_k \le 0$. Then $A(\widetilde{W}_n)$, $N_n / n$ and $L_n / n$ tend in law to the arcsine law.
:::

::: proof
*The functional $A$ is continuous at $B$ almost surely.* Let $x$ be a path whose zeros have the measure $0$, and let $\lVert x_n - x \rVert_\infty \to 0$. If $x(t) \ne 0$, then $x_n(t)$ has the sign of $x(t)$ for all large $n$. By dominated convergence $A(x_n) \to A(x)$. Almost surely the zeros of $B$ have the measure $0$ (@prop:bpth-zero-set). Also $A(x)$ is the limit of the continuous functionals $\int_0^1 \min(1, j \max(x(t), 0)) \, dt$ as $j \to \infty$, so $A$ is Borel. By @cor:dnsk-functionals $A(\widetilde{W}_n) \Rightarrow A(B)$ for all steps in part 2.

*The law of $A(B)$.* Use the simple walk with $2n$ steps. Let $0 < a < b < 1$. By Stirling's formula (@thm:stirling) $u_{2k} \sqrt{\pi k} \to 1$ as $k \to \infty$. For $an < k \le bn$ both $k$ and $n - k$ are at least $\min(a, 1 - b) \, n$. So, uniformly in these $k$, the product in @eq:dnsk-discrete-arcsine is $\frac{1 + o(1)}{\pi \sqrt{k (n - k)}}$, and
$$ \mathbb{P}\big(a < A(\widetilde{W}_{2n}) \le b\big) = (1 + o(1)) \sum_{an < k \le bn} \frac1n \cdot \frac{1}{\pi \sqrt{\frac kn (1 - \frac kn)}} \longrightarrow \int_a^b \frac{ds}{\pi \sqrt{s (1 - s)}} , $$
since the sums are Riemann sums of a continuous function on $[a, b]$. If $a$ and $b$ are not atoms of the law of $A(B)$, the left side tends to $\mathbb{P}(a < A(B) \le b)$. All but countably many $a, b$ are of this kind. So on $(0, 1)$ the law of $A(B)$ has the arcsine density. The integral of this density is $1$, so nothing is left for the points $0$ and $1$.

*The number $N_n$.* Let $\eta_n = \max_{k \le n} \lvert \xi_k \rvert / (\sigma \sqrt n)$. The edge of $\widetilde{W}_n$ from $\frac{k-1}{n}$ to $\frac kn$ adds the same amount to $N_n / n$ and to $A(\widetilde{W}_n)$, unless one of $S_{k-1}, S_k$ is positive and the other is not. In this case $\lvert \widetilde{W}_n \rvert \le \eta_n$ on the whole edge. So
$$ \Big\lvert \frac{N_n}{n} - A(\widetilde{W}_n) \Big\rvert \le \lambda\{t \le 1 : \lvert \widetilde{W}_n(t) \rvert \le \eta_n\} , $$
and for each $\varepsilon > 0$ the mean of the left side is at most $\mathbb{P}(\eta_n > \varepsilon) + \int_0^1 \mathbb{P}(\lvert \widetilde{W}_n(t) \rvert \le \varepsilon) \, dt$. The first term tends to $0$ by @lem:dnsk-fdd. For fixed $t > 0$, $\mathbb{P}(\lvert \widetilde{W}_n(t) \rvert \le \varepsilon) \to \mathbb{P}(\lvert B_t \rvert \le \varepsilon) \le 2 \varepsilon / \sqrt{2 \pi t}$. By bounded convergence the upper limit of the integral is at most $4 \varepsilon / \sqrt{2 \pi}$. Let $\varepsilon \to 0$. So the difference tends to $0$ in probability, and @lem:dnsk-close gives the limit of $N_n / n$.

*The number $L_n$.* Let $g$ be the last zero, as in @ex:dnsk-functionals. The edge number $L_n$ is the last one that contains a zero of $\widetilde{W}_n$. So $\lvert g(\widetilde{W}_n) - L_n / n \rvert \le \frac1n$. By @prop:ctm-arcsine-last-zero $g(B)$ has the [[arcsine-law|arcsine law]]. So it is enough to show that $g$ is Borel, and continuous at $B$ almost surely. For $c > 0$ the set $\{g \ge c\}$ of the paths with a zero in $[c, 1]$ is closed, so $g$ is Borel. Call $x$ good if $x(0) = 0$, $x(1) \ne 0$, and for all rational $0 < p < q < 1$ neither the minimum nor the maximum of $x$ over $[p, q]$ is $0$. The path $B$ is good almost surely: the minimum over $[p, q]$ is $B_p$ plus the minimum of $B_{p+s} - B_p$ over $s \le q - p$, which is independent of $B_p$, and $B_p$ has a density.

Let $x$ be good and $\lVert x_n - x \rVert_\infty \to 0$, let $g = g(x) < 1$, and let $0 < \eta < 1 - g$. On $[g + \eta, 1]$ the function $\lvert x \rvert$ has a positive minimum. So for large $n$ the path $x_n$ has no zero there, and $g(x_n) \le g + \eta$. If $g > 0$, choose rational $p, q \in (0, 1)$ with $g - \eta < p < g < q < g + \eta$. Since $x(g) = 0$ and $x$ is good, $x$ takes a negative and a positive value in $[p, q]$. For large $n$ so does $x_n$. Hence $x_n$ has a zero there, and $g(x_n) \ge p > g - \eta$. So $g(x_n) \to g(x)$.
:::

The proof of part 1 uses the simple walk to find a law for Brownian motion, and then part 2 carries it to all other steps. Paul Lévy found the law of $A(B)$ [@levy1948].

The arcsine density is smallest at $\frac12$ and tends to infinity at $0$ and $1$ (@fig:dnsk-arcsine). So in a long fair game a player is likely to be ahead most of the time or behind most of the time. It is unlikely that the time is divided evenly. A long lead is no evidence against a fair game.

::: figure fig:dnsk-arcsine {fig=p4-dnsk-arcsine width=1.0 panels=2}
The number $N_n / n$ in $20000$ simulated walks with $n = 500$, from numpy seed $9$, in $20$ classes, against the arcsine density. (a) The steps $\pm 1$. (b) The steps $E - 1$.
:::

::: algorithm alg:dnsk-functionals (Three functionals of a polygon)
```go file=examples/P4/donsker/donsker.go region=functionals
// Functionals returns the maximum, the time spent above 0 and the last zero
// of the path that joins the values w[k] at the times k/n by lines.
func Functionals(w []float64) (top, positive, last float64) {
    for k := 1; k < len(w); k++ {
        x, y := w[k-1], w[k]
        top = max(top, y)
        if x != y { // the share of the edge above 0
            positive += (max(y, 0) - max(x, 0)) / (y - x)
        } else if x > 0 {
            positive++
        }
        if y == 0 {
            last = float64(k)
        } else if x*y < 0 {
            last = float64(k-1) + x/(x-y)
        }
    }
    n := float64(len(w) - 1)
    return top, positive / n, last / n
}
```
:::

::: lean alg:dnsk-functionals
:::

For walks with the steps $E - 1$, $20000$ runs for each $n$ with seed $2$ give the following fractions and means.

| | mean of $\max_k S_k / \sqrt n$ | $N_n / n \le \frac1{10}$ | $g(\widetilde{W}_n) \le \frac1{10}$ |
| --- | --- | --- | --- |
| $n = 10$ | 0.6093 | 0.3432 | 0.3733 |
| $n = 100$ | 0.7347 | 0.2356 | 0.2615 |
| $n = 1000$ | 0.7838 | 0.2147 | 0.2250 |
| limit | 0.7979 | 0.2048 | 0.2048 |

In this table the errors fall roughly like $1 / \sqrt n$. The theorem gives no rate.

::: check chk:dnsk-uses
1. Find the limit of $\mathbb{P}(\max_{k \le n} \lvert S_k \rvert \ge \sigma \sqrt n)$ as a probability for Brownian motion. Is the functional continuous?
2. Compute the probabilities in @eq:dnsk-discrete-arcsine for $n = 2$, and check that their sum is $1$.
3. In a fair game with many rounds, what is the probability that a player is ahead for more than $90$ percent of the time?
:::
