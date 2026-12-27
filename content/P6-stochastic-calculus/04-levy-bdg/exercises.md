---
title: Exercises
---

::: exercise exr:bdg-sgn-pair {level=1}
Let $B$ be a Brownian motion in $\mathbb{R}$ from $0$, and $Y = \int \operatorname{sgn}(B) \, dB$ as in @eq:bdg-sgn. Show that $Y$ is a Brownian motion with @thm:bdg-levy, and compute $\langle B, Y \rangle_t$. Show that $\mathbb{E} \langle B, Y \rangle_t = 0$ but $\langle B, Y \rangle_t \ne 0$ with positive probability, and conclude that $(B, Y)$ is not a Brownian motion in $\mathbb{R}^2$.
:::

::: exercise exr:bdg-sum {level=1}
Let $(B^1, B^2)$ be a Brownian motion in $\mathbb{R}^2$ from $0$. Show with @thm:bdg-levy that $X = (B^1 + B^2)/\sqrt2$ and $Y = (B^1 - B^2)/\sqrt2$ are Brownian motions, and that the pair $(X, Y)$ is a Brownian motion in $\mathbb{R}^2$.
:::

::: exercise exr:bdg-exp-clock {level=1}
Let $M_t = \int_0^t e^s \, dB_s$. Compute $\langle M \rangle_t$ and its inverse $\tau_s$ of @eq:bdg-clock. Write $M_t = W_{\langle M \rangle_t}$ with the Brownian motion $W$ of @thm:bdg-dds, and find the law of $M_t$.
:::

::: exercise exr:bdg-sup-four {level=1}
Show with @cor:ctm-maximum and scaling that $\mathbb{E} \sup_{s \le 4} B_s = 2 \sqrt{2/\pi} = 1.5958$. Is the sample mean $1.6029$, standard error $0.0038$, of @ex:bdg-sup-values consistent with this value?
:::

::: exercise exr:bdg-bracket-square {level=2}
Let $M$ be a continuous martingale with $M_0 = 0$ and $\langle M \rangle_t = t^2$. Show that $M_t = W_{t^2}$ for a Brownian motion $W$, and that $M_t$ is normal with mean $0$ and variance $t^2$. Find a stochastic integral $\int_0^t H_s \, dB_s$ with this bracket.
:::

::: exercise exr:bdg-rotation {level=2}
Let $B$ be a Brownian motion in $\mathbb{R}^d$ from $0$.

1. Prove @prop:bmc-rotation with @thm:bdg-levy: for an orthogonal $d \times d$ matrix $Q$, $QB$ is a Brownian motion.
2. Let $(O_s)$ be a progressive process whose values are orthogonal $d \times d$ matrices. Show that $X_t = \int_0^t O_s \, dB_s$, with the components $X^i = \sum_k \int O^{ik} \, dB^k$, is a Brownian motion in $\mathbb{R}^d$.
3. For $d = 2$, let $O_s$ be the rotation by the angle $B^1_s$. Is $X$ a Brownian motion? Is $X$ equal to $B$?
:::

::: exercise exr:bdg-cauchy-map {level=2}
Let $f(z) = (z - i)/(z + i)$.

1. Show that $f$ is analytic on the upper half plane $H$ and maps it one to one onto the open unit disc $D$. Show also that $f(i) = 0$ and that $f$ maps the real line onto the unit circle without the point $1$.
2. Let $Z$ be a complex Brownian motion from $i$, and $T$ its exit time of $H$. The function $f$ is not analytic on all of $\mathbb{C}$, so @thm:bdg-conformal does not apply as stated. Follow its proof for the stopped process $f(Z_{t \wedge T})$, and use part 2 of @exr:bdg-finite-clock to write $f(Z_{t \wedge T}) = W_{A_{t \wedge T}}$ with a complex Brownian motion $W$ from $0$. Deduce that $f(Z_T)$ is the exit point of $D$ by $W$, which is uniform on the circle by @prop:bmc-rotation.
3. Deduce that $Z_T$ has the Cauchy density $1/(\pi (1 + x^2))$, as in @prop:bdg-cauchy-exit.
:::

::: exercise exr:bdg-p-two {level=2}
Let $M$ be a continuous local martingale with $M_0 = 0$, and $\tau$ a stopping time. Prove $\mathbb{E} \langle M \rangle_\tau \le \mathbb{E} (M^*_\tau)^2 \le 4 \, \mathbb{E} \langle M \rangle_\tau$, the case $p = 2$ of @thm:bdg-bdg with the constants of @eq:bdg-two. Begin with $M^\tau$ bounded with a bounded bracket, and use Doob's inequality @eq:qvs-doob-infinity and @prop:qvs-h2-bracket.
:::

::: exercise exr:bdg-lil {level=2}
Let $M$ be a continuous local martingale with $M_0 = 0$ and $\langle M \rangle_\infty = \infty$ almost surely. Show with @thm:bdg-dds and @thm:bpth-lil that almost surely
$$ \limsup_{t \to \infty} \frac{M_t}{\sqrt{2 \langle M \rangle_t \log \log \langle M \rangle_t}} = 1 . $$
Apply this to $M_t = \int_0^t e^s \, dB_s$.
:::

::: exercise exr:bdg-sup-abs-t {level=2}
Show that $\mathbb{E} \sup_{s \le t} \lvert B_s \rvert = \sqrt{\pi t/2}$ for $t > 0$. Use @prop:bdg-sup-abs and @thm:brown-invariance.
:::

::: exercise exr:bdg-poisson {level=2}
Let $N$ be a Poisson process with rate $1$, and $M_t = N_t - t$. By @prop:qvs-poisson-brackets, $M$ and $M_t^2 - t$ are martingales. Show that $M$ is not a Brownian motion in two ways: by the paths, and by the law of $M_1$, whose values lie in $\{-1, 0, 1, 2, \dots\}$. Which hypothesis of @thm:bdg-levy fails?
:::

::: exercise exr:bdg-integral-ui {level=2}
Let $H$ be progressive with $\mathbb{E} (\int_0^\infty H_s^2 \, ds)^{1/2} < \infty$.

1. Show that $M = \int H \, dB$ is a uniformly integrable martingale on $[0, \infty)$.
2. Let $\xi \ge 1$ be an $\mathcal{F}_0$-measurable variable with $\mathbb{P}(\xi > x) = x^{-3/4}$ for $x \ge 1$, and $H_s = \mathbf{1}_{\{s \le \xi\}}$. Show that $M$ is uniformly integrable, but $\mathbb{E} \langle M \rangle_\infty = \infty$, so that $M$ is not in $\mathbb{H}^2$.
:::

::: exercise exr:bdg-upper-constant {level=3}
Let $p \ge 2$.

1. Complete the proof of @eq:bdg-ito-bound. Check that $\lvert x \rvert^p$ is in $C^2$, that the stochastic integral has mean $0$, and where $\mathbb{E} X^p < \infty$ is used. Remove the assumption that $M$ and its bracket are bounded.
2. Compute $K_4$ and $K_4^2$, and compare with the constant $C_4 = 2^{15}$ of the proof of @thm:bdg-bdg and with the value $\mathbb{E} (B^*_1)^4 = 5.9337$ of @ex:bdg-ratio.
:::

::: exercise exr:bdg-finite-clock {level=3}
Let $M$ be a continuous local martingale with $M_0 = 0$, and suppose that $\langle M \rangle_\infty < \infty$ with positive probability. Let $\beta$ be a Brownian motion independent of $\mathcal{F}_\infty$, and put $\rho = \langle M \rangle_\infty$.

1. Define $W$ as in @sec:bdg-dds: $W_s = M_{\tau_s}$ for $s < \rho$ and $W_s = M_\infty + \beta_s - \beta_\rho$ for $s \ge \rho$. Show that $W$ is a Brownian motion and that $M_t = W_{\langle M \rangle_t}$ for all $t$. Use the filtration $\mathcal{G}_s = \mathcal{F}_{\tau_s} \vee \sigma(\beta_r : r \le s)$, and show that $W$ and $W_s^2 - s$ are continuous martingales for it.
2. Let $N$ be a second continuous local martingale with $N_0 = 0$, $\langle N \rangle = \langle M \rangle$ and $\langle M, N \rangle = 0$, and let $\beta = (\beta^1, \beta^2)$ be a Brownian motion in $\mathbb{R}^2$ independent of $\mathcal{F}_\infty$. Build $W^1$ from $M$ and $\beta^1$, and $W^2$ from $N$ and $\beta^2$, as in part 1. Show that $(W^1, W^2)$ is a Brownian motion in $\mathbb{R}^2$.
:::

::: exercise exr:bdg-cosh {level=3}
Let $\tau$ be the exit time of $(-1, 1)$ by $B$ from $0$.

1. Show that $\cosh(\theta B_t) \, e^{-\theta^2 t/2}$ is a martingale for each real $\theta$.
2. Deduce $\mathbb{E} \, e^{-\lambda \tau} = 1/\cosh \sqrt{2 \lambda}$ for $\lambda \ge 0$ by optional stopping, without @eq:ctm-exit-transform.
3. Expand both sides in powers of $\lambda$ and find $\mathbb{E} \tau$ and $\mathbb{E} \tau^2$.
:::

::: exercise exr:bdg-knight {level=4}
Knight's theorem [@knight1971]. Let $M^1, \dots, M^d$ be continuous local martingales with $M^i_0 = 0$, $\langle M^i, M^j \rangle = 0$ for $i \ne j$ and $\langle M^i \rangle_\infty = \infty$ for each $i$. Let $W^i$ be the Brownian motion of @thm:bdg-dds for $M^i$. Show that $W^1, \dots, W^d$ are independent. For step functions $f_1, \dots, f_d$ on $[0, \infty)$ with compact support, consider the exponential martingale of $\sum_k \int f_k(\langle M^k \rangle_t) \, dM^k_t$, and show that $\mathbb{E} \exp(i \sum_k \int f_k \, dW^k) = \exp(-\frac12 \sum_k \int f_k^2 \, ds)$.
:::

::: exercise exr:bdg-grid-bias {level=2 compute=true}
Estimate $\mathbb{E} \max_{k \le n} \lvert B_{k/n} \rvert$ from $4000$ grid paths of $n$ steps on $[0, 1]$, for $n = 100$, $1000$ and $10000$. On each path also draw the true maximum by @alg:bdg-bridge, and estimate the bias $\mathbb{E} (B^*_1 - \max_k \lvert B_{k/n} \rvert)$ from the differences on the same paths. Compare the bias with $0.5826/\sqrt{n}$, the shift of Siegmund's correction in @exr:brown-grid-max, and explain why the differences give a much smaller standard error than the grid means.
:::

::: exercise exr:bdg-gaussian-lean {level=2 lean=true}
Prove in Lean with Mathlib that $\int_{\mathbb{R}} e^{-x^2/(2t)} \, dx = \sqrt{2 \pi t}$ for $t > 0$. Start from the theorem `integral_gaussian`, which gives $\int e^{-b x^2} \, dx = \sqrt{\pi/b}$.
:::

## Talk about it

- Lévy's characterization says that a continuous martingale is Brownian motion as soon as its bracket is $t$. Which properties of Brownian motion, such as independent increments or normal laws, does the theorem give for free, and which hypothesis does the work?
- By @thm:bdg-dds, every continuous local martingale is a Brownian motion that runs on its own clock. What does this say about the paths of a stock price model $\int \sigma_s \, dB_s$, and what does it not say about its law at a fixed time?
- @thm:bdg-bdg holds for all $p > 0$ for continuous martingales, while the discrete inequalities can fail for $p < 1$. Where does the proof of @lem:bdg-good-lambda use continuity?
- Project: change `HalfPlaneExit` of `examples/P6/maxima` to estimate the exit law of a complex Brownian motion from $1 + i$ for the quarter plane $\{x > 0, y > 0\}$. Find the exact law with @thm:bdg-conformal and the map $z \mapsto z^2$, and compare.
