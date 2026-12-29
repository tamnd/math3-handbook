---
title: "Invariant laws, Langevin and time reversal"
---

A probability measure $\pi$ on $\mathbb{R}^d$ is invariant for an Itô diffusion if $\int P_t f \, d\pi = \int f \, d\pi$ for all $t \ge 0$ and all bounded Borel $f$. Then the path from a point drawn from $\pi$ has the law $\pi$ at every time. For $f \in C^2_c$, @eq:fkac-backward-derivative and Fubini's theorem give
$$ \begin{aligned} 0 = \int (P_t f - f) \, d\pi &= \int_0^t \int P_s \mathcal{L} f \, d\pi \, ds \\ &= t \int \mathcal{L} f \, d\pi . \end{aligned} $$
So $\int \mathcal{L} f \, d\pi = 0$. If $\pi$ has a density $q \in C^2$, $b \in C^1$ and $a \in C^2$, then $\int f \, \mathcal{L}^* q \, dy = 0$ for all $f \in C^2_c$, and $\mathcal{L}^* q = 0$ as at the end of the proof of @thm:fkac-forward.

::: definition def:fkac-langevin (Langevin diffusion)
Let $U \in C^2(\mathbb{R}^d)$ have a Lipschitz gradient, and let $\int (1 + \lvert x \rvert) e^{-U(x)} \, dx < \infty$. The **Langevin diffusion** for $U$ is the Itô diffusion
$$ dX_t = -\nabla U(X_t) \, dt + \sqrt 2 \, dB_t . $$ {#eq:fkac-langevin}
Its generator is $\mathcal{L} f = \Delta f - \nabla U \cdot \nabla f$. The Gibbs law of $U$ is $\pi(dx) = Z^{-1} e^{-U(x)} \, dx$, with $Z = \int e^{-U} \, dx$.
:::

The drift pushes the path downhill on $U$, the noise spreads it, and the two balance at the Gibbs law.

::: proposition prop:fkac-gibbs (The Gibbs law is invariant)
Let $X$ be the Langevin diffusion for $U$, and $\pi$ the Gibbs law.

1. $\int \mathcal{L} g \, d\pi = 0$ for every bounded $g \in C^2$ with bounded first and second derivatives.
2. If also $U \in C^3$ and the second and third derivatives of $U$ are bounded, then $\pi$ is invariant.
:::

::: proof
*Part 1.* As $\nabla U$ is Lipschitz, $\lvert \nabla U(x) \rvert \le c (1 + \lvert x \rvert)$, so $\mathcal{L} g \, e^{-U}$ is integrable, and $e^{-U} \mathcal{L} g = \nabla \cdot (e^{-U} \nabla g)$. Let $\psi \in C^2_c$ be $1$ on the unit ball, and $\psi_r(x) = \psi(x/r)$. Integration by parts gives
$$ \begin{aligned} &\int \psi_r \, \nabla \cdot (e^{-U} \nabla g) \, dx \\ &\qquad = -\int e^{-U} \, \nabla \psi_r \cdot \nabla g \, dx . \end{aligned} $$
The right side is at most $Z \sup \lvert \nabla \psi \rvert \sup \lvert \nabla g \rvert / r$, and dominated convergence as $r \to \infty$ gives $\int \mathcal{L} g \, e^{-U} \, dx = 0$.

*Part 2.* The smoothness theorem of Section 12.3 [@friedman1975b, Chapter 5] applies to $-\nabla U$ and $\sigma = \sqrt 2 \, I$. So for $f \in C^2_c$, $u(t, x) = P_t f(x)$ is in $C^{1,2}$ with bounded first and second $x$-derivatives on $[0, T] \times \mathbb{R}^d$, and $\lvert \partial_t u \rvert = \lvert \mathcal{L} u \rvert \le C (1 + \lvert x \rvert)$. By @thm:mct-parameter-derivative and part 1, $\phi(t) = \int u(t, \cdot) \, d\pi$ has $\phi'(t) = \int \mathcal{L} u(t, \cdot) \, d\pi = 0$. So $\int P_t f \, d\pi = \int f \, d\pi$ for $f \in C^2_c$. These $f$ increase to the indicators of open boxes, a $\pi$-system that generates the Borel sets, so monotone convergence and @thm:salg-pi-lambda show that the law $\int P_t \mathbf{1}_E \, d\pi$ of $X_t$ is $\pi$.
:::

For $U(x) = x^2/2$ in dimension one, @eq:fkac-langevin is $dX = -X \, dt + \sqrt 2 \, dB$, with the Gibbs law $N(0, 1)$ and $\mathcal{L} f = f'' - x f'$. Here the rate of convergence can be computed. The Hermite polynomials $\mathrm{He}_n$ are given by
$$ \begin{aligned} G(\theta, x) &= e^{\theta x - \theta^2/2} \\ &= \sum_{n \ge 0} \frac{\theta^n}{n!} \mathrm{He}_n(x) , \end{aligned} $$
the case $t = 1$ of @eq:itof-space-time. Then $\mathcal{L} G = (\theta^2 - \theta x) G = -\theta \, \partial_\theta G$, and $\partial_\theta^n$ at $\theta = 0$ gives $\mathcal{L} \mathrm{He}_n = -n \mathrm{He}_n$. By @cor:itof-time, $e^{nt} \mathrm{He}_n(X_t)$ has no $dt$ term, and its $dB$ term is a martingale by @prop:ssde-moments. Hence
$$ P_t \mathrm{He}_n = e^{-nt} \mathrm{He}_n . $$ {#eq:fkac-hermite}
Also $\int G(\theta, \cdot) \, d\pi = 1$, and $n$ derivatives at $\theta = 0$ (@thm:mct-parameter-derivative) give $\int \mathrm{He}_n \, d\pi = 0$ for $n \ge 1$. So for a polynomial $f = \sum_{n \le N} c_n \mathrm{He}_n$, $P_t f - \int f \, d\pi = \sum_{1 \le n \le N} c_n e^{-nt} \mathrm{He}_n$, and the law of $X_t$ approaches $\pi$ at the rate $e^{-t}$ on these functions. For $dX = -X \, dt + dB$ of Section 12.7, $\mathcal{L} f = \frac12 f'' - x f'$, and $f(x) = g(\sqrt 2 x)$ gives $\mathcal{L} f(x) = (g'' - y g')(y)$ at $y = \sqrt 2 x$. So its eigenfunctions are $\mathrm{He}_n(\sqrt 2 x)$, with the same eigenvalues $-n$.

::: example ex:fkac-double-well (The double well)
Let $U(x) = (x^2 - 1)^2$, with the minima at $\pm 1$. Here $U'(x) = 4x(x^2 - 1)$ is only locally Lipschitz, and $\Lambda = 1 + U$ has $\mathcal{L} \Lambda = U'' - (U')^2 \le 12x^2 - 4 \le 12 \Lambda$, since $12 \Lambda - 12 x^2 + 4 = 12 (x^2 - \frac32)^2 + 1$. So the solution does not explode (@thm:ssde-khasminskii). The Gibbs law is again invariant, which we state without proof [@pavliotis2014, Chapter 4]. Simpson's rule gives $Z = 1.9737$ and $\int x^2 \, d\pi = 0.8327$. With the seed $125$, a path of $2 \cdot 10^6$ Euler steps of length $0.005$ from $0$ gives the time mean $0.8270$ for $X^2$, and $0.5215$ of its points lie above $0$. The path stays near one minimum for a long time before it crosses the barrier, so this fraction converges slowly (@fig:fkac-langevin).
:::

::: algorithm alg:fkac-langevin (A Langevin sampler)
`Langevin` runs the scheme of Euler and Maruyama and keeps every point.

```go file=examples/P6/feynmankac/feynmankac.go region=langevin
x += -grad(x)*h + sq*src.Normal()
```
:::

::: figure fig:fkac-langevin {fig=p6-fkac-langevin width=0.95 panels=2}
(a) The double well $U(x) = (x^2 - 1)^2$ on $[-2, 2]$, with the minima at $\pm 1$ and the barrier $U(0) = 1$. (b) The histogram of the $2 \cdot 10^6$ points of the Langevin path of @ex:fkac-double-well, with the Gibbs density $e^{-U}/Z$ as a curve.
:::

The **time reversal of a diffusion** $X$ on $[0, T]$ is the process $Y_s = X_{T - s}$. Anderson found that it is again a diffusion, and Haussmann and Pardoux proved it under weak hypotheses. We state their theorem without proof [@anderson1982; @haussmannpardoux1986], with $(\nabla \cdot (a p))_i = \sum_j \partial_j (a_{ij} p)$.

::: theorem thm:fkac-time-reversal (Time reversal, stated)
Let $X$ solve @eq:fkac-sde on $[0, T]$ from a random start $X_0$ that is independent of $B$. Assume the following.

1. For $t > 0$ the law of $X_t$ has a density $p_t$.
2. For every $t_0 > 0$ and every bounded open set $O$, $\int_{t_0}^T \int_O \big( p_t^2 + \lvert \sigma^T \nabla p_t \rvert^2 \big) \, dy \, dt < \infty$, with $\nabla p_t$ in the weak sense.

Then for each $t_0 > 0$, the process $Y_s = X_{T - s}$, $0 \le s \le T - t_0$, is a weak solution (@def:wsol-weak-solution, with coefficients that depend on $s$) of $dY_s = \bar b(s, Y_s) \, ds + \sigma(Y_s) \, dW_s$, where
$$ \bar b(s, y) = -b(y) + \frac{\nabla \cdot (a \, p_{T - s})(y)}{p_{T - s}(y)} , $$ {#eq:fkac-reversed-drift}
and the quotient is read as $0$ where $p_{T - s} = 0$.
:::

For $\sigma = I$ the drift is $-b + \nabla \log p_{T - s}$, so the reversed path needs the score in $x$, the term $\nabla \log p_t$, of the forward laws.

::: example ex:fkac-reversal (Two points, spread and brought back)
Let $dX = -X \, dt + \sqrt 2 \, dB$, and let $X_0$ be $\pm 1$ with probability $\frac12$ each. By @prop:ssde-ou, $p_t$ is the mixture with equal weights of $N(m, v)$ and $N(-m, v)$, where $m = e^{-t}$ and $v = 1 - e^{-2t}$. A short computation gives the score in $x$
$$ \partial_y \log p_t(y) = \frac{-y + m \tanh(m y / v)}{v} . $$
This $p_t$ satisfies the hypotheses of @thm:fkac-time-reversal, and @eq:fkac-reversed-drift is $y + 2 \, \partial_y \log p_{T - s}(y)$. Take $T = 3$. `Reverse` with the seed $126$ draws $2000$ particles from $p_3$, close to $N(0, 1)$, and runs $3000$ Euler steps up to $s = T - 0.01$. At the end $\lvert Y \rvert$ has the mean $0.9855$ and the standard deviation $0.1397$, against $e^{-0.01} = 0.9900$ and $\sqrt{1 - e^{-0.02}} = 0.1407$ for $p_{0.01}$, and $0.5110$ of the particles are above $0$ (@fig:fkac-reversal).
:::

::: algorithm alg:fkac-reverse (A sampler by the reversed equation)
`Reverse` moves every particle by one Euler step of the reversed equation, step after step.

```go file=examples/P6/feynmankac/feynmankac.go region=reverse
y := end[i]
end[i] = y + (y+2*Score(T-s, y))*h + sq*src.Normal()
```
:::

::: figure fig:fkac-reversal {fig=p6-fkac-reversal width=0.95 panels=2}
(a) The densities $p_t$ of @ex:fkac-reversal at $t = 0.05$, $0.3$, $1$ and $3$. For $t = 0.05$ there are two narrow peaks near $\pm e^{-t}$. For $t = 0.3$ they are low and wide, near $\pm 0.5$, with a shallow dip at $0$ between them. For $t = 1$ and $3$ they have merged into one hump at $0$, close to $N(0, 1)$. (b) The histograms of the $2000$ particles at the start of the reversed equation (light) and at its end (dark), with the densities $p_3$ and $p_{0.01}$ as curves.
:::

In 2020 Ho, Jain and Abbeel built a generative model for images with this idea [@hojainabbeel2020]. A Markov chain adds Gaussian noise to the data step by step, and a second chain, learned from data, removes it. In 2021 Song and coauthors used a diffusion with a linear drift. They generated samples by the form of @eq:fkac-reversed-drift for coefficients that depend on time, with the score in $x$ learned from data by a neural network [@song2021]. This is a **score-based diffusion model**. In @ex:fkac-reversal the score in $x$ is exact, and the numbers are compared with $p_{0.01}$. So the errors come only from the time step and from the sampling noise of $2000$ particles. The standard error of the mean of $\lvert Y \rvert$ is about $0.003$, and that of the fraction above $0$ is about $0.011$.

::: check chk:fkac-invariant
1. For $U(x) = \lvert x \rvert^2/2$ in $\mathbb{R}^d$, what is the Gibbs law, and which hypotheses of @prop:fkac-gibbs hold?
2. In @ex:fkac-reversal, what does the reversed drift become for large $T - s$, where $m$ is close to $0$ and $v$ close to $1$?
:::
