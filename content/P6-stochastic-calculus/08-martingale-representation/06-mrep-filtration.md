---
title: "The Brownian filtration"
---

The representation theorems are facts about the filtration as much as about $B$. Three of them were found on the way: $\mathcal{F}_t = \sigma(\mathcal{F}^0_t \cup \mathcal{N})$, so the intersection in @def:mrep-brownian-filtration adds only null sets; every event of $\mathcal{F}_0$ has probability $0$ or $1$; and every martingale of $(\mathcal{F}_t)$ has a continuous version. The last one has a consequence for stopping times. A filtration with jumping martingales has stopping times that come as a surprise, such as the first jump of a Poisson process. In the Brownian filtration every stopping time can be seen coming.

A stopping time $\tau$ is predictable if there are stopping times $\tau_n$ with $\tau_n \uparrow \tau$ almost surely and $\tau_n < \tau$ on $\{ \tau > 0 \}$. The sequence $(\tau_n)$ announces $\tau$. The hitting time $\tau = \inf \{ t : B_t = 1 \}$ is predictable, announced by the hitting times of $1 - 1/n$, since the path is continuous and starts at $0$.

::: proposition prop:mrep-predictable (Stopping times are predictable)
Every stopping time of the Brownian filtration $(\mathcal{F}_t)$ is predictable.
:::

::: proof
The event $\{ \tau = 0 \}$ lies in $\mathcal{F}_0$, so it has probability $0$ or $1$ by @thm:mrep-ito. If it has probability $1$, the constant sequence $\tau_n = 0$ announces $\tau$. Let $\tau > 0$ almost surely.

Let $Y = 1 - e^{-\tau}$, with $e^{-\infty} = 0$, and let $M_t = \mathbb{E}[Y \mid \mathcal{F}_t]$, taken continuous by @thm:mrep-martingale. The process $A_t = 1 - e^{-(t \wedge \tau)}$ is continuous and adapted, and $Y - A_t = e^{-(t \wedge \tau)} - e^{-\tau}$. So
$$ Z_t = M_t - A_t = \mathbb{E} \big[ e^{-(t \wedge \tau)} - e^{-\tau} \, \big| \, \mathcal{F}_t \big] $$
is continuous, with $0 \le Z_t \le e^{-t}$ for all $t$, almost surely. On the event $\{ \tau \le t \}$ of $\mathcal{F}_t$ the variable inside the conditional mean is $0$, so $Z_t = 0$ there. By continuity, $Z_t = 0$ for all $t \ge \tau$, almost surely.

Let $\rho = \inf \{ t : Z_t = 0 \}$, a stopping time with $\rho \le \tau$. For $k \ge 1$, optional stopping (@thm:ctm-optional-stopping) at the bounded time $\rho \wedge k$ gives $Z_{\rho \wedge k} = \mathbb{E}[e^{-(\rho \wedge k \wedge \tau)} - e^{-\tau} \mid \mathcal{F}_{\rho \wedge k}]$. The event $\{ \rho \le k \}$ lies in $\mathcal{F}_{\rho \wedge k}$, and on it $Z_{\rho \wedge k} = Z_\rho = 0$, so
$$ \mathbb{E} \big[ (e^{-\rho} - e^{-\tau}) \mathbf{1}_{\{ \rho \le k \}} \big] = 0 . $$
The variable inside is at least $0$ and positive where $\rho < \tau$, so $\rho = \tau$ almost surely on $\{ \rho \le k \}$ for every $k$, and also on $\{ \rho = \infty \}$, where $\tau = \infty$. So $\rho = \tau$ almost surely.

Let $\tau_n = \inf \{ t : Z_t \le 1/n \}$. These are stopping times that increase with $n$, and $\tau_n \le \log n$, since $Z_t \le e^{-t}$. If $\tau < \infty$, then $Z_{\tau_n} \le 1/n$ while $Z_0 = \mathbb{E} Y > 0$, so for $1/n < Z_0$ the continuity of $Z$ gives $Z_{\tau_n} = 1/n > 0 = Z_\tau$ and $\tau_n < \rho = \tau$; the finitely many other $\tau_n$ are $0 < \tau$. If $\tau = \infty$, then $\tau_n \le \log n < \tau$. Let $\tau_\infty = \lim_n \tau_n \le \tau$. On $\{ \tau_\infty < \infty \}$, continuity gives $Z_{\tau_\infty} = \lim_n Z_{\tau_n} = 0$, so $\tau_\infty \ge \rho = \tau$. So $\tau_n \uparrow \tau$ almost surely.
:::

The proof turns a stopping time into a continuous martingale and reads off the announcing times from it. It uses nothing about $B$ except that every martingale of the filtration is continuous. With a larger filtration that fails, and so does the representation.

::: example ex:mrep-larger (A coin beside the path)
Let $\xi$ be a fair coin, $\mathbb{P}(\xi = 1) = \mathbb{P}(\xi = -1) = \frac12$, independent of $B$. Let $\mathcal{G}_t = \mathcal{F}_t$ for $t < 1$ and $\mathcal{G}_t = \sigma(\mathcal{F}_t \cup \sigma(\xi))$ for $t \ge 1$. The coin is revealed at the time $1$ (@fig:mrep-filtration). Then $B$ is still a Brownian motion for $(\mathcal{G}_t)$: for $s \ge 1$ and $t > s$, the increment $B_t - B_s$ is independent of $\mathcal{F}_s$, by the argument after @def:mrep-brownian-filtration, and of $\xi$, and $\xi$ is independent of the whole path, so it is independent of $\mathcal{G}_s$.

The process $N_t = \xi \mathbf{1}_{\{ t \ge 1 \}}$ is a martingale for $(\mathcal{G}_t)$: for $s < 1 \le t$, $\mathbb{E}[\xi \mid \mathcal{G}_s] = \mathbb{E}[\xi \mid \mathcal{F}_s] = \mathbb{E} \xi = 0 = N_s$. Its paths jump at $1$. So $\xi = N_2 \in L^2(\mathcal{G}_2)$ has no representation $\xi = c + \int_0^2 H \, dB$ with $H$ progressive for $(\mathcal{G}_t)$ and $\mathbb{E} \int_0^2 H^2 \, ds < \infty$. If it had one, then $c = \mathbb{E} \xi = 0$, and the continuous martingale $\int_0^t H \, dB$ would agree with $\mathbb{E}[\xi \mid \mathcal{G}_t] = N_t$ for every $t$. It is $0$ for $t < 1$, so it is $0$ at $t = 1$ by continuity, while $N_1 = \xi \ne 0$.

The proof of @thm:mrep-ito breaks at @lem:mrep-dense: the variable $Z = \xi$ is orthogonal to every exponential of the path, since it is independent of $B$ with mean $0$, and yet it is not $0$.
:::

::: figure fig:mrep-filtration {fig=p6-mrep-filtration width=0.95 panels=2}
(a) Two filtrations over $[0, 2]$. The Brownian filtration $\mathcal{F}_t$ holds the path of $B$ alone. The larger one, $\mathcal{G}_t$, agrees with it before the time $1$, where the coin $\xi = \pm 1$ is added, and holds $B$ and $\xi$ after it. (b) The two possible paths of the martingale $N_t = \xi \mathbf{1}_{\{ t \ge 1 \}}$ of $(\mathcal{G}_t)$: $0$ up to the time $1$, then $1$ or $-1$.
:::

In @ex:mrep-larger the larger filtration is generated by $B$ and by a variable independent of it, so the extra information is visible as a jump. A filtration can also be larger than that of $B$ in a way that no martingale jump reveals, while $B$ remains a Brownian motion for it. Section 9.7 shows a Brownian motion whose filtration is smaller than the filtration of the solution it drives: for Tanaka's equation, no solution is adapted to the completed filtration of $B$. There the solution $X$ is a Brownian motion with $B = \int \operatorname{sgn}(X) \, dX$, so $dX = \operatorname{sgn}(X) \, dB$, and every martingale $\int K \, dX$ of the filtration of $X$ is also the integral $\int K \operatorname{sgn}(X) \, dB$. The representation by integrals against $B$ holds, and yet the filtration is not that of $B$.

::: check chk:mrep-filtration
1. In @ex:mrep-larger, find $\mathbb{E}[\xi B_2 \mid \mathcal{G}_t]$ for $0 \le t \le 2$. Is it continuous?
2. Write down an announcing sequence for the time $\tau = \inf \{ t : \lvert B_t \rvert = 1 \}$, and explain why the proof of @prop:mrep-predictable fails for the first jump of a Poisson process in its own filtration.
:::
