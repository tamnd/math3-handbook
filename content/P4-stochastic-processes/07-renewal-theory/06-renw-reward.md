---
title: Renewal reward and regenerative processes
---

What does the lamp cost per year? The answer needs only two means, one for the cost and one for the length of a cycle.

## Rewards

::: theorem thm:renw-reward (Renewal reward theorem) {lean="none: the proof needs the almost sure limit of the count divided by the time and Wald's identity for the mean part, which are not in Lean yet"}
Let $(X_n, Y_n)$, $n \ge 1$, be i.i.d. pairs, where the $X_n > 0$ are the gaps of a renewal process with $\mu < \infty$, and $\mathbb{E}|Y_1| < \infty$. Let $C_t = \sum_{n \le N_t} Y_n$ be the reward of the cycles that are complete by the time $t$. Then
$$ \frac{C_t}{t} \to \frac{\mathbb{E}[Y_1]}{\mu} \quad \text{almost surely, and} \quad \frac{\mathbb{E}[C_t]}{t} \to \frac{\mathbb{E}[Y_1]}{\mu} . $$ {#eq:renw-reward}
This is the **renewal reward theorem**.
:::

::: proof
*Almost surely.* We write $C_t / t = (C_t / N_t) \cdot (N_t / t)$ for $N_t \ge 1$. As $t \to \infty$, $N_t \to \infty$ through the whole numbers, so the first factor tends to $\mathbb{E}[Y_1]$ by the strong law. The second tends to $1/\mu$ by @eq:renw-rate.

*In mean.* Let $\mathcal{G}_n$ be the $\sigma$-algebra of the first $n$ pairs. For it $N_t + 1$ is a stopping time with a finite mean, so Wald's identity for the $Y_n$ gives $\mathbb{E}[C_t] + \mathbb{E}[Y_{N_t + 1}] = \mathbb{E}[Y_1] \, (U(t) + 1)$. By @thm:renw-elementary it is enough that $\mathbb{E}|Y_{N_t + 1}| / t \to 0$. As in @eq:renw-age-z,
$$ \mathbb{E}|Y_{N_t + 1}| = \mathbb{E}\Big[\sum_{n=0}^{N_t} z(t - S_n)\Big] , \qquad z(s) = \mathbb{E}\big[|Y_1| \, \mathbf{1}_{\{X_1 > s\}}\big] . $$
The function $z$ is decreasing, is at most $\mathbb{E}|Y_1|$, and tends to $0$ by dominated convergence. Given $\varepsilon > 0$, choose $b$ with $z(b) \le \varepsilon$. The terms with $t - S_n \ge b$ add at most $\varepsilon (1 + U(t))$. The others have $S_n \in (t - b, t]$, and by @eq:renw-window they add at most $\mathbb{E}|Y_1| \, (2 + U(b))$. Divide by $t$: the limit superior is at most $\varepsilon / \mu$, for each $\varepsilon > 0$.
:::

The variables $X_n$ and $Y_n$ of one pair may be dependent. The gap that covers $t$ is not typical, so $\mathbb{E}[Y_{N_t + 1}]$ is in general not $\mathbb{E}[Y_1]$, but this one cycle does not matter in the long run.

::: example ex:renw-replacement (Replace the bulb before it fails)
A failure of a bulb costs $5$ units, since someone must come at once. A planned replacement costs $1$ unit. The rule is to replace each bulb at its failure or at the age $c$, whichever comes first. A cycle has the length $\min(X, c)$, and its cost is $1$ if $X > c$ and else $5$. For the gamma lifetimes $\mathbb{P}(X > c) = (1 + c) e^{-c}$ and $\mathbb{E}[\min(X, c)] = 2 - (2 + c) e^{-c}$, so the cost per thousand hours is
$$ \frac{5 - 4 (1 + c) e^{-c}}{2 - (2 + c) e^{-c}} . $$ {#eq:renw-replacement}
Without planned replacements, $c = \infty$, it is $\frac52$. The minimum is $2.265$ at $c \approx 1.305$, a saving of $9$ percent. For exponential lifetimes a planned replacement never pays, since an old bulb is as good as a new one (@exr:renw-replace-exponential).
:::

## Regenerative processes

Many rewards grow with the time, like the time that a queue is empty. The next notion covers a process whose path is cut into i.i.d. pieces.

::: definition def:renw-regenerative (Regenerative process)
Let $(Q_t)_{t \ge 0}$ be a process with values in a measurable space $E$, with $(t, \omega) \mapsto Q_t(\omega)$ measurable. It is a **regenerative process** if there is a renewal process $(S_n)$ such that the cycles
$$ \big( X_n, \ (Q_{S_{n-1} + s})_{0 \le s < X_n} \big) , \quad n \ge 1 , $$
are i.i.d. The times $S_n$ are its *regeneration times*.
:::

::: lean def:renw-regenerative
:::

The age $A_t$ and the residual life $R_t$ are regenerative. So is a positive recurrent chain from $x$, drawn as a step function of the time: the cycles are its excursions (@prop:cmc-excursions-iid).

::: proposition prop:renw-regenerative (Long-run fractions of time) {lean="none: the proof rests on the renewal reward theorem, which is not in Lean yet"}
Let $(Q_t)$ be regenerative with $\mu < \infty$, and let $g : E \to \mathbb{R}$ be measurable with $\mathbb{E}\big[\int_0^{X_1} |g(Q_s)| \, ds\big] < \infty$. Then
$$ \frac1t \int_0^t g(Q_s) \, ds \to \frac1\mu \, \mathbb{E}\Big[ \int_0^{X_1} g(Q_s) \, ds \Big] \quad \text{almost surely} . $$ {#eq:renw-regenerative}
For $g = \mathbf{1}_B$, the fraction of time in $B$ tends to the mean time in $B$ in one cycle over $\mu$.
:::

::: proof
Let $g \ge 0$, and let $Y_n = \int_{S_{n-1}}^{S_n} g(Q_s) \, ds$. The pairs $(X_n, Y_n)$ are i.i.d., and $\int_0^t g(Q_s) \, ds$ lies between $C_t = Y_1 + \cdots + Y_{N_t}$ and $C_t + Y_{N_t + 1}$. By @thm:renw-reward $C_t / t \to \mathbb{E}[Y_1]/\mu$. Since the averages of the $Y_n$ converge, $Y_n / n \to 0$ almost surely, so $Y_{N_t + 1}/t \to 0$. For a general $g$ take the positive and the negative part.
:::

@fig:renw-reward shows an example. The law of $X$ may be arithmetic here.

::: figure fig:renw-reward {fig=p4-renw-reward width=1.0 panels=2}
A server that works and rests in turn, a regenerative process. (a) The path, which is $1$ while the server works, with a regeneration at the start of each work period. The shaded areas are the rewards $Y_n$. (b) The fraction of time at work up to $t$, with the limit $\frac{2}{3}$, for work times of the mean $2$ and rest times of the mean $1$.
:::

::: example ex:renw-time-averages (The inspection paradox without a limit law)
Take $Q_t = R_t$ and $g(r) = r$. In a cycle of the length $X$ the residual life falls from $X$ to $0$, and the area under it is $\frac12 X^2$. So for $\mathbb{E}[X^2] < \infty$ the average $\frac1t \int_0^t R_s \, ds$ tends to $\mathbb{E}[X^2]/(2\mu)$ almost surely. For the earthquakes of Section 7.1 the same area can be read off the data. Averaged over all times between the first and the last of them, the wait for the next one is $\sum X_n^2 / (2 \sum X_n) = 25.81$ days. This is longer than the mean gap of $23.79$ days.
:::

::: check chk:renw-reward
1. A machine works for a time with the mean 9 days and is then repaired for a time with the mean 1 day. Which fraction of the time does it work? What must be i.i.d. here?
2. Find the long-run fraction of the time at which the bulb in the lamp is older than 1, and compare with @chk:renw-age.
3. A taxi earns $Y_n$ on the trip $n$, which takes the time $X_n$. Is the income per hour the mean of $Y_n / X_n$?
:::
