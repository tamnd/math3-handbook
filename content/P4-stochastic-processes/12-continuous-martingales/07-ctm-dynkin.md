---
title: Dynkin's formula and recurrence
---

For a chain in continuous time with the Q-matrix $Q$ and a function $f$ that is $1$ at one state and $0$ elsewhere, the mean of $f(X_t)$ has the derivative $\mathbb{E}[(Qf)(X_t)]$. This is the forward equation of Chapter 6. For Brownian motion the operator $\frac12 \Delta$ plays the part of $Q$, where $\Delta f = \sum_i \partial_i^2 f$. P6 has the general theory. Here we need one formula.

::: theorem thm:ctm-dynkin (Dynkin's formula) {lean="none: the proof needs the heat semigroup and martingales in continuous time, which are not in Lean yet"}
Let $f \in C^2(\mathbb{R}^d)$ have compact support, and let $B$ start at $x$. Then
$$ N_t = f(B_t) - \int_0^t \tfrac12 \Delta f(B_s) \, ds $$ {#eq:ctm-dynkin-martingale}
is a martingale for $(\mathcal{F}_t)$. If $\tau$ is a stopping time for $(\mathcal{F}_{t+})$ with $\mathbb{E}_x[\tau] < \infty$, then **Dynkin's formula** holds:
$$ \mathbb{E}_x[f(B_\tau)] = f(x) + \mathbb{E}_x \int_0^\tau \tfrac12 \Delta f(B_s) \, ds . $$ {#eq:ctm-dynkin}
:::

::: proof
*Fixed times.* The density of $B_t$ for the start $x$ is $p_t(y - x)$ with $p_t(z) = (2 \pi t)^{-d/2} e^{-\lvert z \rvert^2/(2t)}$. For $t > 0$ it solves the heat equation:
$$ \partial_t p_t(z) = \Big(\frac{\lvert z \rvert^2}{2 t^2} - \frac{d}{2t}\Big) p_t(z) = \tfrac12 \Delta p_t(z) . $$
On $[\varepsilon, T]$ with $\varepsilon > 0$ this derivative is bounded, and $f$ has compact support. So we may differentiate under the integral (@thm:mct-parameter-derivative) and then integrate by parts twice in each coordinate, with no boundary terms:
$$ \frac{d}{dt} \mathbb{E}_x[f(B_t)] = \int \tfrac12 \Delta p_t(y - x) \, f(y) \, dy = \int p_t(y - x) \, \tfrac12 \Delta f(y) \, dy = \mathbb{E}_x\big[\tfrac12 \Delta f(B_t)\big] . $$
Integrate from $\varepsilon$ to $t$, and let $\varepsilon \downarrow 0$. Since $f$ and $\Delta f$ are bounded and continuous and $B_\varepsilon \to x$, dominated convergence gives
$$ \mathbb{E}_x[f(B_t)] = f(x) + \int_0^t \mathbb{E}_x\big[\tfrac12 \Delta f(B_s)\big] \, ds . $$ {#eq:ctm-dynkin-fixed}

*Martingale.* $N_t$ is bounded and adapted. Let $s < t$ and $A \in \mathcal{F}_s$. After $s$ the path is $B_s + W$, where $W$ is independent of $\mathcal{F}_s$. By Fubini's theorem and @eq:ctm-dynkin-fixed for the start $B_s$, the mean of $N_t - N_s = f(B_t) - f(B_s) - \int_s^t \frac12 \Delta f(B_u) \, du$ over $A$ is $0$.

*Stopping.* By @cor:ctm-unbounded, $\mathbb{E}_x[N_{\tau \wedge t}] = f(x)$ for all $t$. As $t \to \infty$, $f(B_{\tau \wedge t}) \to f(B_\tau)$ almost surely and boundedly, and the integral is at most $\frac{\tau}{2} \sup \lvert \Delta f \rvert$, which has a finite mean. So dominated convergence gives @eq:ctm-dynkin.
:::

If $\Delta f = 0$ up to the time $\tau$, then $f(B_\tau)$ has the mean $f(x)$. We use this between two spheres. A function of $\rho = \lvert y \rvert$ has $\Delta h = h'' + \frac{d-1}{\rho} h'$ for $y \ne 0$, so the following functions have $\Delta h = 0$ away from $0$:
$$ h(y) = \lvert y \rvert \;\; (d = 1) , \qquad h(y) = \ln \lvert y \rvert \;\; (d = 2) , \qquad h(y) = \lvert y \rvert^{2 - d} \;\; (d \ge 3) . $$ {#eq:ctm-radial}

::: proposition prop:ctm-recurrence (Recurrence and transience) {lean="none: the proof rests on Dynkin's formula, which is not in Lean yet"}
Let $S_\rho = \inf\{t \ge 0 : \lvert B_t \rvert = \rho\}$, and let $0 < r < \lvert x \rvert < R$.

1. With $h$ from @eq:ctm-radial, written as a function of $\lvert y \rvert$, $\displaystyle \mathbb{P}_x(S_r < S_R) = \frac{h(R) - h(\lvert x \rvert)}{h(R) - h(r)}$.
2. Let $d \le 2$. For each start, almost surely $B$ visits each nonempty open set at arbitrarily large times.
3. Let $d \ge 2$ and $y \in \mathbb{R}^d$. For each start, almost surely $B_t \ne y$ for all $t > 0$.
4. Let $d \ge 3$. For each start, $\lvert B_t \rvert \to \infty$ almost surely.
:::

::: proof
1. Let $\tau = S_r \wedge S_R$. It is at most the exit time of the first coordinate from $(-R, R)$, which has a finite mean by @prop:brown-exit. The function $h$ is not defined at $0$, so multiply it by a $C^2$ function that is $1$ for $r \le \lvert y \rvert \le R$ and $0$ for $\lvert y \rvert \le \frac r2$ and $\lvert y \rvert \ge 2R$. The product $f$ is in $C^2$ with compact support, and $\Delta f(B_s) = 0$ for $s \le \tau$. By @thm:ctm-dynkin, $h(\lvert x \rvert) = q \, h(r) + (1 - q) \, h(R)$ with $q = \mathbb{P}_x(S_r < S_R)$.
2. Let $R \to \infty$. Then $h(R) \to \infty$, and $S_R \to \infty$ since the path is bounded on bounded intervals. So $\mathbb{P}_x(S_r < \infty) = 1$ for $\lvert x \rvert > r$. For $n \in \mathbb{N}$ the path after $n$ is a Brownian motion with the start $B_n$. So almost surely it is in the ball $\{\lvert y \rvert \le r\}$ at some time $t \ge n$, and this holds for all $n$ together. The same is true for the ball with another centre. Each nonempty open set contains one of the countably many balls with a rational centre and a rational radius.
3. We may take $y = 0$. First let the start be $x \ne 0$ and $d = 2$. A path that visits $0$ before $S_R$ crosses each sphere of radius $r < \lvert x \rvert$ before, so $\mathbb{P}_x(S_0 < S_R) \le \frac{\ln R - \ln \lvert x \rvert}{\ln R - \ln r} \to 0$ for $r \to 0$. Let $R \to \infty$: $\mathbb{P}_x(S_0 < \infty) = 0$. For any start, $B_{1/n} \ne 0$ almost surely, so the path after $\frac1n$ almost surely does not visit $0$. Take the union over $n$. For $d \ge 3$ look at the first two coordinates.
4. In part 1 let $R \to \infty$: $\mathbb{P}_x(S_r < \infty) = (r/\lvert x \rvert)^{d-2}$ for $\lvert x \rvert > r$. For $R > \max(r, \lvert x \rvert)$ the time $S_R$ is finite, and by the strong Markov property the path after $S_R$ visits $\{\lvert y \rvert \le r\}$ with the probability $(r/R)^{d-2}$. So the probability that $B$ is in this ball at arbitrarily large times is at most $(r/R)^{d-2}$ for all these $R$, hence it is $0$. Take $r = 1, 2, \ldots$.
:::

In the plane the return takes long (@fig:ctm-annulus). From the distance $1$, a path reaches the distance $\frac{1}{100}$ before the distance $100$ with the probability $\frac12$, and before the distance $10^6$ with the probability $\frac{6}{8} = \frac34$. In dimension $3$ the first probability is $\frac{0.99}{99.99} = 0.0099$. P1 has the same change between the dimensions $2$ and $3$ for the simple random walk (@thm:polya-recurrence). The walk returns to its starting point in the plane, but Brownian motion returns only to each neighbourhood of it.

::: figure fig:ctm-annulus {fig=p4-ctm-annulus width=1.0 panels=2}
(a) Three simulated planar paths from a point at the distance $1$ from $0$, up to the exit from the annulus $\frac12 < \lvert y \rvert < 2$, from numpy seed $12$. The inner circle is reached first with the probability $\frac12$. (b) The probability to reach the distance $\frac12$ before the distance $R$, from the distance $1$. For $d = 1$ and $2$ it tends to $1$, for $d = 2$ slowly. For $d = 3$ it tends to $\frac12$.
:::

::: example ex:ctm-ball (The mean exit time from a ball)
Let $\lvert x \rvert < R$. Take $f(y) = \lvert y \rvert^2$ for $\lvert y \rvert \le R$, cut off outside. There $\frac12 \Delta f = d$. So $R^2 = \lvert x \rvert^2 + d \, \mathbb{E}_x[S_R]$, and $\mathbb{E}_x[S_R] = \frac{R^2 - \lvert x \rvert^2}{d}$. For $d = 1$ and $a = b = R$ this is $ab$ again if the start is $0$.
:::

In dimension $3$ the path comes to a ball for the last time, so it spends a finite time there. The mean of this time has a short form.

::: example ex:ctm-occupation (The time in the unit ball)
Let $d = 3$. The substitution $u = \lvert z \rvert / \sqrt t$ gives, for $z \ne 0$,
$$ \int_0^\infty p_t(z) \, dt = \frac{2}{(2 \pi)^{3/2} \lvert z \rvert} \int_0^\infty e^{-u^2/2} \, du = \frac{1}{2 \pi \lvert z \rvert} . $$
By Fubini's theorem the mean total time in the unit ball for the start $0$ is
$$ \int_{\lvert y \rvert \le 1} \frac{dy}{2 \pi \lvert y \rvert} = \int_0^1 \frac{4 \pi \rho^2}{2 \pi \rho} \, d\rho = 1 . $$
The first exit from the ball comes after the mean time $\frac13$. So two thirds of the time belong to later visits. For $d \le 2$ the integral over $t$ diverges, since $p_t(z)$ is of the order $t^{-d/2}$.
:::

::: check chk:ctm-dynkin
1. Why does the proof of part 1 of @prop:ctm-recurrence need the lower radius $r > 0$?
2. For $d = 3$ and $\lvert x \rvert = 2$, what is the probability that the path ever comes to the unit ball?
3. Does @eq:ctm-dynkin hold for $d = 1$, the start $0$, $\tau = T_1$ and $f(y) = y$? Which conditions of the theorem fail?
:::
