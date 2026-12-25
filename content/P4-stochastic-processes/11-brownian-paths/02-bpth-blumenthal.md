---
title: The Markov property and Blumenthal's law
---

By @thm:brown-invariance, the motion after a time $s$ is a new Brownian motion, independent of the path up to $s$. We now allow a look at the first instant after $s$.

::: definition def:bpth-right-filtration (The right limit of the filtration)
For a Brownian motion $B$ let $\mathcal{F}_t = \sigma(B_u : u \le t)$ and
$$ \mathcal{F}_{t+} = \bigcap_{s > t} \mathcal{F}_s , \qquad t \ge 0 . $$
:::

::: lean def:bpth-right-filtration
:::

$\mathcal{F}_{0+}$ is the germ σ-algebra of P3. An event lies in $\mathcal{F}_{t+}$ if for every $\varepsilon > 0$ the path up to $t + \varepsilon$ decides it.

::: example ex:bpth-instant (An event that needs the next instant)
Let $A$ be the event that $B$ takes a value above $B_t$ in each interval $(t, t + \varepsilon)$. For continuous paths, $A = \bigcap_{n \ge m} A_n$ for every $m$, where $A_n$ says that $B_q > B_t$ for a rational $q \in (t, t + \frac1n)$. The $A_n$ decrease and $A_n \in \mathcal{F}_{t + 1/n}$, so $A \in \mathcal{F}_{t+}$. But on the space of continuous paths $A$ is not in $\mathcal{F}_t$: an event of $\mathcal{F}_t$ cannot separate two paths that agree up to the time $t$.
:::

The next proposition says that the look into the first instant does not help to predict what follows.

::: proposition prop:bpth-markov (Markov property with the right limit) {lean="none: this library has the law of the shifted path, but not the independence from the past"}
Let $B$ be a Brownian motion and $s \ge 0$. Then $W_t = B_{s+t} - B_s$, $t \ge 0$, is a Brownian motion, and it is independent of $\mathcal{F}_{s+}$.
:::

::: proof
By @thm:brown-invariance, $W$ is a Brownian motion. For the independence let $A \in \mathcal{F}_{s+}$, let $t_1, \ldots, t_m \ge 0$, and let $f \colon \mathbb{R}^m \to \mathbb{R}$ be bounded and continuous. Put $s_n = s + \frac1n$ and $W^n_t = B_{s_n + t} - B_{s_n}$. The process $W^n$ is a Brownian motion independent of $\mathcal{F}_{s_n}$, and $A \in \mathcal{F}_{s_n}$. So
$$ \mathbb{E}\big[\mathbf{1}_A \, f(W^n_{t_1}, \ldots, W^n_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(W^n_{t_1}, \ldots, W^n_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(W_{t_1}, \ldots, W_{t_m})\big] , $$
since $W^n$ and $W$ have the same law. Almost surely the path is continuous, so $W^n_{t_i} \to W_{t_i}$ for each $i$. By dominated convergence
$$ \mathbb{E}\big[\mathbf{1}_A \, f(W_{t_1}, \ldots, W_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(W_{t_1}, \ldots, W_{t_m})\big] . $$ {#eq:bpth-markov-test}

Let $F \subseteq \mathbb{R}^m$ be closed and not empty, and let $f_k(x) = \max(0, 1 - k \operatorname{dist}(x, F))$. These functions are bounded and continuous, and they decrease to $\mathbf{1}_F$. So @eq:bpth-markov-test holds with $\mathbf{1}_F$ in the place of $f$, again by dominated convergence. The events $\{(W_{t_1}, \ldots, W_{t_m}) \in F\}$ with all finite families of times and all closed sets $F$ form a π-system, and they generate $\sigma(W_t : t \ge 0)$. By @thm:indep-pi-system, $\mathcal{F}_{s+}$ and $\sigma(W_t : t \ge 0)$ are independent.
:::

The proof uses the right-continuity of the paths in one step: the increments after $s_n$ tend to the increments after $s$. At $s = 0$ the future is the whole path, and the past up to $0+$ is a part of it. So $\mathcal{F}_{0+}$ is independent of itself. This is **Blumenthal's 0-1 law** [@blumenthal1957], which P3 states without a proof (@prop:brown-blumenthal).

::: theorem thm:bpth-blumenthal (Blumenthal's 0-1 law) {lean="none: the proof needs the Markov property of Brownian motion for the right-continuous filtration, and Lean has it only for the natural filtration"}
Let $B$ be a Brownian motion. Each event in $\mathcal{F}_{0+}$ has the probability $0$ or $1$. Each random variable with values in $[-\infty, \infty]$ that is measurable for $\mathcal{F}_{0+}$ is almost surely constant.
:::

::: proof
Let $W_t = B_t - B_0$ and $\mathcal{G} = \sigma(W_t : t \ge 0)$. The class of the events $A$ for which some $A' \in \mathcal{G}$ has $\mathbb{P}(A \mathbin{\triangle} A') = 0$ is a σ-algebra. It contains each event $\{B_t \in F\}$ with a Borel set $F$, since $B_0 = 0$ almost surely. So it contains $\sigma(B_t : t \ge 0)$, and in particular $\mathcal{F}_{0+}$.

Let $A \in \mathcal{F}_{0+}$, and let $A' \in \mathcal{G}$ be as above. By @prop:bpth-markov with $s = 0$, $A$ and $A'$ are independent. So
$$ \mathbb{P}(A) = \mathbb{P}(A \cap A') = \mathbb{P}(A) \, \mathbb{P}(A') = \mathbb{P}(A)^2 , $$
and $\mathbb{P}(A)$ is $0$ or $1$. If $X$ is measurable for $\mathcal{F}_{0+}$, then $\mathbb{P}(X \le x)$ is $0$ or $1$ for each $x \in [-\infty, \infty]$. It is increasing in $x$ and equal to $1$ at $x = \infty$, so with $c = \inf\{x : \mathbb{P}(X \le x) = 1\}$ we have $X = c$ almost surely.
:::

To show that an event of $\mathcal{F}_{0+}$ is almost sure, it is enough to show that its probability is positive.

::: corollary cor:bpth-zeros-near-zero (Zeros near time 0) {lean="none: the proof rests on the Blumenthal 0-1 law, which is not in Lean yet"}
Almost surely, for every $\varepsilon > 0$ the path takes a positive value, a negative value and the value $0$ in $(0, \varepsilon)$. So it has infinitely many zeros in each interval $(0, \varepsilon)$.
:::

::: proof
Let $A_n$ be the event that $B_q > 0$ for some rational $q \in (0, \frac1n)$. The $A_n$ decrease, and $A_n \in \mathcal{F}_{1/n}$, so $A = \bigcap_n A_n \in \mathcal{F}_{0+}$. If $q \in (0, \frac1n)$ is rational, then $\mathbb{P}(A_n) \ge \mathbb{P}(B_q > 0) = \frac12$. So $\mathbb{P}(A) = \lim_n \mathbb{P}(A_n) \ge \frac12$, and @thm:bpth-blumenthal gives $\mathbb{P}(A) = 1$. The Brownian motion $-B$ gives the same for negative values. On the intersection of the two events and the event of continuous paths, each interval $(0, \varepsilon)$ contains times with a positive and with a negative value, and between them lies a zero.
:::

@fig:bpth-blumenthal shows this for simulated paths. On a logarithmic time axis the quotient $B_t / \sqrt t$ looks the same everywhere, by scaling, and it goes through $0$ again and again on the way to $t = 0$.

::: figure fig:bpth-blumenthal {fig=p4-bpth-blumenthal width=1.0 panels=2}
Three simulated paths, from the numpy seeds $1$ to $3$, sampled at the times $2^{-k/16}$ for $k = 0, \ldots, 960$. (a) The paths on $[0, 1]$. (b) The quotient $B_t / \sqrt t$ against $\log_2 t$. The marks at the bottom show the sign changes between neighbouring sample times. Between $t = 2^{-60}$ and $t = 1$ the three paths have $46$, $98$ and $46$ of them.
:::

::: example ex:bpth-sqrt (The quotient by the square root is unbounded)
Let $L$ be the upper limit of $B_h / \sqrt h$ as $h \downarrow 0$. For continuous paths it is enough to look at rational $h$, so $L$ is measurable for $\mathcal{F}_{0+}$, and $L$ is almost surely a constant. Let $c > 0$. If $B_{1/n} > c / \sqrt n$ for infinitely many $n$, then $L \ge c$. The probability of this event is at least $\limsup_n \mathbb{P}(B_{1/n} > c / \sqrt n) = \mathbb{P}(Z > c) > 0$ for $Z \sim N(0, 1)$. So $L \ge c$ almost surely for each $c = 1, 2, \ldots$, and $L = \infty$ almost surely. The upper limit is infinite, but it does not say how fast the quotient grows. @sec:bpth-lil finds the speed.
:::

::: check chk:bpth-blumenthal
1. Is the event $\{B_1 > 0\}$ in $\mathcal{F}_{0+}$? Is $\{\int_0^{\varepsilon} B_t \, dt > 0 \text{ for all small } \varepsilon > 0\}$?
2. Why does @cor:bpth-zeros-near-zero not contradict the continuity of the path at $0$?
3. The event that $B$ has a zero in $(1, 1 + \varepsilon)$ for each $\varepsilon > 0$ lies in $\mathcal{F}_{1+}$. Is its probability $0$ or $1$? Why does the proof of the theorem not work at the time $1$?
:::
