---
title: The reflection principle
---

In this section $d = 1$. Let $\tau$ be a stopping time. Follow the path up to $\tau$, and reflect the rest at the level $B_\tau$ (@fig:ctm-reflection). The motion after $\tau$ is symmetric and does not depend on the past, so the new path has the same law. D1 does this for paths of a walk (@thm:reflection-principle) and P3 for a random walk (@thm:brown-walk-reflection).

::: theorem thm:ctm-reflection (Reflection principle for Brownian motion) {lean="none: the proof rests on the strong Markov property of Brownian motion, which is not in Lean yet"}
Let $\tau$ be a stopping time for $(\mathcal{F}_{t+})$. Then the reflected process
$$ \widetilde{B}_t = \begin{cases} B_t & \text{if } t \le \tau , \\ 2 B_\tau - B_t & \text{if } t > \tau \end{cases} $$ {#eq:ctm-reflected}
is a Brownian motion. This is the **reflection principle for Brownian motion**.
:::

::: proof
First let $\tau < \infty$ almost surely. Let $Y_t = B_{\tau \wedge t}$ and $W_t = B_{\tau + t} - B_\tau$. Then
$$ B_t = Y_t + W_{\max(t - \tau, 0)} , \qquad \widetilde{B}_t = Y_t - W_{\max(t - \tau, 0)} . $$
The time $\tau$ and all $Y_t$ are $\mathcal{F}_{\tau+}$-measurable. By @thm:ctm-strong-markov, $W$ is a Brownian motion independent of $(\tau, Y)$, and so is $-W$ (@thm:brown-invariance). Hence $(\tau, Y, W)$ and $(\tau, Y, -W)$ have the same law. The value $W_{\max(t - \tau, 0)}$ is the limit of $W_{\lceil n \max(t - \tau, 0) \rceil / n}$, so it is a measurable function of $\tau$ and countably many $W_r$. So $B$ and $\widetilde{B}$ are the images of these two triples under one measurable map, and they have the same finite-dimensional laws. The paths of $\widetilde{B}$ are continuous.

For a general $\tau$ let $T > 0$, and use this result for $\tau \wedge T$. The path reflected at $\tau \wedge T$ agrees with $\widetilde{B}$ on $[0, T]$. So $\widetilde{B}$ has the finite-dimensional laws of $B$ on each $[0, T]$.
:::

::: figure fig:ctm-reflection {fig=p4-ctm-reflection width=1.0}
A simulated path from numpy seed $32$ and its reflection after the first time $T_a$ at the level $a = 1$. The path ends at $x = B_t$ below $a$, and the reflected path ends at $2a - x$ above $a$.
:::

## The maximum

Let $M_t = \max_{s \le t} B_s$, and let $T_a = \inf\{t \ge 0 : B_t = a\}$. For $a \ge 0$ the events $\{M_t \ge a\}$ and $\{T_a \le t\}$ are equal.

::: corollary cor:ctm-maximum (The maximum and the end value) {lean="none: the proof rests on the reflection principle for Brownian motion, which is not in Lean yet"}
Let $t > 0$.

1. For $a \ge 0$ and $x \le a$ we have $\mathbb{P}(M_t \ge a, \, B_t \le x) = \mathbb{P}(B_t \ge 2a - x)$.
2. For $a \ge 0$ we have $\mathbb{P}(M_t \ge a) = 2 \, \mathbb{P}(B_t \ge a) = \mathbb{P}(\lvert B_t \rvert \ge a)$.
3. The pair $(M_t, B_t)$ has a density. It is $0$ outside of the set where $m \ge 0$ and $x \le m$, and on this set it is
$$ h(m, x) = \frac{2 (2m - x)}{\sqrt{2 \pi t^3}} \, e^{-(2m - x)^2 / (2t)} . $$ {#eq:ctm-joint-density}
:::

::: proof
1. Let $\widetilde{B}$ be reflected at $\tau = T_a$. If $T_a \le t$, then $\widetilde{B}_t = 2a - B_t$. If $T_a > t$, then $\widetilde{B}_t = B_t < a \le 2a - x$. So the event on the left is $\{\widetilde{B}_t \ge 2a - x\}$, and @thm:ctm-reflection gives its probability.
2. If $B_t > a$, then $M_t \ge a$. So $\mathbb{P}(M_t \ge a) = \mathbb{P}(M_t \ge a, B_t \le a) + \mathbb{P}(B_t > a)$, and part 1 with $x = a$ gives $2 \, \mathbb{P}(B_t \ge a)$.
3. Let $\phi_t$ be the density of $B_t$. Then $h(m, x) = -2 \phi_t'(2m - x)$. Integrate over $m \ge a$ and then over $x' \le x$: for $x \le a$ the result is $\int_{-\infty}^x \phi_t(2a - x') \, dx' = \mathbb{P}(B_t \ge 2a - x)$. So the law of $(M_t, B_t)$ and the measure with the density $h$ agree on the sets $[a, \infty) \times (-\infty, x]$ with $0 \le a$ and $x \le a$. These sets form a π-system that generates the Borel sets of $\{m > 0, \, x < m\}$, and countably many of them cover this set. The integral of $h$ over it is $\int_0^\infty 2 \phi_t(m) \, dm = 1$, so nothing is left for the rest of the plane.
:::

Part 2 is @prop:brown-maximum, which P3 states without a proof. In particular $\mathbb{P}(M_1 > 1) = 2 (1 - \Phi(1)) = 0.3173$, where $\Phi$ is the distribution function of $N(0, 1)$. @fig:ctm-maximum compares part 2 with a simulation.

::: figure fig:ctm-maximum {fig=p4-ctm-maximum width=1.0 panels=2}
The maximum $M_1$ in $20000$ simulated paths with $100$ steps, from numpy seed $5$, against the density of $\lvert B_1 \rvert$. (a) The maximum over the grid times. There are too many small values. (b) In each step the maximum between the two grid times is drawn from its exact law, by @ex:ctm-bridge.
:::

::: example ex:ctm-bridge (The maximum between two grid times)
Divide $h(m, x)$ by the density of $B_t$ at $x$, and integrate over $m \ge a$. For $a \ge \max(0, x)$,
$$ \mathbb{P}(M_t \ge a \mid B_t = x) = e^{-((2a - x)^2 - x^2)/(2t)} = e^{-2a(a - x)/t} . $$ {#eq:ctm-bridge}
For $t = 1$ the conditional law of the path is that of $(X_s + sx)_{0 \le s \le 1}$ with a [[brownian-bridge|Brownian bridge]] $X$ (@prop:gpr-bridge). The probability that this path reaches $a$ increases with $x$, so the formula holds for each $x < a$. For $x = 0$ the maximum of the bridge is at least $a$ with the probability $e^{-2a^2}$.

A path that goes from $x$ to $y$ in the time $h$, both below $a$, so reaches $a$ with the probability $e^{-2(a - x)(a - y)/h}$. A drift changes nothing: $X_s = B_s + \mu s$ has $X_s - \frac sh X_h = B_s - \frac sh B_h$ for $s \le h$, and this process is independent of $B_h$. So given the end value $X_h = y$ the law of the path does not contain $\mu$. The values between the grid times are independent from step to step, if the values at the grid times are given. So a program that adds this step finds the event $\{T_a \le kh\}$ with its exact probability, for every $h$.
:::

::: algorithm alg:ctm-passage (First passage on a grid)
```go file=examples/P4/ctmart/ctmart.go region=passage
// Passage returns the first k <= n for which a Brownian path reaches the
// level a > 0 in the step from (k-1)h to kh, and 0 if there is none. With
// bridge = false it looks only at the times of the grid.
func Passage(rng *rand.Rand, a, h float64, n int, bridge bool) int {
    x := 0.0
    for k := 1; k <= n; k++ {
        y := x + math.Sqrt(h)*rng.NormFloat64()
        if y >= a || bridge && Crosses(rng, x, y, a, h) {
            return k
        }
        x = y
    }
    return 0
}
```
:::

::: lean alg:ctm-passage
:::

With $10^5$ paths and seed $3$, the fraction with $M_1 \ge 1$ is $0.3163$ for $50$ steps. Without the bridge step it is $0.2821$. For a single step it is $0.3157$ with the bridge step and $0.1598$ without it.

## Passage times

::: proposition prop:ctm-first-passage (Passage times) {lean="none: the proof rests on the joint law of the maximum and the final value, which is not in Lean yet"}
1. For $a > 0$ the time $T_a$ is finite almost surely and has the law of $a^2 / B_1^2$. Its density is $\frac{a}{\sqrt{2 \pi t^3}} \, e^{-a^2/(2t)}$ for $t > 0$, and $\mathbb{E}[T_a] = \infty$.
2. For $a \ge 0$ and $\lambda \ge 0$ we have $\mathbb{E}[e^{-\lambda T_a}] = e^{-a \sqrt{2 \lambda}}$.
3. The process $(T_a)_{a \ge 0}$ has independent increments, $T_b - T_a$ has the law of $T_{b-a}$ for $a < b$, and its paths are increasing and left-continuous. The process $T_{a+} = \inf\{t : B_t > a\}$ is a modification of it that is a [[levy-process|Lévy process]].
:::

::: proof
1. By @cor:ctm-maximum and scaling, $\mathbb{P}(T_a \le t) = \mathbb{P}(\lvert B_t \rvert \ge a) = \mathbb{P}(a^2 / B_1^2 \le t)$. This tends to $1$ as $t \to \infty$. The derivative of $2 \big(1 - \Phi(a/\sqrt t)\big)$ is the density. For large $t$ the density times $t$ is close to $a / \sqrt{2 \pi t}$, so the mean is infinite.
2. For $\theta = \sqrt{2 \lambda}$ the martingale $e^{\theta B_t - \lambda t}$ is at most $e^{\theta a}$ for $t \le T_a$. By @cor:ctm-unbounded, $1 = \mathbb{E}[e^{\theta a - \lambda T_a}]$.
3. For $a < b$ the difference $T_b - T_a$ is the first time at which $W_t = B_{T_a + t} - a$ is $b - a$. By @thm:ctm-strong-markov it has the law of $T_{b-a}$ and is independent of $\mathcal{F}_{T_a+}$. All $T_c$ with $c \le a$ are $\mathcal{F}_{T_a+}$-measurable. So the increments over successive intervals are independent. If $a_n \uparrow a$, then $T_{a_n}$ increases to a time $S \le T_a$ with $B_S = \lim_n a_n = a$, so $S = T_a$. For the last claim, almost surely all $T_b$ are finite. If $B_t > a$, then $T_b \le t$ for all $b > a$ close to $a$, and $T_b \ge T_{a+}$ for all $b > a$. So $T_{a+} = \lim_{b \downarrow a} T_b$. This limit is increasing and right-continuous in $a$ and has limits from the left. The increment $T_{a+} - T_a$ has the law of $\lim_n T_{1/n}$, which is $0$ since $T_{1/n}$ has the law of $n^{-2} T_1$. So $T_{a+} = T_a$ almost surely for each $a$, and the laws of the increments carry over.
:::

The passage times have a heavy tail. The median of $T_1$ is $2.198$, but $\mathbb{P}(T_1 > 100) = 0.0797$ (@fig:ctm-passage). The path $a \mapsto T_a$ jumps at each level $a$ where the path $B$ stays at or below its maximum $a$ for some time.

::: figure fig:ctm-passage {fig=p4-ctm-passage width=1.0 panels=2}
(a) The density of $T_1$, with its median. (b) The probability $\mathbb{P}(T_1 > t)$ on logarithmic scales, and the line $\sqrt{2/(\pi t)}$, to which it is asymptotic. The dots come from $20000$ simulated paths with the bridge step of @alg:ctm-passage, up to the time $40$, from numpy seed $4$.
:::

::: example ex:ctm-round-trips (Round trips between two levels)
Let $R_1$ be the first time at $0$ after $T_1$, let $R_2$ be the first time at $0$ after the next visit to $1$, and so on. By the strong Markov property a round trip consists of two independent passages over the distance $1$, and successive trips are independent. So $R_n$ has the law of $T_{2n}$. Let $K_t$ be the number of the round trips that are complete by the time $t$. Then for $n \ge 1$
$$ \mathbb{P}(K_t \ge n) = \mathbb{P}(R_n \le t) = \mathbb{P}(T_{2n} \le t) = \mathbb{P}(\lvert B_t \rvert \ge 2n) . $$
So $K_t$ has the law of $\big\lfloor \tfrac12 \lvert B_t \rvert \big\rfloor$. The number of trips grows as $\sqrt t$, not as $t$, since the trips have no finite mean time. For $t = 100$ the mean of $K_t$ is $3.5027$, and with the probability $0.1585$ there is no complete trip at all.
:::

## The last zero

::: proposition prop:ctm-arcsine-last-zero (Arcsine law for the last zero) {lean="none: the proof rests on the joint law of the maximum and the final value, which is not in Lean yet"}
Let $g = \sup\{t \le 1 : B_t = 0\}$. For $0 \le s \le 1$,
$$ \mathbb{P}(g \le s) = \frac2\pi \arcsin \sqrt s . $$ {#eq:ctm-arcsine}
The law with this distribution function is the **arcsine law**. Its density is $\frac{1}{\pi \sqrt{s (1 - s)}}$ on $(0, 1)$, its mean is $\frac12$ and its variance is $\frac18$.
:::

::: proof
Let $0 < s < 1$, and let $W_u = B_{s + u} - B_s$, which is independent of $B_s$. Then $g < s$ if and only if $W$ does not reach $-B_s$ by the time $1 - s$. By symmetry and @cor:ctm-maximum the probability that $W$ reaches the level $-x$ by this time is $\mathbb{P}(\lvert W_{1 - s} \rvert \ge \lvert x \rvert)$. By Fubini's theorem, with independent $Z, Z' \sim N(0, 1)$,
$$ \mathbb{P}(g < s) = \mathbb{P}\big(\sqrt{1 - s} \, \lvert Z' \rvert < \sqrt s \, \lvert Z \rvert\big) = \frac2\pi \arctan \sqrt{\frac{s}{1 - s}} = \frac2\pi \arcsin \sqrt s , $$
since the direction of $(Z, Z')$ is uniform. This is continuous in $s$, so $\mathbb{P}(g \le s)$ has the same value. The density is symmetric about $\frac12$, which gives the mean. The substitution $s = \sin^2 \alpha$ gives $\mathbb{E}[g^2] = \frac2\pi \int_0^{\pi/2} \sin^4 \alpha \, d\alpha = \frac38$, so the variance is $\frac38 - \frac14$.
:::

The density is largest at the two ends (@fig:ctm-arcsine). In a game with fair coins the last tie is likely to be close to the start or to the end.

::: figure fig:ctm-arcsine {fig=p4-ctm-arcsine width=1.0 panels=2}
(a) Five simulated paths from numpy seed $27$, each with its last zero before $1$. (b) The last zero in $20000$ simulated paths with $100$ steps and the bridge step, in $20$ classes, against the arcsine density.
:::

::: algorithm alg:ctm-last-zero (The last zero)
Between two values of the same sign the path has a zero with the probability of @ex:ctm-bridge. So the step with the last zero has its exact law.

```go file=examples/P4/ctmart/ctmart.go region=last
// LastZero cuts [0, 1] into n steps and returns the number k of the last step,
// from (k-1)/n to k/n, in which a Brownian path has a zero.
func LastZero(rng *rand.Rand, n int) (last int) {
    h := 1 / float64(n)
    x := 0.0
    for k := 1; k <= n; k++ {
        y := x + math.Sqrt(h)*rng.NormFloat64()
        if x*y <= 0 || Crosses(rng, -math.Abs(x), -math.Abs(y), 0, h) {
            last = k
        }
        x = y
    }
    return last
}
```
:::

::: lean alg:ctm-last-zero
:::

::: check chk:ctm-reflection
1. Compute $\mathbb{P}(M_1 \ge 1, B_1 \le 0)$.
2. For fixed $t$, $M_t$ and $\lvert B_t \rvert$ have the same law. Do the processes $(M_t)$ and $(\lvert B_t \rvert)$ have the same law?
3. Compute $\mathbb{P}(g \le \frac14)$ and $\mathbb{P}(\frac14 < g \le \frac34)$.
:::
