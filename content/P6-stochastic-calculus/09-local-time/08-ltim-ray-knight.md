---
title: "The theorems of Ray and Knight"
---

The local times $L^a_t$ for all levels $a$ form a random function of $a$, the profile of @fig:ltim-density. At a fixed time $t$ its law is complicated. At the right random time it is a diffusion in the variable $a$. Let $B$ be a Brownian motion from $0$ and
$$ T_1 = \inf\{t \ge 0 : B_t = 1\} . $$
It is finite almost surely, since $\mathbb{P}(T_1 > t) = \mathbb{P}(S_t < 1) = \mathbb{P}(\lvert B_t \rvert < 1) \to 0$ by @thm:ltim-levy. Before $T_1$ the path stays below $1$, so $L^a_{T_1} = 0$ for $a > 1$, and for $a = 1$ by continuity in $a$ (@thm:ltim-trotter).

::: theorem thm:ltim-ray-knight (Ray and Knight)
Let $B$ be a Brownian motion from $0$, $T_1$ its hitting time of $1$, and $Z_a = L^{1 - a}_{T_1}$ for $0 \le a \le 1$.

1. The process $(Z_a)_{0 \le a \le 1}$ has the law of $(\lvert W_a \rvert^2)_{0 \le a \le 1}$ for a Brownian motion $W$ in $\mathbb{R}^2$ from $0$: it is a squared Bessel process of dimension $2$ from $0$.
2. For $0 \le a < 1$, $L^a_{T_1}$ has the exponential law with mean $2(1 - a)$.
:::

Part 1 is the **Ray-Knight theorem**. Part 2 follows from part 1: $\lvert W_a \rvert^2 / a$ is a sum of the squares of two independent standard normals, which has the exponential law with mean $2$. By @def:itof-bessel and the remark after it, $Z$ solves @eq:itof-squared-bessel with $d = 2$, $dZ_a = 2 \sqrt{Z_a} \, d\beta_a + 2 \, da$ for a Brownian motion $\beta$ in the variable $a$. Below the level $0$ the profile goes on as the solution of the same equation with $d = 0$, started at $L^0_{T_1}$, until it hits $0$ at the level of the minimum of $B$ on $[0, T_1]$. We state the theorem without proof. Its proof needs excursion theory or a study of the profile as a process in $a$ with its own filtration; [@revuzyor1999, Chapter XI] proves both parts.

The mean in part 2 has a short proof. Fix $a < 1$. Formula @eq:ltim-plus at the time $t \wedge T_1$ gives
$$ (B_{t \wedge T_1} - a)^+ = (-a)^+ + \int_0^t \mathbf{1}\{s \le T_1\} \mathbf{1}\{B_s > a\} \, dB_s + \tfrac12 L^a_{t \wedge T_1} . $$
The integrand is bounded, so the integral has mean $0$ (@cor:itoi-isometry), and $\mathbb{E} L^a_{t \wedge T_1} = 2 \, \mathbb{E} (B_{t \wedge T_1} - a)^+ - 2 (-a)^+$. Let $t \to \infty$. The left side increases to $\mathbb{E} L^a_{T_1}$ by monotone convergence. On the right, $0 \le (B_{t \wedge T_1} - a)^+ \le 1 - a$ and $B_{t \wedge T_1} \to 1$, so by dominated convergence
$$ \mathbb{E} L^a_{T_1} = 2 (1 - a) - 2 (-a)^+ . $$ {#eq:ltim-ray-knight-mean}
For $0 \le a < 1$ this is $2(1 - a)$, as part 2 says.

Simulation needs care here. The time $T_1$ has an infinite mean (@prop:ctm-first-passage): $\mathbb{P}(T_1 > t) = \mathbb{P}(\lvert B_t \rvert < 1)$ is of order $t^{-1/2}$. So Brownian paths on a fixed grid would sometimes need a huge number of steps to reach $1$. Knight worked with random walks, and so do we. Take the walk with the steps $+1$ and $-1$ from $0$, stopped when it reaches $n$. Replace each step down from $0$ by a step that stays at $0$. A step down from $0$ starts an excursion below $0$ that visits no site above $0$ and comes back to $0$, so this change keeps the number of visits to each site $j \ge 0$. With the step $1/n$ in space and $1/n^2$ in time, the time spent at $j$ divided by the width $1/n$ estimates the local time at $a = j/n$, as in @eq:ltim-band-average. The estimate is $v_j = V_j / n$, where $V_j$ is the number of visits to $j$.

::: algorithm alg:ltim-rayknight (The profile at the hitting time)
The function `RayKnight` adds $\delta = 1/n$ to `v[j]` at each visit to the site $j$ and stops at $n$.

```go file=examples/P6/localtime/localtime.go region=rayknight
for j < n {
    v[j] += delta
    if s.Uniform() >= 0.5 {
        j++
    } else if j > 0 {
        j--
    }
}
```
:::

For the walk the law of $V_j$ is exact. From $j$ the walk comes back to $j$ before $n$ unless its next step is up and it then reaches $n$ before $j$. This has the probability $\frac12 \cdot \frac{1}{n - j}$: the walk is a martingale, so from $j + 1$ it reaches $n$ before $j$ with the probability $1/(n - j)$. So $V_j$ is geometric, $\mathbb{E} V_j = 2(n - j)$, and $\mathbb{E} v_j = 2(1 - j/n)$. A geometric variable with a small success probability, divided by its mean, is nearly exponential, which is the discrete form of part 2. The walk takes $\sum_j \mathbb{E} V_j = n(n + 1)$ steps on average. With the seed $96$ and $n = 50$, $20000$ walks give the means of $v_j$ in the table below. The sample variance of $v_0$ is $3.7987$. The geometric law gives $4 (1 - \frac{1}{2n}) = 3.96$, and the limit law $4$; the standard error of the sample variance is about $0.08$, so the sample variance lies two standard errors below $3.96$, within the usual three.

| $a = j/n$ | $0$ | $0.2$ | $0.5$ | $0.8$ |
|---|---|---|---|---|
| mean of $v_j$ | $1.9750$ | $1.5751$ | $0.9945$ | $0.3962$ |
| standard error | $0.0138$ | $0.0110$ | $0.0070$ | $0.0027$ |
| $2(1 - a)$ | $2$ | $1.6$ | $1$ | $0.4$ |

All four means lie within three standard errors of @eq:ltim-ray-knight-mean. @fig:ltim-ray-knight shows one profile and the law of $v_0$.

::: figure fig:ltim-ray-knight {fig=p6-ltim-ray-knight width=0.95 panels=2}
(a) One profile $a \mapsto v_j$, $a = j/n$, of @alg:ltim-rayknight with $n = 100$ (solid), the means of $v_j$ over the $20000$ walks with $n = 50$ at every fifth level (dots), and the mean $2(1 - a)$ of @eq:ltim-ray-knight-mean (dashed). (b) The histogram of $v_0$ over the same $20000$ walks, with bins of width $0.5$, and the exponential density $\frac12 e^{-x/2}$ of part 2 (dashed).
:::

::: check chk:ltim-ray-knight
1. What is the law of $L^{1/2}_{T_1}$, and what is $\mathbb{P}(L^{1/2}_{T_1} > 1)$?
2. By @eq:ltim-ray-knight-mean, $\mathbb{E} L^a_{T_1} = 2$ for every $a \le 0$. Why does this fit the equation with $d = 0$ below the level $0$?
:::
