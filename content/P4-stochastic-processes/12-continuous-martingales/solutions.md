---
title: Solutions
---

## Check yourself

::: answer chk:ctm-opening
1. It is $\frac{1 - e^{-2}}{1 - e^{-4}} = \frac{1}{1 + e^{-2}} = 0.8808$.
2. The limit $b \to \infty$. With $\mu = -\frac12$ and $a = 1$ it is $e^{2 \mu a} = e^{-1} = 0.368$.
3. Too large: it misses exits after which the path comes back within the same step.
:::

::: answer chk:ctm-filtrations
1. $\tau + c$ is one, since $\{\tau + c \le t\} = \{\tau \le t - c\}$. In general $\max(\tau - c, 0)$ is not: it announces $\tau$ in advance.
2. $T_A = 0$ almost surely, since the path takes positive values in each interval $(0, \varepsilon)$. But $B_{T_A} = 0 \notin A$.
3. In general no. At this grid time we would have to know that $\tau$ comes before the next one.
:::

::: answer chk:ctm-regularity
1. The first step fails. The supremum over the dyadic times is $0$ almost surely, and over $[0, 1]$ it is $1$.
2. The event $\Lambda$ depends on all times, and $N_t$ is defined by cases on $\Lambda$. So $\Lambda$ must be in each $\mathcal{F}_t$.
3. Yes, both. A bounded family is uniformly integrable, so @prop:ctm-convergence applies.
:::

::: answer chk:ctm-optional
1. For $\mu = 0$ the martingale is the constant $1$.
2. No. Otherwise @cor:ctm-unbounded would give $1 = \mathbb{E}[B_\tau] = 0$.
3. With $w = e^{2 \mu a}$ it is $\frac{w - 1}{w - 1/w} = \frac{w}{w + 1} = \frac{1}{1 + e^{-2 \mu a}}$.
:::

::: answer chk:ctm-strong-markov
1. Yes, by the proof of @prop:ctm-hitting-times. Since $B_\tau = 0$, the law of $B_{\tau + 1}$ is $N(0, 1)$.
2. In the limit $n \to \infty$. Continuity from the right at the times $\tau + t_i$ is enough there.
3. No. Almost surely $\tau < 1$, since the path reversed from the time $1$ takes positive values at once. After $\tau$ the path stays at or below $B_\tau$ up to the time $1$, but a Brownian motion takes positive values at once.
:::

::: answer chk:ctm-reflection
1. It is $\mathbb{P}(B_1 \ge 2) = 0.0228$.
2. No. The paths of $M$ increase, and those of $\lvert B \rvert$ do not.
3. $\frac2\pi \arcsin \frac12 = \frac13$. Since $\frac2\pi \arcsin \frac{\sqrt3}{2} = \frac23$, the second value is also $\frac13$.
:::

::: answer chk:ctm-dynkin
1. The function $h$ is not in $C^2$ at $0$ for $d = 1$ and not defined at $0$ for $d \ge 2$. For $r > 0$ it can be cut off near $0$.
2. It is $(1/2)^{3 - 2} = \frac12$.
3. No: the left side is $1$ and the right side is $0$. The function does not have compact support, and $\mathbb{E}[T_1] = \infty$.
:::

## Exercises

::: solution exr:ctm-max-numbers
By @cor:ctm-maximum they are $2(1 - \Phi(1)) = 0.3173$ and $2(1 - \Phi(\frac12)) = 0.6171$. By @eq:ctm-bridge the last one is $e^{-2} = 0.1353$.
:::

::: solution exr:ctm-exit-numbers
Here $\mu = 1$, $a = 2$ and $b = 1$. So $q = \frac{e^2 - 1}{e^2 - e^{-4}} = 0.8668$ and $\mathbb{E}[\tau] = 3q - 1 = 1.6004$. Without a drift it is $ab = 2$.
:::

::: solution exr:ctm-one-martingale
Use $e^{-2 \mu X_t}$ as in @prop:ctm-wald. The equation $q e^{-2 \mu a} + (1 - q) e^{2 \mu b} = 1$ becomes $0 = 0$ for $\mu = 0$. Subtract $1$ and divide by $2 \mu$ first. Then $\mu \to 0$ gives $-qa + (1 - q) b = 0$, which is the equation of the martingale $B_t$. For $b \to \infty$, $q \to 1$ if $\mu > 0$, and $q \to e^{2 \mu a}$ if $\mu < 0$.
:::

::: solution exr:ctm-hitting
1. The sets $F_n$ are closed and increase to $G$, so the $T_{F_n}$ decrease and are at least $T_G$. If $t > T_G$, there is an $s < t$ with $X_s \in G$. Then $X_s \in F_n$ for large $n$, so $T_{F_n} < t$. Hence $\{T_G < t\} = \bigcup_n \{T_{F_n} < t\} \in \mathcal{F}_t$.
2. Consider the class of the sets $A \subseteq \Omega$ for which two paths that agree on $[0, 1]$ are both in $A$ or both outside. It is a σ-algebra and contains $\{X_u \in C\}$ for $u \le 1$, so it contains $\mathcal{F}_1$. The paths $w(s) = s$ and $w'(s) = 1 - \lvert s - 1 \rvert$ agree on $[0, 1]$. But $T_{(1, \infty)}(w) = 1$ and $T_{(1, \infty)}(w') = \infty$. So $\{T_{(1, \infty)} \le 1\} \notin \mathcal{F}_1$.
:::

::: solution exr:ctm-drift-passage
1. Let $\tau_b$ be the exit time from $(-b, a)$. As $b \to \infty$, $\tau_b$ increases to $T$, since the path is bounded on bounded intervals. With $q$ from @eq:ctm-drift-exit, $\mu \, \mathbb{E}[\tau_b] = a - (a + b)(1 - q)$ and $1 - q = \frac{1 - e^{-2 \mu a}}{e^{2 \mu b} - e^{-2 \mu a}}$. So $(a + b)(1 - q) \to 0$, and monotone convergence gives $\mathbb{E}[T] = a / \mu$.
2. Let $\theta = \sqrt{\mu^2 + 2 \lambda} - \mu \ge 0$. Then $\theta \mu + \frac{\theta^2}{2} = \lambda$, so $e^{\theta X_t - \lambda t} = e^{\theta B_t - \theta^2 t/2}$ is a martingale. For $t \le T$ it is at most $e^{\theta a}$, and $T < \infty$ almost surely. By @cor:ctm-unbounded, $1 = \mathbb{E}[e^{\theta a - \lambda T}]$.
3. Let $\psi(\lambda) = -a(\sqrt{\mu^2 + 2 \lambda} - \mu)$. As $\lambda \downarrow 0$, $\psi''(\lambda) = a (\mu^2 + 2 \lambda)^{-3/2}$ tends to the variance, by monotone convergence of the first two moments. So $\operatorname{Var}(T) = a/\mu^3$.
:::

::: solution exr:ctm-maximum-process
1. $M_t$ has the law of $\lvert B_t \rvert$, so $\mathbb{E}[M_t] = \sqrt{2t/\pi}$ and $\operatorname{Var}(M_t) = t (1 - \frac2\pi)$.
2. Let $\hat B_s = B_{t-s} - B_t$ for $s \le t$. It is a Gaussian process with the mean $0$ and the covariance $\min(s, s')$, and its paths are continuous. So it is a Brownian motion on $[0, t]$, and $M_t - B_t = \max_{s \le t} \hat B_s$ has the law of $\lvert B_t \rvert$.
3. By part 2, $t = \mathbb{E}[(M_t - B_t)^2] = t - 2 \, \mathbb{E}[M_t B_t] + t$, so $\mathbb{E}[M_t B_t] = \frac t2$ and $\mathbb{E}[M_t (M_t - B_t)] = \frac t2$. The product of the two means is $\frac{2t}{\pi} \ne \frac t2$. They are not independent.
:::

::: solution exr:ctm-cauchy
1. By @prop:ctm-first-passage, $T + T'$ has the law of $T_2$, which is the law of $4 T_1$. In the same way the mean of $n$ copies has the law of $\frac1n T_n$, which is the law of $n T_1$. It tends to $\infty$ in probability.
2. $T_a$ is a function of $X$, so it is independent of $Y$. By Fubini's theorem and with $u = \frac1t$ the density at $y$ is
$$ \int_0^\infty \frac{e^{-y^2/(2t)}}{\sqrt{2 \pi t}} \cdot \frac{a \, e^{-a^2/(2t)}}{\sqrt{2 \pi t^3}} \, dt = \frac{a}{2 \pi} \int_0^\infty e^{-(a^2 + y^2) u/2} \, du = \frac{a}{\pi (a^2 + y^2)} . $$
:::

::: solution exr:ctm-next-zero
1. The process $t^{-1/2} B_{tu}$, $u \ge 0$, is a Brownian motion. $B$ has no zero in $[s, t]$ if and only if the last zero of this process before $1$ is less than $\frac st$. Use @prop:ctm-arcsine-last-zero.
2. For $t > 1$, $\{d_1 > t\}$ says that there is no zero in $[1, t]$. So $\mathbb{P}(1/d_1 < s) = \frac2\pi \arcsin \sqrt s$ with $s = \frac1t$, and $1/d_1$ has the arcsine law. Since $\arcsin x \ge x$, $\mathbb{E}[d_1] \ge \int_1^\infty \frac2\pi t^{-1/2} \, dt = \infty$. It is a stopping time, by the proof of @prop:ctm-hitting-times on $[1, t]$.
:::

::: solution exr:ctm-optional-ui
1. By @prop:ctm-convergence $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$. By @thm:ctm-optional-stopping $M_{\tau \wedge n} = \mathbb{E}[M_n \mid \mathcal{F}_{(\tau \wedge n)+}]$, so $\mathbb{E} \lvert M_{\tau \wedge n} \rvert \le \mathbb{E} \lvert M_\infty \rvert$, and $M_\tau$ is integrable by Fatou's lemma. Let $A \in \mathcal{F}_{\tau+}$ and $A_n = A \cap \{\tau < n\}$. This event is in $\mathcal{F}_n$ and in $\mathcal{F}_{(\tau \wedge n)+}$, so
$$ \mathbb{E}[M_\tau ; A_n] = \mathbb{E}[M_{\tau \wedge n} ; A_n] = \mathbb{E}[M_n ; A_n] = \mathbb{E}[M_\infty ; A_n] . $$
Let $n \to \infty$, and add $\mathbb{E}[M_\infty ; A \cap \{\tau = \infty\}]$ on both sides: $\mathbb{E}[M_\tau ; A] = \mathbb{E}[M_\infty ; A]$. So $M_\tau = \mathbb{E}[M_\infty \mid \mathcal{F}_{\tau+}]$, and the same holds for $\sigma$. The tower rule gives the claim.
2. Let $s < t$ and $A \in \mathcal{F}_s$. The time $\tau$ that is $s$ on $A$ and $t$ outside is a stopping time, and so is the constant $t$. So $\mathbb{E}[X_s ; A] + \mathbb{E}[X_t ; A^c] = \mathbb{E}[X_0] = \mathbb{E}[X_t]$. Hence $\mathbb{E}[X_s ; A] = \mathbb{E}[X_t ; A]$.
:::

::: solution exr:ctm-not-strong
1. On $\{X_s > 0\}$ we have $X_t = X_s + t - s$. On $\{X_s = 0\} = \{\xi \ge s\}$ all $X_u$ with $u \le s$ are $0$, so $\mathcal{F}_s$ gives only this event. The exponential law has no memory, so there $X_t$ has the law of $\max(t - s - \xi, 0)$.
2. $\{\xi < t\} = \{X_t > 0\} \in \mathcal{F}_t$. We have $X_\xi = 0$ and $X_{\xi + u} = u$ for all $u \ge 0$. A new start from $0$ would wait for an exponential time.
3. The limit. For $\tau_n > \xi$ the state $X_{\tau_n}$ is positive, and the future is the line $X_{\tau_n} + u$. As $n \to \infty$ the state tends to $0$, but the law of the future does not tend to the law for the start $0$. In the proof for $B$ the law of $W^n$ does not depend on the state, so this problem does not arise.
:::

::: solution exr:ctm-two-levels
1. $T - T_a$ is the first time at which $W$ is $-(a + b)$. It is independent of $T_a$ and has the law of $T_{a+b}$, so $T$ has the law of $T_{2a+b}$ by @prop:ctm-first-passage. The path reflected at $T_a$ is at $2a + b$ for the first time at $T$, which gives the same result.
2. Let $E$ and $E'$ be the events that $B$ reaches $a$, respectively $-a$, by the time $t$. Both have the probability $\mathbb{P}(M_t \ge a)$, and the event in the middle is $E \cup E'$. This gives the upper bound. On $E \cap E'$ the path goes from one level to the other by the time $t$. By part 1 with $b = a$, for both orders, $\mathbb{P}(E \cap E') \le 2 \, \mathbb{P}(M_t \ge 3a)$.
3. $4 (1 - \Phi(1)) = 0.6346$ and $4 (1 - \Phi(1)) - 4 (1 - \Phi(3)) = 0.6292$.
:::

::: solution exr:ctm-closest
1. Almost surely $\lvert B_t \rvert \to \infty$, so the infimum is reached. For $0 < r < \lvert x \rvert$ it is at most $r$ if and only if $S_r < \infty$, and this has the probability $r / \lvert x \rvert$.
2. Let $\tau = S_r \wedge S_R$ and $q = \mathbb{P}_x(S_r < S_R)$. Dynkin's formula for $\lvert y \rvert^2$, cut off outside of the disc of radius $R$, gives $2 \, \mathbb{E}_x[\tau] = \mathbb{E}_x \lvert B_\tau \rvert^2 - \lvert x \rvert^2 \ge (1 - q) R^2 - \lvert x \rvert^2$. Since $1 - q = \frac{\ln \lvert x \rvert - \ln r}{\ln R - \ln r}$, this tends to $\infty$ with $R$, and $S_r \ge \tau$.
3. Use part 2 of @prop:ctm-recurrence for the open sets $\{\lvert y \rvert < \frac1n\}$ and $\{\lvert y \rvert > n\}$.
:::

::: solution exr:ctm-hunt
1. This is a reading task. Compare with the times and the σ-algebra $\mathcal{F}_{\tau+}$ of @thm:ctm-strong-markov.
2. For fixed $r$ the process $(X_{r+t} - X_r)_t$ has independent increments with the laws of those of $X$, so it has the law of $X$. It is independent of $\mathcal{F}_r$: by independent increments it is independent of $X_{u_1}, \ldots, X_{u_k}$ for all $u_i \le r$, and such events form a π-system. So @eq:ctm-strong-grid holds with $X$ in the place of $B$. In the limit $\tau_n > \tau$ and $\tau_n \to \tau$, so right-continuity gives $X_{\tau_n + t} - X_{\tau_n} \to X_{\tau + t} - X_\tau$. The rest of the proof is unchanged.
3. $\{J \le t\} = \{N_t \ge 1\}$, so $J$ is a stopping time. After $J$ a new Poisson process starts, independent of $J$. The last jump before $1$, with the value $1$ if there is none, is not a stopping time: no jump follows it up to the time $1$.
:::

::: solution exr:ctm-kakutani
1. Let $\sigma$ be the exit time from a closed disc in $U$ with the centre $z$. The path after $\sigma$ is a Brownian motion with the start $B_\sigma$, and it leaves $U$ at the same point. So $\omega(z) = \mathbb{E}_z[\omega(B_\sigma)]$ by the strong Markov property and Fubini's theorem. By @prop:bmc-rotation $B_\sigma$ is uniform on the circle. Averaging over the radii shows that $\omega(z)$ is the mean of $\omega$ over the disc. The discs of one radius with the centres $z$ and $z'$ differ by a set whose area tends to $0$ as $z' \to z$, and $0 \le \omega \le 1$. So $\omega$ is continuous.
2. If $\omega(z) = 0$, the mean of the continuous function $\omega \ge 0$ over a disc round $z$ is $0$, so $\omega = 0$ on this disc. Hence $\{\omega = 0\}$ is open. By continuity it is closed in $U$. Since $U$ is connected, it is empty or $U$.
3. By @prop:ctm-recurrence, $\omega(z) = \frac{\ln R - \ln \lvert z \rvert}{\ln R - \ln r}$. For $r \to 0$ it tends to $0$: the path does not see a single point.
4. This is a reading task. We assume that $U$ is bounded, so that $\mathbb{E}_z[\tau] < \infty$ by @ex:ctm-ball.
:::

::: solution exr:ctm-compute
With seed $6$ the fractions in the ten classes are

| class | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simulated | 0.2061 | 0.0912 | 0.0738 | 0.0665 | 0.0635 | 0.0642 | 0.0666 | 0.0741 | 0.0914 | 0.2028 |
| exact | 0.2048 | 0.0903 | 0.0738 | 0.0669 | 0.0641 | 0.0641 | 0.0669 | 0.0738 | 0.0903 | 0.2048 |

With sign changes only, the first class gets $0.2511$ and the last one $0.1636$. A pair of zeros between two grid times gives no sign change. So the last sign change comes too early, and the classes on the left gain.
:::

::: solution exr:ctm-lean
The lemma `IsBrownianReal.neg` of Mathlib is the statement. Its proof uses that the finite-dimensional laws are Gaussian with the same covariances, and that $-B$ has continuous paths if $B$ has.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (-B) P :=
  hB.neg
```
:::

::: solution exr:ctm-enlarge
Let $s < s_n < t$ with $s_n \downarrow s$, and let $A \in \mathcal{F}_{s+}$. Then $A \in \mathcal{F}_{s_n}$, so $\mathbb{E}[M_t ; A] = \mathbb{E}[M_{s_n} ; A]$. The variables $M_{s_n} = \mathbb{E}[M_t \mid \mathcal{F}_{s_n}]$ are uniformly integrable (P3, @prop:mconv-cexp-ui) and tend to $M_s$, so they converge in $L^1$. Hence $\mathbb{E}[M_t ; A] = \mathbb{E}[M_s ; A]$, and $M_s$ is $\mathcal{F}_{s+}$-measurable. A set of $\bar{\mathcal{F}}_s$ differs from such an $A$ by a null set, which changes neither mean.
:::

::: solution exr:ctm-second-moment
1. Let $D = B_t - B_s$ for $s < t$. It is independent of $\mathcal{F}_s$ with $\mathbb{E}[D^2] = t - s$ and $\mathbb{E}[D^4] = 3 (t - s)^2$. So the conditional mean of $B_t^4 - 6 t B_t^2 + 3 t^2$ is
$$ B_s^4 + 6 (t - s) B_s^2 + 3 (t - s)^2 - 6t (B_s^2 + t - s) + 3 t^2 = B_s^4 - 6 s B_s^2 + 3 s^2 . $$
2. As in @prop:ctm-wald, $\mathbb{P}(\tau > n)$ decreases at least geometrically, so $\mathbb{E}[\tau^2] < \infty$. The martingale stopped at $\tau$ is at most $a^4 + 6 a^2 \tau + 3 \tau^2$ in absolute value. By dominated convergence $a^4 - 6 a^2 \, \mathbb{E}[\tau] + 3 \, \mathbb{E}[\tau^2] = 0$. With $\mathbb{E}[\tau] = a^2$ this gives $\mathbb{E}[\tau^2] = \frac53 a^4$ and $\operatorname{Var}(\tau) = \frac23 a^4$.
:::
