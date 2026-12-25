---
title: Local martingales
---

For a process $M$ and a [[stopping-time|stopping time]] $T$ (@def:ctm-stopping-time), the stopped process is $M^T_t = M_{T \wedge t}$. It follows $M$ up to the time $T$ and then stays at $M_T$. Many processes of this volume are martingales only after they are stopped, and the integrals of Chapter 2 are the main example. This section names them and shows how far they behave like martingales.

::: lemma lem:qvs-stopped (Stopped martingales)
Let $M$ be a continuous martingale and $T$ a stopping time. Then $M^T$ is a continuous martingale.
:::

::: proof
Let $s < t$. The variable $M_{T \wedge s}$ is $\mathcal{F}_s$-measurable: it is the progressive process $M$ (@prop:qvs-continuous-progressive) composed with the map $\omega \mapsto (T(\omega) \wedge s, \omega)$, which is measurable from $\mathcal{F}_s$ to $\mathcal{B}([0, s]) \otimes \mathcal{F}_s$. On $\{T \le s\}$ we have $M_{T \wedge t} = M_{T \wedge s}$. The time $T' = (T \wedge t) \vee s$ is a stopping time with $s \le T' \le t$, and $M_{T \wedge t} = M_{T'}$ on $\{T > s\}$. By optional stopping (@thm:ctm-optional-stopping), $\mathbb{E}[M_{T'} \mid \mathcal{F}_s] = M_s$. Since $\{T > s\} \in \mathcal{F}_s$,
$$ \mathbb{E}[M_{T \wedge t} \mid \mathcal{F}_s] = \mathbf{1}_{\{T \le s\}} M_{T \wedge s} + \mathbf{1}_{\{T > s\}} M_s = M_{T \wedge s} . $$
The variable $M_{T \wedge t}$ is integrable by @thm:ctm-optional-stopping with the bounded stopping time $T \wedge t$.
:::

::: definition def:qvs-local-martingale (Local martingale)
A continuous adapted process $M$ is a continuous **local martingale** if there are stopping times $T_1 \le T_2 \le \cdots$ with $T_n \to \infty$ almost surely such that $M^{T_n} - M_0$ is a martingale for each $n$. Such a sequence $(T_n)$ is a **localizing sequence** for $M$.
:::

The variable $M_0$ need not be integrable; it is taken off before the martingale property is asked. A continuous martingale is a local martingale, with $T_n = n$. If $(T_n)$ localizes $M$, then so does $(T_n \wedge S_n)$ for any stopping times $S_n \uparrow \infty$, by @lem:qvs-stopped applied to $M^{T_n} - M_0$. So the sum of two continuous local martingales is one, with the minimum of two localizing sequences, and a stopped continuous local martingale $M^S$ is one.

::: lemma lem:qvs-reduce (Reduction to bounded martingales)
Let $M$ be a continuous local martingale.

1. If $S$ is a stopping time with $\lvert M^S_t - M_0 \rvert \le c$ for all $t$, for a constant $c$, then $M^S - M_0$ is a martingale.
2. The times $T_n = \inf\{t \ge 0 : \lvert M_t - M_0 \rvert \ge n\}$ form a localizing sequence for $M$, and $\lvert M^{T_n} - M_0 \rvert \le n$.
:::

::: proof
1. Let $(R_k)$ localize $M$, and let $s < t$. By @lem:qvs-stopped, $M^{R_k \wedge S} - M_0$ is a martingale, so $\mathbb{E}[M_{R_k \wedge S \wedge t} - M_0 \mid \mathcal{F}_s] = M_{R_k \wedge S \wedge s} - M_0$. As $k \to \infty$, $R_k \wedge S \wedge t \to S \wedge t$, and by continuity $M_{R_k \wedge S \wedge t} \to M_{S \wedge t}$. All these variables minus $M_0$ are bounded by $c$, so conditional dominated convergence (@prop:cexp-convergence) gives $\mathbb{E}[M_{S \wedge t} - M_0 \mid \mathcal{F}_s] = M_{S \wedge s} - M_0$.
2. $T_n$ is the hitting time of the closed set $[n, \infty)$ by the continuous adapted process $\lvert M - M_0 \rvert$, so it is a stopping time (@prop:ctm-hitting-times). The times increase with $n$. A continuous path is bounded on each $[0, t]$, so $T_n > t$ for large $n$, and $T_n \to \infty$. By continuity $\lvert M^{T_n} - M_0 \rvert \le n$, and part 1 finishes the proof.
:::

@fig:qvs-localizing shows the times $T_n$ on one path.

::: figure fig:qvs-localizing {fig=p6-qvs-localizing width=0.95}
A continuous path $M$ with $M_0 = 0$ and the levels $\pm 1$, $\pm 2$, $\pm 3$ (dotted). The marks show the first times $T_1 < T_2 < T_3$ at which $\lvert M \rvert$ reaches $1$, $2$ and $3$. The stopped path $M^{T_2}$ (solid) stays at its value at $T_2$ after that time, and the rest of $M$ is dashed.
:::

::: proposition prop:qvs-supermartingale (Bounded local martingales and local martingales bounded below)
Let $M$ be a continuous local martingale.

1. If there is an integrable $Y$ with $\lvert M_t \rvert \le Y$ for all $t$, then $M$ is a martingale. In particular a bounded continuous local martingale is a martingale.
2. If $M_0$ is integrable and $M_t \ge -c$ for all $t$, for a constant $c$, then $M$ is a supermartingale.
:::

Both parts pass to the limit in $\mathbb{E}[M_{T_n \wedge t} \mid \mathcal{F}_s] = M_{T_n \wedge s}$, part 1 by dominated convergence and part 2 by Fatou's lemma. @exr:qvs-bounded-martingale and @exr:qvs-bounded-below give the details. The next theorem is the reason why a local martingale and a process of finite variation can be told apart.

::: theorem thm:qvs-fv-constant (Local martingales of finite variation)
A continuous local martingale that is a process of finite variation is constant: $M_t = M_0$ for all $t$.
:::

::: proof
$M - M_0$ is again a continuous local martingale of finite variation, so we may take $M_0 = 0$. Let $V$ be the variation process of $M$, and let $S_n = \inf\{t \ge 0 : \lvert M_t \rvert + V_t \ge n\}$. As in @lem:qvs-reduce, $S_n$ is a stopping time, $S_n \to \infty$, and $N = M^{S_n}$ is a martingale with $\lvert N_t \rvert \le n$ and $V_t(N) \le n$ for all $t$.

Fix $t$ and a partition $0 = t_0 < \cdots < t_m = t$, and write $\Delta_k = N_{t_k} - N_{t_{k-1}}$. For $k \ge 1$, $\mathbb{E}[N_{t_{k-1}} \Delta_k] = \mathbb{E}\big[N_{t_{k-1}} \, \mathbb{E}[\Delta_k \mid \mathcal{F}_{t_{k-1}}]\big] = 0$, so $\mathbb{E}[N_{t_k}^2 - N_{t_{k-1}}^2] = \mathbb{E}[\Delta_k^2]$. Adding over $k$,
$$ \mathbb{E}[N_t^2] = \mathbb{E}\Big[\sum_{k=1}^m \Delta_k^2\Big] \le \mathbb{E}\Big[\max_k \lvert \Delta_k \rvert \sum_{k=1}^m \lvert \Delta_k \rvert\Big] \le n \, \mathbb{E}\big[\max_k \lvert \Delta_k \rvert\big] . $$
Each path of $N$ is uniformly continuous on $[0, t]$, so $\max_k \lvert \Delta_k \rvert \to 0$ as the mesh tends to $0$. The maximum is at most $2n$, so by dominated convergence $\mathbb{E}[N_t^2] = 0$. Hence $M_{S_n \wedge t} = 0$ almost surely for each $t$, and letting $n \to \infty$, $M_t = 0$ almost surely. Taking all rational $t$ at once and using continuity, $M_t = 0$ for all $t$ almost surely.
:::

So a nonconstant continuous local martingale has, with positive probability, paths of infinite variation, like the Brownian paths of @prop:bpth-infinite-variation.

::: definition def:qvs-strict (Strict local martingale)
A continuous local martingale that is not a martingale is a **strict local martingale**.
:::

A martingale has a constant mean. The next example has a mean that falls to $0$, so it is strict.

::: example ex:qvs-inverse-norm (The inverse distance of Brownian motion in three dimensions)
Let $B$ be a Brownian motion in $\mathbb{R}^3$ (@def:bmc-brownian-rd) started at $x$ with $\lvert x \rvert = 1$. By @prop:ctm-recurrence, almost surely $B_t \ne 0$ for all $t$ and $\lvert B_t \rvert \to \infty$. So $M_t = 1/\lvert B_t \rvert$ is a continuous adapted process with $M_0 = 1$ and $M_t \to 0$. @sec:itof-bessel proves that $M$ is a local martingale. Its mean is computed here.

By the rotation invariance of the Gaussian density we may take $x = (1, 0, 0)$. In spherical coordinates $y$ has the length $\rho$ and the angle $\theta$ with $x$, so $\lvert y - x \rvert^2 = \rho^2 - 2\rho \cos\theta + 1$, and
$$ \mathbb{E}[M_t] = \frac{1}{(2\pi t)^{3/2}} \int_0^\infty \int_0^\pi \frac{1}{\rho} \, e^{-(\rho^2 - 2\rho\cos\theta + 1)/2t} \, 2\pi \rho^2 \sin\theta \, d\theta \, d\rho . $$
The inner integral is $\int_0^\pi e^{\rho \cos\theta / t} \sin\theta \, d\theta = \frac{t}{\rho} (e^{\rho/t} - e^{-\rho/t})$. Hence
$$ \mathbb{E}[M_t] = \frac{1}{\sqrt{2\pi t}} \int_0^\infty \big( e^{-(\rho - 1)^2/2t} - e^{-(\rho + 1)^2/2t} \big) \, d\rho = 2\Phi\big(1/\sqrt t\big) - 1 , $$ {#eq:qvs-inverse-norm-mean}
since the two integrals are $\mathbb{P}(\sqrt t Z > -1) = \Phi(1/\sqrt t)$ and $\mathbb{P}(\sqrt t Z > 1) = 1 - \Phi(1/\sqrt t)$ for a standard normal $Z$ with the distribution function $\Phi$. At $t = 1$ the mean is $2\Phi(1) - 1 = 0.6827$, and at $t = 4$ it is $2\Phi(\frac12) - 1 = 0.3829$. The Go package gives the sample means $0.6823$ and $0.3832$ of $200000$ draws of $B_t$ (seed $7$). The mean falls from $1$ to $0$, so $M$ is a strict local martingale. By @prop:qvs-supermartingale it is a supermartingale, since $M \ge 0$.
:::

::: algorithm alg:qvs-inverse-norm (The mean of the inverse distance)
The function `InverseNormMean` evaluates @eq:qvs-inverse-norm-mean for a start at the distance $r$, where the formula becomes $(2\Phi(r/\sqrt t) - 1)/r$ by Brownian scaling.

```go file=examples/P6/paths/paths.go region=strict
// Phi is the standard normal distribution function.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// InverseNormMean returns the mean of 1/|B_t| for a Brownian motion in R^3
// that starts at the distance r from 0, which is (2 Phi(r/sqrt(t)) - 1)/r.
func InverseNormMean(t, r float64) float64 {
    return (2*Phi(r/math.Sqrt(t)) - 1) / r
}
```
:::

@fig:qvs-strict plots the mean against $t$.

::: figure fig:qvs-strict {fig=p6-qvs-strict width=0.95}
The mean $2\Phi(1/\sqrt t) - 1$ of $1/\lvert B_t \rvert$ for a Brownian motion in $\mathbb{R}^3$ started at distance $1$ from $0$, for $0 \le t \le 10$ (solid), below the constant mean $1$ that a martingale would keep (dashed). The dots are the sample means at $t = 1$ and $t = 4$.
:::

::: check chk:qvs-local-martingales
1. Let $M$ be a continuous local martingale with $M_0 = 0$ and $\lvert M_t \rvert \le 5$ for all $t$. Find $\mathbb{E}[M_7]$.
2. Use @eq:qvs-inverse-norm-mean to find $\mathbb{E}[1/\lvert B_{1/4} \rvert]$ for the motion of @ex:qvs-inverse-norm.
:::
