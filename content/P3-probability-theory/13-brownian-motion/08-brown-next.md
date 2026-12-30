---
title: Where to go next
---

@sec:brown-scaling-walks showed that the rescaled walks have the finite-dimensional laws of Brownian motion in the limit. @sec:brown-martingales showed that their maxima have the law of $\lvert B_1 \rvert$ in the limit. Both are shadows of one theorem about the whole path. Let $\widetilde{W}_n$ be the walk $S_k / \sqrt{n}$ at the times $k/n$, joined by straight lines, so that $\widetilde{W}_n$ is a random element of $C[0, 1]$ with the uniform metric.

::: proposition prop:brown-donsker (Donsker's invariance principle)
Let $\xi_1, \xi_2, \ldots$ be independent and identically distributed with the mean $0$ and the variance $1$. Then the laws of $\widetilde{W}_n$ on $C[0, 1]$ converge weakly to the Wiener measure on $C[0, 1]$.
:::

::: lean prop:brown-donsker
:::

We state this without proof [@donsker1951; @billingsley1999, Theorem 8.2]. The proof adds tightness to @prop:brown-walk-fdd: the paths of $\widetilde{W}_n$ must not oscillate too much, uniformly in $n$. Prokhorov's theorem (@thm:wconv-prokhorov) then gives the limit. P4 proves it.

The theorem turns walk results into Brownian results and back. The map $w \mapsto \max_{t \le 1} w(t)$ is continuous on $C[0, 1]$, so by the mapping theorem (@thm:wconv-mapping), $\max_{t \le 1} \widetilde{W}_n(t) = M_n / \sqrt{n}$ tends in law to $\max_{t \le 1} B_t$. With @eq:brown-walk-max-limit this proves @prop:brown-maximum at $t = 1$. Here is the meaning of the name: the limit of a functional of the walk does not depend on the law of the steps. So we may compute it for the simple walk, where the reflection principle is exact, and use it for any steps with the mean $0$ and the variance $1$.

## Where the chapter is used

- P4 Stochastic Processes builds Brownian motion in more ways and proves the strong Markov property, Blumenthal's law, the law of the iterated logarithm and Donsker's theorem. It treats martingales in continuous time, Lévy processes and diffusions.
- Stochastic calculus starts from @thm:brown-quadratic-variation. Itô's integral $\int_0^t H_s \, dB_s$ exists as an $L^2$ limit because the squares of the increments add up to $t$, and Itô's formula has the extra term $\frac12 f''(B_t) \, dt$ for the same reason.
- P7 Mathematical Statistics uses the Brownian bridge $B_t - tB_1$ of @sec:brown-simulation. The empirical distribution function of $n$ samples, centred and multiplied by $\sqrt{n}$, tends to a bridge. The Kolmogorov-Smirnov test uses the law of its maximum.
- P8 High-Dimensional Probability studies the suprema of Gaussian processes, as @prop:brown-gaussian-tail and the bound in the proof of @thm:brown-levy-construction did for one level of tents.
- N16 Ergodic Theory uses the shift of @thm:brown-invariance, which preserves the Wiener measure.

## The milestone again

The milestone of this volume is the convergence of martingales with uniform integrability (@thm:mconv-ui). Brownian motion gives a clear example where a martingale converges but not in $L^1$. Fix $\theta \ne 0$ and let $X_t = \exp(\theta B_t - \theta^2 t / 2)$. By @prop:brown-martingales, $X$ is a positive martingale, and $\mathbb{E} X_t = 1$ for each $t$. By @prop:brown-lln,
$$ \theta B_t - \frac{\theta^2 t}{2} = t \Big( \theta \frac{B_t}{t} - \frac{\theta^2}{2} \Big) \to -\infty , $$
so $X_t \to 0$ almost surely. On the integer times, $(X_n)$ is a positive martingale. @prop:mconv-supermartingale says that such a martingale converges almost surely, and here the limit is $0$. The limit has the mean $0$, not $1$, so the convergence is not in $L^1$. By @thm:mconv-ui the family $(X_n)$ is not uniformly integrable. Most of the mass of $X_t$ sits on rare paths where $B_t$ is near $\theta t$, as large as $e^{\theta^2 t / 2}$ there.

The exit problem of @prop:brown-exit used the other side of the theorem. There the stopped martingale $B_{\tau \wedge N}$ was bounded, hence uniformly integrable, and optional stopping held at $\tau$.

::: check chk:brown-next
1. Is the map $w \mapsto w(1)$ continuous on $C[0, 1]$? What does Donsker's theorem say about $\widetilde{W}_n(1)$?
2. For $\theta = 1$, find $\mathbb{P}(X_t \ge 1)$ in terms of $\Phi$, and its limit as $t \to \infty$.
3. Is the map $w \mapsto \int_0^1 w(t) \, dt$ continuous on $C[0, 1]$? What is the limit law of $\int_0^1 \widetilde{W}_n(t) \, dt$?
:::
