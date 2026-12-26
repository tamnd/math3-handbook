---
title: "Time change"
---

Let $M$ be a continuous local martingale with $M_0 = 0$. Its bracket $\langle M \rangle$ is continuous and increasing, and it can stay constant on intervals. Its right inverse
$$ \tau_s = \inf\{t \ge 0 : \langle M \rangle_t > s\}, \qquad s \ge 0 , $$ {#eq:bdg-clock}
with $\inf \emptyset = \infty$, is the clock of $M$. This section proves that $M$ read on this clock, $W_s = M_{\tau_s}$, is a Brownian motion. So $M_t = W_{\langle M \rangle_t}$: every continuous local martingale is a Brownian motion that runs at the speed $d\langle M \rangle_t / dt$.

A first step shows that $M$ does not move while $\langle M \rangle$ is constant. Without it, $W$ could jump at the times where $\tau$ jumps.

::: lemma lem:bdg-constancy (Intervals of constancy)
Let $M$ be a continuous local martingale. Almost surely, for all $a < b$, the path of $M$ is constant on $[a, b]$ if and only if $\langle M \rangle_a = \langle M \rangle_b$.
:::

::: proof
For a rational $q \ge 0$ let $\sigma_q = \inf\{t > q : \langle M \rangle_t > \langle M \rangle_q\}$. Since $\{\sigma_q < t\}$ is the union of the events $\{\langle M \rangle_r > \langle M \rangle_q\}$ over the rationals $r \in (q, t)$, and the filtration is right-continuous, $\sigma_q$ is a stopping time. The process $N_t = M_{t \wedge \sigma_q} - M_{t \wedge q} = \int_0^t \mathbf{1}_{(q, \sigma_q]}(s) \, dM_s$ has the bracket $\langle N \rangle_t = \int_0^t \mathbf{1}_{(q, \sigma_q]} \, d\langle M \rangle = \langle M \rangle_{t \wedge \sigma_q} - \langle M \rangle_{t \wedge q} = 0$ by @prop:itoi-stopping. By @cor:qvs-bracket-zero, $N = 0$ almost surely, so $M$ is constant on $[q, \sigma_q]$. Outside a null set this holds for all rationals $q$ at once. If $\langle M \rangle_a = \langle M \rangle_b$, then $\sigma_q \ge b$ for each rational $q \in (a, b)$, so $M$ is constant on $[q, b]$, and by continuity on $[a, b]$.

For the converse, let $\rho_q = \inf\{t > q : M_t \ne M_q\}$, again a stopping time. The process $M_{t \wedge \rho_q} - M_{t \wedge q}$ is $0$, so its bracket $\langle M \rangle_{t \wedge \rho_q} - \langle M \rangle_{t \wedge q}$ is $0$. If $M$ is constant on $[a, b]$, then $\rho_q \ge b$ for each rational $q \in (a, b)$, and $\langle M \rangle$ is constant on $[q, b]$, hence on $[a, b]$.
:::

::: theorem thm:bdg-dds (Dambis, Dubins and Schwarz)
Let $M$ be a continuous local martingale with $M_0 = 0$ and $\langle M \rangle_\infty = \infty$ almost surely, and let $\tau_s$ be its clock @eq:bdg-clock.

1. Each $\tau_s$ is a finite stopping time, $s \mapsto \tau_s$ is increasing and right-continuous, and $\langle M \rangle_{\tau_s} = s$.
2. The process $W_s = M_{\tau_s}$ is a Brownian motion for the filtration $\mathcal{G}_s = \mathcal{F}_{\tau_s}$, and almost surely $M_t = W_{\langle M \rangle_t}$ for all $t \ge 0$.
3. Let $N$ be a second continuous local martingale with $N_0 = 0$, $\langle N \rangle = \langle M \rangle$ and $\langle M, N \rangle = 0$. Then $(M_{\tau_s}, N_{\tau_s})_{s \ge 0}$ is a $(\mathcal{G}_s)$ Brownian motion in $\mathbb{R}^2$.
:::

::: proof
Part 1. The event $\{\tau_s < t\}$ is the union of the events $\{\langle M \rangle_r > s\}$ over the rationals $r < t$, so $\tau_s$ is a stopping time, and it is finite since $\langle M \rangle_\infty = \infty$. It increases with $s$. The set $\{t : \langle M \rangle_t > s\}$ is the union of the sets $\{t : \langle M \rangle_t > s'\}$ over $s' > s$, so $\tau_s = \inf_{s' > s} \tau_{s'}$, which is the right continuity. By the continuity of $\langle M \rangle$, $\langle M \rangle_{\tau_s} = s$.

Part 2. The path $s \mapsto W_s$ is right-continuous by part 1. At a time $s$ where $\tau$ jumps, $\langle M \rangle$ equals $s$ on the whole interval $[\tau_{s-}, \tau_s]$, with $\tau_{s-} = \lim_{s' \uparrow s} \tau_{s'}$. By @lem:bdg-constancy, $M$ is constant there, so $M_{\tau_{s-}} = M_{\tau_s}$ and $W$ is continuous. Also $\langle M \rangle = 0$ on $[0, \tau_0]$, so $M$ is constant there by @lem:bdg-constancy, and $W_0 = M_{\tau_0} = M_0 = 0$. Since $\tau$ increases, $(\mathcal{G}_s)$ is a filtration. It is complete, and it is right-continuous. If $A \in \mathcal{G}_{s_n}$ for a sequence $s_n \downarrow s$, then $A \cap \{\tau_s < t\} = \bigcup_n (A \cap \{\tau_{s_n} < t\}) \in \mathcal{F}_t$. As in @lem:ctm-dyadic, this means $A \in \mathcal{F}_{\tau_s +}$, and $\mathcal{F}_{\tau_s +} = \mathcal{F}_{\tau_s}$ since $(\mathcal{F}_t)$ is right-continuous (@def:ctm-usual-conditions). The variable $W_s = M_{\tau_s}$ is $\mathcal{G}_s$-measurable, by the remark after @lem:ctm-dyadic.

Fix $n$. The stopped process $M^{\tau_n}$ has the bracket $\langle M \rangle^{\tau_n} \le n$, so it is a martingale bounded in $L^2$ (@prop:qvs-h2-bracket), and $\mathbb{E} \sup_t \lvert M^{\tau_n}_t \rvert^2 \le 4n$ by Doob's inequality @eq:qvs-doob-infinity. Hence $X = M^{\tau_n}$ and $X = (M^{\tau_n})^2 - \langle M \rangle^{\tau_n}$ are local martingales dominated by an integrable variable, so they are martingales with $\sup_t \lvert X_t \rvert$ integrable (@prop:qvs-supermartingale). For such a martingale and finite stopping times $\sigma \le \tau$, $\mathbb{E}[X_\tau \mid \mathcal{F}_\sigma] = X_\sigma$. Indeed, for $A \in \mathcal{F}_\sigma$ the event $A \cap \{\sigma \le k\}$ is in $\mathcal{F}_{\sigma \wedge k}$, so optional stopping at the bounded times $\sigma \wedge k \le \tau \wedge k$ (@thm:ctm-optional-stopping) gives $\mathbb{E}[X_{\tau \wedge k} \mathbf{1}_{A \cap \{\sigma \le k\}}] = \mathbb{E}[X_{\sigma \wedge k} \mathbf{1}_{A \cap \{\sigma \le k\}}]$, and dominated convergence lets $k \to \infty$. With $\sigma = \tau_r \le \tau = \tau_s$ and $r \le s \le n$, the two choices of $X$ give
$$ \mathbb{E}[W_s \mid \mathcal{G}_r] = W_r , \qquad \mathbb{E}[W_s^2 - s \mid \mathcal{G}_r] = W_r^2 - r . $$
So $W$ and $W_s^2 - s$ are continuous $(\mathcal{G}_s)$ martingales, $\langle W \rangle_s = s$ by @thm:qvs-bracket, and @thm:bdg-levy shows that $W$ is a $(\mathcal{G}_s)$ Brownian motion. Finally, $\tau_{\langle M \rangle_t} \ge t$ and $\langle M \rangle$ is constant on $[t, \tau_{\langle M \rangle_t}]$, so by @lem:bdg-constancy $M_t = M_{\tau_{\langle M \rangle_t}} = W_{\langle M \rangle_t}$.

Part 3. The same arguments apply to $N$, since $\langle N \rangle = \langle M \rangle$. The process $W'_s = N_{\tau_s}$ is continuous, and $W'$ and $W'^2_s - s$ are $(\mathcal{G}_s)$ martingales. The local martingale $MN = MN - \langle M, N \rangle$, stopped at $\tau_n$, is dominated by $\frac12 \sup_t (\lvert M^{\tau_n}_t \rvert^2 + \lvert N^{\tau_n}_t \rvert^2)$, so $W W'$ is a $(\mathcal{G}_s)$ martingale and $\langle W, W' \rangle = 0$. @thm:bdg-levy with $d = 2$ ends the proof.
:::

The theorem is the **Dambis-Dubins-Schwarz theorem**. It reduces questions about the paths of a continuous local martingale to questions about Brownian paths, read on a random clock.

To see the clock at work, take $M_t = \int_0^t H_s \, dB_s$ on $[0, 1]$ with $H_s = 1 + B_s^2$ for $s \notin [0.4, 0.6)$ and $H_s = 0$ for $s \in [0.4, 0.6)$. Then $\langle M \rangle_t = \int_0^t H_s^2 \, ds$ is flat on $[0.4, 0.6]$, and $M$ is constant there, as @lem:bdg-constancy says. @fig:bdg-time-change plots $M$ against $t$ and against $\langle M \rangle_t$: in the second plot the flat piece disappears, and the path has the even roughness of a Brownian path. @fig:bdg-clock shows the clock: $\tau_s$ jumps at $s = \langle M \rangle_{0.4}$, over the interval where the bracket is flat.

::: figure fig:bdg-time-change {fig=p6-bdg-time-change width=0.95}
(a) A path of $M = \int H \, dB$ against $t$, with $H = 1 + B^2$ outside $[0.4, 0.6)$ and $H = 0$ inside (shaded). (b) The same values against $\langle M \rangle_t$: the path $W_s = M_{\tau_s}$ of @thm:bdg-dds.
:::

::: figure fig:bdg-clock {fig=p6-bdg-clock width=0.95}
(a) The bracket $\langle M \rangle_t$ of the process of @fig:bdg-time-change. (b) Its right inverse $\tau_s$, with a jump at the level where the bracket is flat.
:::

If $\langle M \rangle_\infty < \infty$ with positive probability, the clock runs out. The theorem then holds on a larger probability space that carries a Brownian motion $\beta$ independent of $\mathcal{F}_\infty$. One puts $W_s = M_{\tau_s}$ for $s < \langle M \rangle_\infty$ and $W_s = M_\infty + \beta_s - \beta_{\langle M \rangle_\infty}$ after; @exr:bdg-finite-clock proves that $W$ is a Brownian motion. The limit $M_\infty$ exists by the next corollary, which needs no extra space.

::: corollary cor:bdg-dds-convergence (Behaviour at large times)
Let $M$ be a continuous local martingale. Almost surely:

1. on $\{\langle M \rangle_\infty < \infty\}$, $M_t$ converges to a finite limit as $t \to \infty$;
2. on $\{\langle M \rangle_\infty = \infty\}$, $\limsup_{t \to \infty} M_t = \infty$ and $\liminf_{t \to \infty} M_t = -\infty$.
:::

::: proof
Replace $M$ by $M - M_0$, which changes neither the bracket nor the two events. Let $S_n = \inf\{t : \langle M \rangle_t \ge n\}$. The process $M^{S_n}$ is a martingale bounded in $L^2$ (@prop:qvs-h2-bracket), so it converges almost surely (@prop:ctm-convergence). On $\{\langle M \rangle_\infty < n\}$ we have $S_n = \infty$ and $M = M^{S_n}$. The union over $n$ gives part 1.

For part 2, let $a > 0$ and $T_a = \inf\{t : M_t \ge a\}$. The process $a - M^{T_a}$ is a continuous local martingale with values in $[0, \infty)$, so it is a supermartingale (@prop:qvs-supermartingale) and it converges almost surely (@prop:ctm-convergence). On $\{\sup_t M_t < a\}$ we have $T_a = \infty$, so $M$ converges there. Next let $R_n = \inf\{t : \lvert M_t \rvert \ge n\}$. The process $M^{R_n}$ is bounded by $n$, so $\mathbb{E} \langle M \rangle_{R_n} = \mathbb{E} M_{R_n}^2 \le n^2$ by @prop:qvs-h2-bracket, and $\langle M \rangle_{R_n} < \infty$ almost surely. On $\{\sup_t \lvert M_t \rvert < n\}$ we have $R_n = \infty$, so $\langle M \rangle_\infty < \infty$ there. A convergent path is bounded, so up to null sets
$$ \{\sup_t M_t < \infty\} \subseteq \{M \text{ converges}\} \subseteq \{\sup_t \lvert M_t \rvert < \infty\} \subseteq \{\langle M \rangle_\infty < \infty\} . $$
Hence $\sup_t M_t = \infty$ almost surely on $\{\langle M \rangle_\infty = \infty\}$. Since $M$ is continuous, this means $\limsup_t M_t = \infty$ there. The same argument for $-M$ gives $\liminf_t M_t = -\infty$.
:::

So $\{M \text{ converges}\} = \{\langle M \rangle_\infty < \infty\}$ up to a null set. If $\langle M \rangle_\infty = \infty$ almost surely, part 2 also follows from @thm:bdg-dds, since $\limsup_s W_s = \infty$ and $\liminf_s W_s = -\infty$ for a Brownian motion. The same reading turns the law of the iterated logarithm for $W$ into one for $M$ (@exr:bdg-lil).

::: check chk:bdg-dds
1. For $M_t = \int_0^t \sqrt{2} \, dB_s$, find $\langle M \rangle_t$, $\tau_s$ and $W_s$.
2. Let $M_t = \int_0^t \mathbf{1}_{\{s \le 1\}} \, dB_s$. What does @cor:bdg-dds-convergence say about $M$, and what is the limit?
:::
