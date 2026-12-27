---
title: Exercises
---

::: exercise exr:ltim-mean-zero {level=1}
Let $B$ be a Brownian motion from $0$. Use @eq:ltim-mean at $a = 0$ to show $\mathbb{E} L^0_t = \sqrt{2t/\pi}$. Check that this is also $\mathbb{E} S_t$, as @thm:ltim-levy requires.
:::

::: exercise exr:ltim-plus-negative {level=1}
Use @eq:ltim-plus at the level $a = -0.5$ and the value of $\mathbb{E} L^{0.5}_1$ from @ex:ltim-plus to compute $\mathbb{E} (B_1 + 0.5)^+$. Check the answer against $\varphi(0.5) + 0.5 \, \Phi(0.5)$.
:::

::: exercise exr:ltim-support {level=1}
Let $X$ be a continuous semimartingale, $a \in \mathbb{R}$, $t > 0$, and $g_t = \sup\{s \le t : X_s = a\}$, with $\sup \emptyset = 0$. Show that $L^a_t = L^a_{g_t}$ almost surely. So the local time at time $t$ is already reached at the last visit to $a$ before $t$.
:::

::: exercise exr:ltim-levy-prob {level=1}
Use @thm:ltim-levy to find the median of $L^0_1$, the probability $\mathbb{P}(L^0_4 > 1)$, and the mean $\mathbb{E} L^0_4$.
:::

::: exercise exr:ltim-occupation-interval {level=2}
Let $B$ be a Brownian motion from $0$ and $g \ge 0$ continuous with compact support. Take means in @eq:ltim-occupation and use @thm:fub-fubini to show $\int g(a) \, \mathbb{E} L^a_t \, da = \int g(a) \int_0^t p_s(a) \, ds \, da$. Deduce $\mathbb{E} L^a_t = \int_0^t p_s(a) \, ds$ for every $a$. Which property of $a \mapsto \mathbb{E} L^a_t$ do you need, and where does @eq:ltim-mean give it?
:::

::: exercise exr:ltim-mean-closed {level=2}
Differentiate @eq:ltim-mean in $t$ and show $\partial_t \, \mathbb{E} L^a_t = p_t(a)$, in agreement with @exr:ltim-occupation-interval. Then show that $a \mapsto \mathbb{E} L^a_t$ is largest at $a = 0$ and integrates to $t$ over $\mathbb{R}$.
:::

::: exercise exr:ltim-skorokhod-lipschitz {level=2}
Let $y, y'$ be continuous on $[0, \infty)$ with $y(0), y'(0) \ge 0$, and let $(z, l)$ and $(z', l')$ be their pairs from @lem:ltim-skorokhod. Show that for every $t$
$$ \sup_{s \le t} \lvert l(s) - l'(s) \rvert \le \sup_{s \le t} \lvert y(s) - y'(s) \rvert , \qquad \sup_{s \le t} \lvert z(s) - z'(s) \rvert \le 2 \sup_{s \le t} \lvert y(s) - y'(s) \rvert . $$
Find an example in which the second bound is attained.
:::

::: exercise exr:ltim-reflected-start {level=2}
Let $B$ be a Brownian motion from $x \in \mathbb{R}$. Show that $\lvert B_t \rvert = \lvert x \rvert + W_t + L^0_t$ with $W = \int \operatorname{sgn}(B) \, dB$ a Brownian motion from $0$, and that $\lvert B \rvert$ is a reflected Brownian motion from $\lvert x \rvert$ in the sense of @def:ltim-reflected.
:::

::: exercise exr:ltim-abs-local-time {level=2}
Let $B$ be a Brownian motion from $0$ and $Y = \lvert B \rvert$. Apply @thm:ltim-tanaka to the semimartingale $Y$ at the level $0$ and show $L^0_t(Y) = 2 L^0_t(B)$. Where does the convention $\operatorname{sgn}(0) = -1$ enter?
:::

::: exercise exr:ltim-square-plus {level=2}
Use @thm:ltim-ito-tanaka with $f(x) = (x^+)^2$ to show
$$ (B_t^+)^2 = 2 \int_0^t B_s^+ \, dB_s + \int_0^t \mathbf{1}\{B_s > 0\} \, ds . $$
Why does no local time appear, although $f''$ jumps at $0$?
:::

::: exercise exr:ltim-one-sided {level=2}
Let $B$ be a Brownian motion from $0$. Show that almost surely, for all $t$,
$$ \lim_{\varepsilon \downarrow 0} \frac{1}{\varepsilon} \int_0^t \mathbf{1}\{0 \le B_s < \varepsilon\} \, ds = L^0_t . $$
:::

::: exercise exr:ltim-drift {level=2}
Let $\mu \in \mathbb{R}$ and $X_t = B_t + \mu t$ with $B$ a Brownian motion from $0$. Show
$$ \mathbb{E} L^0_t(X) = \int_0^t \frac{1}{\sqrt{2 \pi s}} \, e^{-\mu^2 s / 2} \, ds . $$
For continuity in $a$, use @eq:ltim-tanaka for $X$ and dominated convergence.
:::

::: exercise exr:ltim-joint-law {level=3}
From @eq:ctm-joint-density, find the density of $(S_1, S_1 - B_1)$. Deduce, by @thm:ltim-levy, the density of $(L^0_1, \lvert B_1 \rvert)$, and show that $L^0_1 + \lvert B_1 \rvert$ has the density $2 r^2 \varphi(r)$ for $r > 0$. This is the law of the length of a standard normal vector in $\mathbb{R}^3$.
:::

::: exercise exr:ltim-moment-bound {level=3}
Let $B$ be a Brownian motion from any point, $a < b$, $T > 0$ and $m \ge 1$. Show
$$ \mathbb{E} \Big( \int_0^T \mathbf{1}_{(a, b]}(B_s) \, ds \Big)^m \le m! \, (b - a)^m \Big( \frac{2T}{\pi} \Big)^{m/2} . $$
Write the $m$-th power as $m!$ times an integral over $s_1 < \dots < s_m$, and use the Markov property at $s_{m-1}, \dots, s_1$. Deduce that the moments of $L^\varepsilon_T$ in @eq:ltim-band are bounded uniformly in $\varepsilon$.
:::

::: exercise exr:ltim-filtration {level=3}
Let $(X, B)$ solve Tanaka's equation. Show $\lvert X_t \rvert = B_t + \max_{s \le t} (-B_s)$ for all $t$, almost surely, and deduce that the completed filtrations of $B$ and of $\lvert X \rvert$ are equal. Then show that $\mathbb{P}(X_t > 0 \mid \mathcal{F}^B_t) = \frac12$ almost surely for $t > 0$.
:::

::: exercise exr:ltim-exp-law {level=4}
Let $B$ be a Brownian motion from $0$, $0 \le a < 1$ and $\lambda > 0$. Show that
$$ Y_t = \big( 1 + 2 \lambda (B_t - a)^+ \big) \, e^{-\lambda L^a_t} $$
satisfies $dY_t = 2 \lambda e^{-\lambda L^a_t} \mathbf{1}\{B_t > a\} \, dB_t$. Stop at $T_1$ and deduce $\mathbb{E} e^{-\lambda L^a_{T_1}} = 1 / (1 + 2 \lambda (1 - a))$. This proves part 2 of @thm:ltim-ray-knight.
:::

::: exercise exr:ltim-compute {level=2 compute=true}
With the generator of `examples/P6/localtime` and the seed $91$, draw $1000$ Brownian paths on $[0, 1]$ with $2^{16}$ steps. For each path compute the band estimates of @eq:ltim-band at $0$ for $\varepsilon = 0.1$, $0.03$, $0.01$ and the sum of @alg:ltim-tanaka. Compare each mean with its exact value $\frac{1}{2\varepsilon} \int_0^1 \mathbb{P}(\lvert B_s \rvert < \varepsilon) \, ds$ and with $\sqrt{2/\pi}$. Which estimates can tell their bias from the noise?
:::

::: exercise exr:ltim-lean {level=2 lean=true}
For a sequence $y_0, y_1, \ldots$ of reals let $l_0 = \max(0, -y_0)$ and $l_{k+1} = \max(l_k, -y_{k+1})$, the pushing term of @alg:ltim-skorokhod. Prove in Lean with Mathlib that $l$ is increasing, that $y_k + l_k \ge 0$, that $l_0 = 0$ when $y_0 \ge 0$, and that $l_{k+1} > l_k$ implies $y_{k+1} + l_{k+1} = 0$.
:::

## Talk about it

- Local time is the density of the occupation measure, yet $L^0_t$ is also a running maximum by @thm:ltim-levy. Which of the two pictures explains better why $L^0$ is constant on long stretches?
- Tanaka's formula adds a term that Itô's formula does not see. Where else do kinks appear, in option payoffs, in reflected queues or in absolute values in statistics?
- The driving motion of Tanaka's equation knows $\lvert X \rvert$ but not the sign of $X$. Can you think of a model in which the hidden sign matters?
- Project: with `RayKnight` of `examples/P6/localtime`, estimate the correlation of $v_j$ and $v_k$ for two levels $j < k$, and compare it with the correlation of $\lvert W_{1 - j/n} \rvert^2$ and $\lvert W_{1 - k/n} \rvert^2$ for a planar Brownian motion $W$.
