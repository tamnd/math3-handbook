---
title: Regularity and the inequalities
---

A right-continuous process on $[0, T]$ is fixed by its values on a countable dense set. So the inequalities of P3 pass to continuous time by a limit.

::: proposition prop:ctm-doob (Doob's inequalities) {lean="none: Mathlib has maximal_ineq for discrete time only, and the passage to right-continuous paths is long"}
Let $T > 0$.

1. Let $X$ be a submartingale, and let all its paths be right-continuous. Then $\lambda \, \mathbb{P}\big(\sup_{t \le T} X_t \ge \lambda\big) \le \mathbb{E}[X_T^+]$ for $\lambda > 0$.
2. Let $M$ be a martingale, and let all its paths be right-continuous. Then for $p > 1$
$$ \big\lVert \sup_{t \le T} \lvert M_t \rvert \big\rVert_p \le \frac{p}{p - 1} \, \lVert M_T \rVert_p . $$ {#eq:ctm-doob-lp}
:::

::: proof
Let $D_n = \{k 2^{-n} T : 0 \le k \le 2^n\}$. By right-continuity the supremum over $[0, T]$ is the supremum over $\bigcup_n D_n$, and it is the increasing limit of the maxima over $D_n$. In particular it is measurable. The values on $D_n$ form a submartingale in discrete time.

1. For $0 < \nu < \lambda$ the events $\{\max_{D_n} X > \nu\}$ increase to $\{\sup X > \nu\}$. So $\nu \, \mathbb{P}(\sup X > \nu) \le \mathbb{E}[X_T^+]$ by @thm:mart-doob-maximal. Let $\nu \uparrow \lambda$.
2. If $\lVert M_T \rVert_p = \infty$, there is nothing to prove. Otherwise use @thm:mart-doob-lp on $D_n$, and monotone convergence.
:::

::: example ex:ctm-exponential-bound (An exponential bound)
Let $a, t, \theta > 0$. The process $e^{\theta B_s - \theta^2 s/2}$ is a martingale, so $e^{\theta B_s}$ is a submartingale with the mean $e^{\theta^2 s/2}$. By part 1 with $\lambda = e^{\theta a}$, $\mathbb{P}(\max_{s \le t} B_s \ge a) \le e^{-\theta a + \theta^2 t/2}$. The best choice is $\theta = \frac at$:
$$ \mathbb{P}\Big(\max_{s \le t} B_s \ge a\Big) \le e^{-a^2/(2t)} . $$
For $a = 2$ and $t = 1$ this is $0.1353$. @cor:ctm-maximum gives the exact value $0.0455$. The bound has the right exponent, and its proof needs no symmetry. So it also works for other processes with an exponential martingale.
:::

::: proposition prop:ctm-convergence (Convergence) {lean="none: the proof needs the upcrossing bound on dyadic times, which is not in Lean yet"}
Let $X$ be a submartingale, let all its paths be right-continuous, and let $\sup_t \mathbb{E}[X_t^+] < \infty$. Then $X_t$ converges almost surely as $t \to \infty$ to an integrable variable $X_\infty$. If $M$ is a uniformly integrable martingale, and all its paths are right-continuous, then also $M_t \to M_\infty$ in $L^1$, and $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$ almost surely for each $t$.
:::

::: proof
Let $a < b$ be rational. Let $U_n$ be the number of upcrossings of $[a, b]$ by $X$ at the times $k 2^{-n} \le n$. By @thm:mconv-upcrossing, $(b - a) \mathbb{E}[U_n] \le \sup_t \mathbb{E}[X_t^+] + \lvert a \rvert$. The $U_n$ increase, so $U = \lim_n U_n$ has a finite mean and is finite almost surely. If $\liminf_t X_t < a < b < \limsup_t X_t$, then by right-continuity the path is below $a$ and above $b$ at dyadic times, in turn and infinitely often, so $U = \infty$. The union over the pairs $a < b$ is a null event, and outside of it $X_t$ has a limit in $[-\infty, \infty]$. By Fatou's lemma $\mathbb{E} \lvert X_\infty \rvert \le \sup_t \mathbb{E} \lvert X_t \rvert \le 2 \sup_t \mathbb{E}[X_t^+] - \mathbb{E}[X_0] < \infty$.

For $M$, @thm:mconv-ui gives $M_n \to M_\infty$ in $L^1$ along the integers. For $n \ge t$ we have $M_t = \mathbb{E}[M_n \mid \mathcal{F}_t]$, and $n \to \infty$ gives $M_t = \mathbb{E}[M_\infty \mid \mathcal{F}_t]$. So for $t \ge n$ we have $\mathbb{E} \lvert M_t - M_n \rvert = \mathbb{E} \big\lvert \mathbb{E}[M_\infty - M_n \mid \mathcal{F}_t] \big\rvert \le \mathbb{E} \lvert M_\infty - M_n \rvert$, and $M_t \to M_\infty$ in $L^1$.
:::

Both results need right-continuous paths. For the inequalities @ex:ctm-bad-version shows this. For the convergence, take the $U$ of that example, and let $M_t = 1$ if $t - U$ is one of the numbers $0, 1, 2, \ldots$ and $M_t = 0$ otherwise. Again $M_t = 0$ almost surely for each $t$, but no path converges. The next theorem says that good paths can be had. Two processes $M$ and $N$ are modifications of each other if $\mathbb{P}(M_t = N_t) = 1$ for each $t$ (@def:bmc-modification).

::: theorem thm:ctm-cadlag (Càdlàg modification) {lean="none: the càdlàg modification needs the upcrossing bound and the usual conditions, which are not in Lean yet"}
Let the filtration satisfy the usual conditions, and let $M$ be a martingale. Then $M$ has a modification $N$ that is a martingale and whose paths are all càdlàg.
:::

::: proof
Let $D$ be the set of the dyadic rationals $k 2^{-n} \ge 0$.

*Limits exist.* Let $T \in \{1, 2, \ldots\}$, and let $a < b$ be rational. On the times $k 2^{-n} \le T$ the mean number of upcrossings of $[a, b]$ is at most $(\mathbb{E} \lvert M_T \rvert + \lvert a \rvert)/(b - a)$, and $\lambda \, \mathbb{P}(\max \lvert M \rvert \ge \lambda) \le \mathbb{E} \lvert M_T \rvert$ by @thm:mart-doob-maximal for $\lvert M \rvert$. Let $n \to \infty$. Outside a null event $\Lambda$, for all $T$, $a$ and $b$, the values on $D \cap [0, T]$ have finitely many upcrossings of $[a, b]$ and are bounded. Take a path outside $\Lambda$. If $M_q$ had no limit as $q \downarrow t$ in $D$, there would be rational $a < b$ between the lower and the upper limit, and infinitely many upcrossings. The same holds for $q \uparrow t$. So for all $t$ the limits $M_{t+} = \lim_{q \downarrow t, \, q \in D, \, q > t} M_q$ and $M_{t-}$ (for $t > 0$) exist and are finite.

*The process.* Let $N_t = M_{t+}$ outside $\Lambda$ and $N_t = 0$ on $\Lambda$. If $\lvert M_q - N_t \rvert \le \varepsilon$ for all $q \in D \cap (t, t + \delta)$, then $\lvert N_s - N_t \rvert \le \varepsilon$ for $s \in [t, t + \delta)$. So $N$ is right-continuous, and in the same way its limits from the left are $M_{t-}$. The null event $\Lambda$ is in $\mathcal{F}_0$. So $N_t$ is $\mathcal{F}_s$-measurable for each $s > t$, and it is $\mathcal{F}_t$-measurable by right-continuity of the filtration.

*Modification.* Let $q_n \in D$ decrease to $t$, with $t < q_n \le T$. The variables $M_{q_n} = \mathbb{E}[M_T \mid \mathcal{F}_{q_n}]$ are uniformly integrable by @prop:mconv-cexp-ui, and they converge to $N_t$ almost surely. By @thm:mct-vitali they converge in $L^1$. For $A \in \mathcal{F}_t$ we have $\mathbb{E}[M_{q_n} ; A] = \mathbb{E}[M_t ; A]$, so $\mathbb{E}[N_t ; A] = \mathbb{E}[M_t ; A]$. Both variables are $\mathcal{F}_t$-measurable, so $N_t = M_t$ almost surely. Then $N$ is a martingale too.
:::

The proof shows that $M_t = \mathbb{E}[M_{t+} \mid \mathcal{F}_t]$ for each filtration. Right-continuity of the filtration removes the conditional expectation.

::: example ex:ctm-no-version (A jump that no modification removes)
Let $\xi = \pm 1$ with probability $\frac12$ each. Let $\mathcal{F}_t$ contain the events of probability $0$ and $1$ for $t \le 1$, and all events for $t > 1$. The process $M_t = \xi \mathbf{1}_{\{t > 1\}}$ is a martingale. A right-continuous modification $N$ would have $N_1 = \lim_n N_{1 + 1/n} = \xi$ almost surely, but $N_1 = M_1 = 0$ almost surely. So there is none. The filtration is not right-continuous at $1$.
:::

::: check chk:ctm-regularity
1. Why does @prop:ctm-doob fail for the process of @ex:ctm-bad-version? Name the step of the proof.
2. Where does the proof of @thm:ctm-cadlag use that $\mathcal{F}_0$ contains the null sets?
3. Let $\lvert M_t \rvert \le 1$ for all $t$, with right-continuous paths. Does $M_t$ converge almost surely, and in $L^1$?
:::
