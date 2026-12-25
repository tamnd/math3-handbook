---
title: The strong Markov property
---

After a fixed time $s$ a Brownian motion starts afresh. The same holds after a stopping time, such as the first visit to a level (@fig:ctm-strong-markov).

In this section and the next two, $B$ is a Brownian motion in $\mathbb{R}^d$ with $B_0 = 0$, so its coordinates are independent real Brownian motions. We redefine it on a null event so that all its paths are continuous. Let $\mathcal{F}_t = \sigma(B_u : u \le t)$. For $x \in \mathbb{R}^d$ the process $x + B$ is a Brownian motion with the start $x$, and we write $\mathbb{P}_x$ and $\mathbb{E}_x$ if $B$ has the start $x$.

::: theorem thm:ctm-strong-markov (Strong Markov property) {lean="none: the strong Markov property of Brownian motion has a long proof that is not in Lean yet"}
Let $\tau$ be a stopping time for $(\mathcal{F}_{t+})$ with $\tau < \infty$ almost surely. Then $W_t = B_{\tau + t} - B_\tau$, $t \ge 0$, is a Brownian motion with the start $0$, and it is independent of $\mathcal{F}_{\tau+}$.
:::

::: proof
Take $\tau_n$ from @lem:ctm-dyadic, and let $W^n_t = B_{\tau_n + t} - B_{\tau_n}$. Let $A \in \mathcal{F}_{\tau+}$ with $A \subseteq \{\tau < \infty\}$, let $t_1, \ldots, t_m \ge 0$, and let $f$ be bounded and continuous on $(\mathbb{R}^d)^m$. For $r = k 2^{-n}$ the event $A \cap \{\tau_n = r\}$ is in $\mathcal{F}_r$, since $A \in \mathcal{F}_{\tau_n}$. On it, $W^n_t = B_{r + t} - B_r$. This process is a Brownian motion that is independent of $\mathcal{F}_r$: use @thm:brown-invariance for each coordinate, and the independence of the coordinates. Sum over $k$:
$$ \mathbb{E}\big[f(W^n_{t_1}, \ldots, W^n_{t_m}) ; A\big] = \sum_{k \ge 1} \mathbb{P}(A \cap \{\tau_n = k 2^{-n}\}) \, \mathbb{E}\big[f(B_{t_1}, \ldots, B_{t_m})\big] = \mathbb{P}(A) \, \mathbb{E}\big[f(B_{t_1}, \ldots, B_{t_m})\big] . $$ {#eq:ctm-strong-grid}
As $n \to \infty$, $\tau_n$ decreases to $\tau$, and $W^n_{t_i} \to W_{t_i}$ by continuity. By dominated convergence @eq:ctm-strong-grid holds with $W$ in the place of $W^n$.

The indicator of a closed set $F$ is the decreasing limit of the functions $\max(0, 1 - k \operatorname{dist}(\cdot, F))$, so it may take the place of $f$. For $A = \{\tau < \infty\}$ this says that $W$ has the finite-dimensional laws of $B$. Its paths are continuous, so it is a Brownian motion. For general $A$ it gives the independence, since the events $\{(W_{t_1}, \ldots, W_{t_m}) \in F\}$ form a π-system (@thm:indep-pi-system).
:::

If only $\mathbb{P}(\tau < \infty) > 0$, the same proof works on $\{\tau < \infty\}$. For $A \in \mathcal{F}_{\tau+}$ with $A \subseteq \{\tau < \infty\}$ and each measurable set $C$ of paths, $\mathbb{P}(A, W \in C) = \mathbb{P}(A) \, \mathbb{P}(B \in C)$. We use the theorem in this form too. For the motion with the start $x$, the path after $\tau$ is a Brownian motion with the start $B_\tau$.

The constant $\tau = 0$ is a stopping time. For it the theorem says that $B$ is independent of $\mathcal{F}_{0+}$. But each $A \in \mathcal{F}_{0+}$ is itself an event about $B$, so it is independent of itself, and $\mathbb{P}(A) = \mathbb{P}(A)^2$. This is Blumenthal's law again: such an event has the probability $0$ or $1$. The form with $\mathcal{F}_{\tau+}$ therefore says more than a form with $\mathcal{F}_\tau$, which is empty of content at $\tau = 0$.

::: figure fig:ctm-strong-markov {fig=p4-ctm-strong-markov width=1.0 panels=2}
(a) A simulated path from numpy seed $162$ up to its first time $T_1$ at the level $1$, and three independent ways to continue it. (b) The three continuations in their own time, moved to the start $0$. They are Brownian motions, and they do not depend on the path before $T_1$.
:::

The theorem needs a stopping time.

::: example ex:ctm-last-zero-not (After the last zero)
Let $g = \sup\{t \le 1 : B_t = 0\}$ for $d = 1$. Then $g < 1$ almost surely, and $B$ has no zero in $(g, 1]$. If $g$ were a stopping time for $(\mathcal{F}_{t+})$, then $W_t = B_{g + t}$ would be a Brownian motion. By Blumenthal's law it would have zeros in each interval $(0, \varepsilon)$ almost surely (Chapter 11). This is a contradiction, so $g$ is not a stopping time. Whether $g \le t$ holds depends on the path after $t$.
:::

Chapter 11 shows for $d = 1$ that almost surely the zero set $\mathcal{Z} = \{t \ge 0 : B_t = 0\}$ is closed and unbounded and has the Lebesgue measure $0$, and that $0$ is not isolated in it. It leaves open whether another zero, at a random time, can be isolated.

::: corollary cor:ctm-zero-set-perfect (No isolated zeros) {lean="none: the proof rests on the strong Markov property of Brownian motion, which is not in Lean yet"}
Let $d = 1$. Almost surely no point of $\mathcal{Z}$ is isolated in $\mathcal{Z}$. So almost surely $\mathcal{Z}$ is uncountable.
:::

::: proof
For rational $q \ge 0$ let $d_q = \inf\{t \ge q : B_t = 0\}$. This is a stopping time by the proof of @prop:ctm-hitting-times, with the rational times in $[q, t]$. If $d_q < \infty$, then $B_{d_q} = 0$ and $W_t = B_{d_q + t}$. By the strong Markov property and Blumenthal's law, almost surely on $\{d_q < \infty\}$ there are zeros in $(d_q, d_q + \varepsilon)$ for each $\varepsilon > 0$. So outside of one null event, no $d_q$ is isolated from the right.

Let $t \in \mathcal{Z}$ be different from all $d_q$. Then $t > 0$. For each rational $q < t$ we have $q \le d_q \le t$, so $q \le d_q < t$. As $q \uparrow t$, the zeros $d_q$ tend to $t$, and $t$ is not isolated.

The set $\mathcal{Z}$ is closed and not empty, so it is a complete metric space. Without isolated points it is uncountable by @prop:baire-perfect-uncountable.
:::

Most zeros are not of the form $d_q$, since there are only countably many of these. Almost surely no zero of the form $d_q$ has a gap on its right, but it can have one on its left.

::: check chk:ctm-strong-markov
1. Let $\tau$ be the first time after $T_1$ at which $B$ is $0$. Is it a stopping time? What is the law of $B_{\tau + 1}$?
2. Where does the proof of @thm:ctm-strong-markov use the continuity of the paths?
3. Let $\tau$ be the time in $[0, 1]$ at which $B$ takes its maximum. Is it a stopping time?
:::
