---
title: Rejection with a squeeze
---

The [[rejection-sampler|rejection sampler]] of P1 (@def:rejection-sampler) needs a density $g$ that we can sample and a constant $M$ with $f \le M g$, as in @eq:sim-envelope. Each round draws $Y$ with the density $g$ and an independent uniform $V$, and it accepts $Y$ when $V M g(Y) \le f(Y)$. By @thm:rejection-correct the output has the density $f$, and the number $N$ of rounds is geometric with the mean $M$. @sec:rvgn-opening used it for the half-normal law, with $g(x) = e^{-x}$ and $M = 1.3154892470$. This section makes rejection cheaper, and then it builds an envelope for a whole class of densities.

## The squeeze

Each round evaluates $f(Y)$, and $f$ often costs more than the rest of the round. A lower bound for $f$ that is cheap to compute can decide most rounds.

::: definition def:rvgn-squeeze (Squeeze) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $f \le M g$ as in @eq:sim-envelope. A **squeeze** is a measurable function $s$ with $0 \le s \le f$. The rejection sampler with the squeeze $s$ runs each round as follows: draw $Y$ and $V$; if $V M g(Y) \le s(Y)$, accept $Y$ without evaluating $f$; otherwise evaluate $f(Y)$, and accept $Y$ when $V M g(Y) \le f(Y)$.
:::

::: proposition prop:rvgn-squeeze (A squeeze changes only the cost) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $f$ be a density with $f \le M g$, and let $s$ be a squeeze.

1. In every round the sampler with the squeeze makes the same decision as the plain sampler. So its output has the density $f$, and its number of rounds has the same law.
2. The mean number of evaluations of $f$ is $M - \int s(x) \, dx$.
:::

::: proof
1. Since $s \le f$, the event $\{ V M g(Y) \le s(Y) \}$ is part of the event $\{ V M g(Y) \le f(Y) \}$. So a round that the squeeze accepts is also accepted by the plain test, and a round that the squeeze does not decide is decided by the plain test.
2. Let $(Y_r, V_r)$, $r = 1, 2, \dots$, be the independent pairs of the rounds, and let $\xi_r$ be the indicator of $\{ V_r M g(Y_r) > s(Y_r) \}$. Where $g = 0$ we have $f = 0$, so $s = 0$. Hence
$$ \mathbb{E} \xi_r = 1 - \int \frac{s(y)}{M g(y)} \, g(y) \, dy = 1 - \frac{1}{M} \int s(y) \, dy . $$
The sampler evaluates $f$ in round $r$ when $N \ge r$ and $\xi_r = 1$. The event $\{ N \ge r \}$ depends only on the rounds $1, \dots, r - 1$, so it is independent of $\xi_r$. By the theorem of Tonelli for sums, the mean number of evaluations is
$$ \sum_{r \ge 1} \mathbb{P}(N \ge r) \, \mathbb{E} \xi_r = \mathbb{E} N \Big( 1 - \frac{1}{M} \int s \Big) = M - \int s . $$
:::

So a squeeze should hold as much area as it can. The best squeeze $s = f$ gives $M - 1$ evaluations: one per rejected round.

::: example ex:rvgn-half-normal-squeeze (The half-normal law with a squeeze)
In @sec:rvgn-opening the test was $V \le e^{-t}$ with $t = (Y - 1)^2 / 2$. Since $e^{-t} \ge 1 - t$, the test $V \le 1 - t$ accepts without the exponential. In the terms of @def:rvgn-squeeze the squeeze is $s(y) = M e^{-y} \max(0, 1 - (y - 1)^2 / 2)$. A numerical integral gives $\int s = 0.9417871451$. So the squeeze decides a round with the probability $\int s / M = 0.7159$, and the sampler evaluates the exponential $M - \int s = 0.3737021019$ times per sample on average, instead of $M = 1.3155$ times. Our program, with $10^6$ samples from the seed $41$, measured $1.31596 \pm 0.00064$ rounds and $0.37433 \pm 0.00069$ evaluations per sample.
:::

```go file=examples/C13/rng/rejection.go region=squeeze
// HalfNormalSqueeze samples the half-normal law by rejection from the
// exponential law. A proposal y is accepted when V <= exp(-(y-1)^2/2).
// The squeeze 1 - (y-1)^2/2 <= exp(-(y-1)^2/2) accepts most proposals
// without the exponential. It returns the sample, the number of rounds and
// the number of evaluations of the exponential.
func HalfNormalSqueeze(s Source) (x float64, rounds, evals int) {
    for {
        rounds++
        y := Exponential(s)
        v := Uniform(s)
        t := (y - 1) * (y - 1) / 2
        if v <= 1-t {
            return y, rounds, evals
        }
        evals++
        if v <= math.Exp(-t) {
            return y, rounds, evals
        }
    }
}
```

::: figure fig:rvgn-squeeze {fig=c13-rvgn-squeeze width=0.8}
The half-normal density $f$, the envelope $M e^{-x}$ and the squeeze $s$ of @ex:rvgn-half-normal-squeeze on $[0, 4]$. A proposal under $s$ is accepted at once. A proposal between $s$ and $f$ needs the exponential and is accepted. A proposal between $f$ and the envelope is rejected. The three areas are $0.9418$, $0.0582$ and $0.3155$.
:::

## An envelope for every log-concave density

Finding $g$ and $M$ takes work for each new density. For one class of densities there is a single recipe. A density $f$ on $\mathbb{R}$ is log-concave when $\log f$ is concave, with $\log 0 = -\infty$. The normal, exponential and gamma laws with shape at least $1$ are examples. Devroye gives the following bound [@devroye1986, Section VII.2].

::: proposition prop:rvgn-log-concave-envelope (An envelope for log-concave densities) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $f$ be a log-concave density on $\mathbb{R}$ with a mode $m$, that is $f(m) = \sup f$, and put $c = f(m)$. Then
$$ f(x) \le c \min\big( 1, e^{1 - c \lvert x - m \rvert} \big) \quad \text{for all } x \in \mathbb{R} , $$
and the right side has the integral $4$. So rejection from this envelope accepts with the probability $\frac14$.
:::

His Theorem 2.1 treats the case $m = 0$ and $c = 1$, and the general case follows by the change of variable $x \mapsto m + x/c$. We prove the general case directly.

::: proof
Fix $x > m$ with $f(x) > 0$; for $f(x) = 0$ there is nothing to prove, and $x < m$ is the mirror case. Put $t = x - m$ and $r = \log(c / f(x)) \ge 0$. For $y \in [m, x]$, concavity of $\log f$ gives
$$ f(y) \ge c \, e^{-r (y - m)/t} . $$
Integrate over $[m, x]$. Since $f$ is a density, $1 \ge c t (1 - e^{-r}) / r$ for $r > 0$, and $1 \ge c t$ for $r = 0$. Now $r / (1 - e^{-r}) \le r + 1$, because this is $(1 + r) e^{-r} \le 1$, which holds as $e^{r} \ge 1 + r$. So $c t \le 1 + r$ in both cases, that is $f(x) = c e^{-r} \le c e^{1 - c t}$. With $f \le c$ this is the bound. The envelope equals $c$ on $[m - 1/c, m + 1/c]$, with the integral $2$, and each tail has the integral $\int_{1/c}^\infty c e^{1 - c u} \, du = 1$.
:::

The envelope is easy to sample. With the probability $\frac12$ take a uniform point of $[m - 1/c, m + 1/c]$; otherwise take $m \pm (1 + E)/c$ with $E \sim \operatorname{Exp}(1)$ and a fair sign. For the normal law, $c = (2\pi)^{-1/2}$, and our function LogConcave needed $3.99411 \pm 0.00346$ rounds per sample, from $10^6$ samples with the seed $42$. The constant $4$ holds for every log-concave density, but a tuned envelope such as the one of @sec:rvgn-opening, with $M = 1.3155$, needs three times fewer rounds.

::: check chk:rvgn-rejection

1. In @prop:rvgn-squeeze, what is the mean number of evaluations of $f$ when $s = 0$?
2. Is the Cauchy density log-concave?
3. Why does the proof of @prop:rvgn-log-concave-envelope need $f$ to be a density, and not only log-concave?
:::
