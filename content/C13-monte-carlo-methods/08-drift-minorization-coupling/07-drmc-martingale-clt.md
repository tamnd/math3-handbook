---
title: A central limit theorem for martingales
---

This section uses no other section of the volume. It proves a central limit theorem for sums of martingale differences, with characteristic functions. Section 8.8 applies it to the martingale that the Poisson equation gives.

::: definition def:drmc-martingale-difference (Martingale difference sequence) {lean="none: Mathlib has MeasureTheory.Martingale, but no named difference sequence; no tie yet"}
Let $(\mathcal{F}_k)_{k \ge 0}$ be a filtration (@def:mart-filtration). A sequence $(\xi_k)_{k \ge 1}$ of integrable random variables is a **martingale difference sequence** for $(\mathcal{F}_k)$ if each $\xi_k$ is $\mathcal{F}_k$-measurable and $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = 0$. If also $\mathbb{E}\xi_k^2 < \infty$, the **conditional variances** are $v_k = \mathbb{E}[\xi_k^2 \mid \mathcal{F}_{k-1}]$.
:::

This is a [[martingale-difference-sequence|martingale difference sequence]]. The partial sums $S_n = \xi_1 + \cdots + \xi_n$, with $S_0 = 0$, form a martingale (@def:mart-martingale), and every martingale with $S_0 = 0$ arises in this way. For square integrable differences, $\mathbb{E}[\xi_j \xi_k] = \mathbb{E}[\xi_j \mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}]] = 0$ for $j < k$, by part 4 of @thm:cexp-properties. So $\mathbb{E}S_n^2 = \sum_{k \le n} \mathbb{E}v_k$, as for independent terms.

::: theorem thm:drmc-martingale-clt (Martingale central limit theorem) {lean="none: not in Mathlib; Mathlib has no martingale central limit theorem"}
Let $(\xi_k)_{k \ge 1}$ be a martingale difference sequence for $(\mathcal{F}_k)$ with $\mathbb{E}\xi_k^2 < \infty$ for every $k$. Let $\sigma^2 \ge 0$, and assume

1. $\frac1n \sum_{k=1}^n v_k \to \sigma^2$ in probability;
2. for every $\varepsilon > 0$, $\frac1n \sum_{k=1}^n \mathbb{E}\bigl[ \xi_k^2 \mathbf{1}_{\{|\xi_k| > \varepsilon\sqrt n\}} \bigm| \mathcal{F}_{k-1} \bigr] \to 0$ in probability.

Then $S_n/\sqrt n \Rightarrow \mathcal{N}(0, \sigma^2)$, where $\mathcal{N}(0, 0)$ is the point mass at $0$.
:::

Condition 1 replaces the sum of variances in the Lindeberg-Feller theorem (@thm:lind-lindeberg-feller) by a sum of conditional variances, and it asks for a constant limit. Condition 2 is a conditional form of Lindeberg's condition. It holds if the means of these sums tend to $0$, by Markov's inequality. This is a form of the [[martingale-central-limit-theorem|martingale central limit theorem]]. Durrett proves a functional form for $\sigma^2 > 0$ under condition 1 and the Lindeberg condition for the means, with Skorokhod's embedding [@durrett2019, Theorem 8.2.8]. Brown proved a form with the normalization by $\mathbb{E}S_n^2$ [@brown1971b, Theorem 2], through conditional characteristic functions [@brown1971b, Theorem 1]. The proof below also uses characteristic functions, in a shorter form.

::: proof
*Plan.* (i) Fix $n$ and stop the sequence before the sum of the conditional variances passes $c = \sigma^2 + 1$; this changes $S_n$ only on an event of small probability. (ii) Then $W_k = \exp(itS_k/\sqrt n + \frac{t^2}{2n}\sum_{j \le k} v_j)$ is bounded, and $\mathbb{E}W_n \to 1$ by a Taylor bound. (iii) Since $e^{itS_n/\sqrt n} = W_n e^{-t^2 V_n/2}$ with $V_n = \frac1n \sum_{k \le n} v_k \to \sigma^2$, $\mathbb{E}e^{itS_n/\sqrt n} \to e^{-t^2\sigma^2/2}$. (iv) Lévy's continuity theorem and Slutsky's lemma finish.

*Notation.* Fix $n$ and put $X_k = \xi_k/\sqrt n$ for $1 \le k \le n$. Then $\mathbb{E}[X_k \mid \mathcal{F}_{k-1}] = 0$, and $S'_k = X_1 + \cdots + X_k$ gives $S'_n = S_n/\sqrt n$. The conditional variances are $u_k = v_k/n$, and $V_k = u_1 + \cdots + u_k$. The Lindeberg sum is $L_n(\varepsilon) = \sum_{k \le n} \mathbb{E}[X_k^2 \mathbf{1}_{\{|X_k| > \varepsilon\}} \mid \mathcal{F}_{k-1}]$, a random variable. Conditions 1 and 2 say that $V_n \to \sigma^2$ and $L_n(\varepsilon) \to 0$ in probability, for every $\varepsilon > 0$. We use this fact twice: if $Y_n \to 0$ in probability and $|Y_n| \le M$, then $\mathbb{E}|Y_n| \le \eta + M \, \mathbb{P}(|Y_n| > \eta)$ for every $\eta > 0$, so $\mathbb{E}|Y_n| \to 0$.

*Step 1: stopping.* Let $c = \sigma^2 + 1$ and $\tilde X_k = X_k \mathbf{1}_{\{V_k \le c\}}$. The variable $V_k$ is $\mathcal{F}_{k-1}$-measurable, since each $u_j$ with $j \le k$ is. By part 4 of @thm:cexp-properties, $\mathbb{E}[\tilde X_k \mid \mathcal{F}_{k-1}] = 0$ and $\mathbb{E}[\tilde X_k^2 \mid \mathcal{F}_{k-1}] = u_k \mathbf{1}_{\{V_k \le c\}}$. Since $V_k$ increases in $k$, the indices with $V_k \le c$ form an initial segment, so $\tilde V_n = \sum_{k \le n} u_k \mathbf{1}_{\{V_k \le c\}} \le c$. Let $\tilde S_n = \tilde X_1 + \cdots + \tilde X_n$. On the event $\{V_n \le c\}$, $\tilde X_k = X_k$ for all $k \le n$, so $\tilde S_n = S'_n$ and $\tilde V_n = V_n$ there. This event has a probability that tends to $1$, since $V_n \to \sigma^2 < c$ in probability. So $\tilde V_n \to \sigma^2$ in probability, and $S'_n - \tilde S_n \to 0$ in probability. The Lindeberg sum of the $\tilde X_k$ is at most $L_n(\varepsilon)$, and at most $\tilde V_n \le c$. By @thm:wconv-slutsky it is enough to prove $\tilde S_n \Rightarrow \mathcal{N}(0, \sigma^2)$. We drop the tildes and assume $V_n \le c$ and $L_n(\varepsilon) \le c$. By the fact above, $\mathbb{E}L_n(\varepsilon) \to 0$.

*Step 2: an almost martingale.* Fix $t \in \mathbb{R}$. Let $W_0 = 1$ and $W_k = \exp(itS'_k + \frac{t^2}{2}V_k)$. Then $|W_k| = e^{t^2 V_k/2} \le e^{t^2 c/2}$. Put $a_k = t^2 u_k/2$. Since $W_{k-1}$ and $a_k$ are $\mathcal{F}_{k-1}$-measurable and bounded,
$$ \mathbb{E}[W_k - W_{k-1} \mid \mathcal{F}_{k-1}] = W_{k-1} \bigl( e^{a_k} \, \mathbb{E}[e^{itX_k} \mid \mathcal{F}_{k-1}] - 1 \bigr) . $$
Let $R_k = \mathbb{E}[e^{itX_k} - 1 - itX_k + \frac12 t^2 X_k^2 \mid \mathcal{F}_{k-1}]$. Since $\mathbb{E}[X_k \mid \mathcal{F}_{k-1}] = 0$, $\mathbb{E}[e^{itX_k} \mid \mathcal{F}_{k-1}] = 1 - a_k + R_k$, and
$$ e^{a_k} (1 - a_k + R_k) - 1 = h(a_k) + e^{a_k} R_k , \qquad h(a) = e^a (1 - a) - 1 . $$
We have $h(0) = 0$ and $h'(a) = -a e^a$, so $|h(a)| = \int_0^a s e^s \, ds \le \frac12 a^2 e^a$ for $a \ge 0$. By @prop:chf-taylor-bound with $n = 2$, $|e^{ix} - 1 - ix + x^2/2| \le \min(|x|^3/6, x^2)$. Split at $|X_k| = \varepsilon$:
$$ |R_k| \le \frac{|t|^3 \varepsilon}{6} u_k + t^2 \, \mathbb{E}\bigl[ X_k^2 \mathbf{1}_{\{|X_k| > \varepsilon\}} \bigm| \mathcal{F}_{k-1} \bigr] . $$
Since $|W_{k-1}| e^{a_k} = e^{t^2 V_k/2} \le e^{t^2 c/2}$, part 3 of @thm:cexp-properties gives
$$ |\mathbb{E}W_n - 1| \le \sum_{k=1}^n \bigl| \mathbb{E}[W_k - W_{k-1}] \bigr| \le e^{t^2 c/2} \sum_{k=1}^n \mathbb{E}\Bigl[ \frac{a_k^2}{2} + |R_k| \Bigr] . $$
Now $u_k \le \varepsilon^2 + \mathbb{E}[X_k^2 \mathbf{1}_{\{|X_k| > \varepsilon\}} \mid \mathcal{F}_{k-1}]$, so $\mathbb{E}\max_k u_k \le \varepsilon^2 + \mathbb{E}L_n(\varepsilon)$. With $\sum_k a_k^2 \le \frac{t^2}{2} \max_k u_k \cdot \frac{t^2 c}{2}$ and $\sum_k u_k \le c$,
$$ |\mathbb{E}W_n - 1| \le e^{t^2 c/2} \Bigl( \frac{t^4 c}{8} \bigl( \varepsilon^2 + \mathbb{E}L_n(\varepsilon) \bigr) + \frac{|t|^3 \varepsilon c}{6} + t^2 \, \mathbb{E}L_n(\varepsilon) \Bigr) . $$
Let $n \to \infty$ and then $\varepsilon \to 0$: $\mathbb{E}W_n \to 1$.

*Step 3: the limit.* Since $e^{itS'_n} = W_n e^{-t^2 V_n/2}$,
$$ \mathbb{E}e^{itS'_n} - e^{-t^2\sigma^2/2} = e^{-t^2\sigma^2/2} (\mathbb{E}W_n - 1) + \mathbb{E}\bigl[ e^{itS'_n} \bigl( 1 - e^{t^2 (V_n - \sigma^2)/2} \bigr) \bigr] . $$
The first term tends to $0$ by Step 2. In the second, $Y_n = |1 - e^{t^2(V_n - \sigma^2)/2}|$ is at most $1 + e^{t^2 c/2}$ and tends to $0$ in probability. By the fact above, $\mathbb{E}Y_n \to 0$.

*Step 4.* The characteristic function of $S'_n$ tends to $e^{-t^2\sigma^2/2}$ for every $t$, which is continuous at $0$ and is the characteristic function of $\mathcal{N}(0, \sigma^2)$. By @thm:chf-levy-continuity, $S'_n \Rightarrow \mathcal{N}(0, \sigma^2)$.
:::

Condition 1 cannot be dropped. If the conditional variances settle at a random limit, the sum can converge to a mixture of normal laws, with a random variance; @exr:drmc-random-variance builds such a martingale. For independent terms condition 1 holds with $v_k = \mathbb{E}\xi_k^2$, and the theorem gives a central limit theorem for independent, not identically distributed terms (@exr:drmc-independent-clt). McLeish proves a form with $\sum X_{n,k}^2 \to 1$ in probability in place of the conditional variances [@mcleish1974, Theorem 2.3].

::: check chk:drmc-martingale-clt

1. Let $\xi_k = \varepsilon_k \varepsilon_{k-1}$, where the $\varepsilon_k$ are i.i.d. with $\mathbb{P}(\varepsilon_k = \pm 1) = \frac12$ and $\mathcal{F}_k = \sigma(\varepsilon_0, \ldots, \varepsilon_k)$. Is $(\xi_k)$ a martingale difference sequence, and what is $v_k$?
2. Why must the stopping in Step 1 use $V_k$, and not $V_{k+1}$ or $S_k$?
3. Check $|h(a)| \le \frac12 a^2 e^a$ at $a = 1$.
:::
