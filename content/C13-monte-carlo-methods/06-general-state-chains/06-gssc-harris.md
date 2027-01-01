---
title: Harris recurrence and the invariant law
---

A countable irreducible chain has an invariant probability when one state has a finite mean return time, and then the mean visits in one excursion give it (@thm:cmc-invariant-measure). We now prove the same with a small set in place of the state and the cycles of @sec:gssc-regeneration in place of the excursions.

::: definition def:gssc-harris-recurrent (Harris recurrence) {lean="none: Mathlib has no recurrence theory for kernels"}
A Markov kernel $P$ on $(E, \mathcal{E})$ is **Harris recurrent** if there is a σ-finite measure $\varphi \ne 0$ such that $\mathbb{P}_x(\tau_A < \infty) = 1$ for every $x \in E$ and every $A \in \mathcal{E}$ with $\varphi(A) > 0$.
:::

A Harris recurrent kernel is φ-irreducible. The condition asks for a sure visit from every point, not only from almost every point. For a countable irreducible chain with the counting measure as $\varphi$, it is recurrence, by @prop:cmc-recurrent-closed.

The hypotheses of this section and the next are:

1. (H1) the set $C \in \mathcal{E}$ carries the one-step condition @eq:gssc-one-step with $\varepsilon \in (0, 1)$ and a law $\nu$;
2. (H2) $\mathbb{P}_x(\tau_C < \infty) = 1$ for every $x \in E$;
3. (H3) $M = \sup_{x \in C} \mathbb{E}_x \tau_C^+ < \infty$, where $\tau_C^+ = \inf\{n \ge 1 : X_n \in C\}$ is the return time.

The function $x \mapsto \mathbb{E}_x \tau_C$ is measurable: $x \mapsto \mathbb{E}_x[F]$ is measurable for every bounded measurable $F$ (the remark after @thm:mkv-ionescu-tulcea), and monotone convergence over $F = \min(\tau_C, k)$ gives it for $F = \tau_C$. In the same way, by monotone convergence, the strong Markov property @thm:mkv-strong-markov holds for every measurable $F$ with values in $[0, \infty]$. The Markov property at the time $1$ gives
$$ \mathbb{E}_x \tau_C^+ = 1 + \int P(x, dz) \, \mathbb{E}_z \tau_C \quad \text{for all } x \in E . $$ {#eq:gssc-return-one-step}

::: theorem thm:gssc-invariant-from-cycles (The invariant law from the cycles) {lean="none: the split chain and the cycles are not in Mathlib"}
Assume (H1), (H2) and (H3), and let $\check{\mathbb{P}}_{\check{\nu}}$ be the split chain from $\nu$. Then $m = \check{\mathbb{E}}_{\check{\nu}}[T_1] \le 2M/\varepsilon$, the kernel $P$ is Harris recurrent, and
$$ \pi(A) = \frac{1}{m} \, \check{\mathbb{E}}_{\check{\nu}}\Bigl[ \sum_{n=0}^{T_1 - 1} \mathbf{1}_A(X_n) \Bigr] , \qquad A \in \mathcal{E} , $$ {#eq:gssc-cycle-formula}
is the unique invariant probability of $P$.
:::

By @prop:gssc-cycles-iid, the numerator of @eq:gssc-cycle-formula is the mean number of visits to $A$ in each cycle $\mathsf{C}_k$ with $k \ge 1$, and $m$ is the mean length of a cycle.

::: proof
Write $\check{\mathbb{P}}$ for $\check{\mathbb{P}}_{\check{\mu}}$, where $\mu$ is a law on $E$. In Part 2 of @thm:gssc-nummelin-split and in @eq:gssc-restart the start may be any law on $\check{E}$ for $n \ge 1$, since the proofs use only the Markov property at the time $n - 1$. We use the strong Markov property of the split chain (@thm:mkv-strong-markov) at the stopping times below.

*Step 1: the coins at the visits to $C$.* Let $\rho_0 = \tau_C$, and let $\rho_j = \inf\{n > \rho_{j-1} : X_n \in C\}$ for $j \ge 1$. Each $\rho_j$ is finite almost surely. For $j = 0$ this is (H2) and Part 1 of @thm:gssc-nummelin-split. For $j \ge 1$, the strong Markov property at $\rho_{j-1}$ and @eq:gssc-restart say that, from the time $\rho_{j-1} + 1$ on, $X$ is a chain from $Q(\check{X}_{\rho_{j-1}}, \cdot)$, which hits $C$ by (H2). Let $J = \inf\{j \ge 0 : Y_{\rho_j} = 1\}$, so that $\sigma_0 = \rho_J$. The event $\{J \ge j\} \cap \{\rho_j = n\}$ is the event $G \, \mathbf{1}_C(X_n) = 1$ for a $G$ that depends only on $\check{X}_0, \ldots, \check{X}_{n-1}$ (for $n = 0$, $G = 1$). Part 2 with $h(x, y) = \mathbf{1}_C(x) \mathbf{1}_{\{y = 0\}}$ and $\beta h = (1 - \varepsilon) \mathbf{1}_C$ gives
$$ \check{\mathbb{P}}(J \ge j, \, \rho_j = n, \, Y_n = 0) = (1 - \varepsilon) \, \check{\mathbb{P}}(J \ge j, \, \rho_j = n) . $$
We sum over $n$ and get $\check{\mathbb{P}}(J \ge j + 1) = (1 - \varepsilon) \check{\mathbb{P}}(J \ge j)$, so $\check{\mathbb{P}}(J \ge j) = (1 - \varepsilon)^j$. In particular $J$ and $\sigma_0$ are finite almost surely.

*Step 2: the mean of $\sigma_0$.* Fix $x \in C$. Under $\check{\mathbb{P}}_{(x, 0)}$, @eq:gssc-restart says that $(X_{1 + n})$ is a chain from $R(x, \cdot)$, and $R(x, \cdot) \le P(x, \cdot)/(1 - \varepsilon)$. With @eq:gssc-return-one-step, the first time $\rho^+ \ge 1$ in $C$ has the mean
$$ \check{\mathbb{E}}_{(x, 0)}[\rho^+] = 1 + \int R(x, dz) \, \mathbb{E}_z \tau_C \le 1 + \frac{\mathbb{E}_x \tau_C^+ - 1}{1 - \varepsilon} \le \frac{M}{1 - \varepsilon} . $$
On $\{J \ge j\}$ with $j \ge 1$ we have $\check{X}_{\rho_{j-1}} = (X_{\rho_{j-1}}, 0)$ with $X_{\rho_{j-1}} \in C$, and $\{J \ge j\}$ is decided at the time $\rho_{j-1}$. The strong Markov property at $\rho_{j-1}$ gives $\check{\mathbb{E}}[\rho_j - \rho_{j-1} ; J \ge j] \le M (1 - \varepsilon)^{j-1}$. Sum over $j \ge 1$:
$$ \check{\mathbb{E}}_{\check{\mu}}[\sigma_0] = \mathbb{E}_\mu \tau_C + \sum_{j \ge 1} \check{\mathbb{E}}[\rho_j - \rho_{j-1} ; J \ge j] \le \mathbb{E}_\mu \tau_C + \frac{M}{\varepsilon} . $$ {#eq:gssc-sigma-bound}
For $\mu = \nu$, the condition (H1) gives $\int P(x, dz) \, \mathbb{E}_z \tau_C \ge \varepsilon \, \mathbb{E}_\nu \tau_C$ for $x \in C$, so $\mathbb{E}_\nu \tau_C \le (M - 1)/\varepsilon$ by @eq:gssc-return-one-step. Hence $m = 1 + \check{\mathbb{E}}_{\check{\nu}}[\sigma_0] \le 2M/\varepsilon$.

*Step 3: infinitely many regenerations.* By Step 1, $\sigma_0 < \infty$ almost surely under every $\check{\mathbb{P}}_{\check{\mu}}$, in particular under $\check{\mathbb{P}}_{\check{\nu}}$. The proof of @eq:gssc-regen-markov used only that $\sigma_{k-1}$ is finite. With $F = \mathbf{1}_{\{\sigma_0 < \infty\}}$ it gives $\check{\mathbb{P}}(\sigma_k < \infty) = \check{\mathbb{P}}_{\check{\nu}}(\sigma_0 < \infty) = 1$, by induction on $k$. So @prop:gssc-cycles-iid applies under every $\check{\mathbb{P}}_{\check{\mu}}$.

*Step 4: invariance.* Let $\lambda(f) = \check{\mathbb{E}}_{\check{\nu}}\bigl[\sum_{n=0}^{\sigma_0} f(X_n)\bigr]$ for measurable $f \ge 0$; note $T_1 - 1 = \sigma_0$. This is a measure with $\lambda(E) = m < \infty$. Let $f$ be bounded and $f \ge 0$. By @eq:gssc-mixture, $Pf = \beta(Qf)$ with $Qf(\check{x}) = \int Q(\check{x}, dz) f(z)$. The event $\{\sigma_0 \ge n\}$ is decided by $\check{X}_0, \ldots, \check{X}_{n-1}$. By Part 2 and then the Markov property of the split chain, for which $\check{\mathbb{E}}[f(X_{n+1}) \mid \check{\mathcal{F}}_n] = Qf(\check{X}_n)$,
$$ \check{\mathbb{E}}_{\check{\nu}}[Pf(X_n) ; \sigma_0 \ge n] = \check{\mathbb{E}}_{\check{\nu}}[Qf(\check{X}_n) ; \sigma_0 \ge n] = \check{\mathbb{E}}_{\check{\nu}}[f(X_{n+1}) ; \sigma_0 \ge n] . $$
Sum over $n \ge 0$ with Tonelli's theorem:
$$ \lambda(Pf) = \check{\mathbb{E}}_{\check{\nu}}\Bigl[\sum_{n=1}^{T_1} f(X_n)\Bigr] = \lambda(f) + \check{\mathbb{E}}_{\check{\nu}}[f(X_{T_1})] - \check{\mathbb{E}}_{\check{\nu}}[f(X_0)] . $$
Both means are $\nu(f)$: the second since $X_0$ has the law $\nu$, and the first by @eq:gssc-regen-markov with $k = 1$ and $F = f(X_0)$. With $f = \mathbf{1}_B$ we get $\lambda P(B) = \lambda(B)$. So $\pi = \lambda/m$ is an invariant probability, and it is @eq:gssc-cycle-formula.

*Step 5: Harris recurrence.* Let $A \in \mathcal{E}$ with $\pi(A) > 0$. Then $p = \check{\mathbb{P}}_{\check{\nu}}(\mathsf{C}_0 \text{ visits } A) > 0$. Fix $x \in E$ and start the split chain from $\mu = \delta_x$. By @prop:gssc-cycles-iid the cycles $\mathsf{C}_1, \mathsf{C}_2, \ldots$ are i.i.d. and each visits $A$ with the probability $p$, so some cycle visits $A$ almost surely. By Part 1 of @thm:gssc-nummelin-split, $\mathbb{P}_x(\tau_A < \infty) = 1$. So $P$ is Harris recurrent with $\varphi = \pi$.

*Step 6: uniqueness.* Let $\pi'$ be an invariant probability. By @eq:gssc-mixture, $\int \pi'(dx) \sum_y \beta(x, y) Q((x, y), \cdot) = \pi' P = \pi'$, so $\check{\pi}'$ is invariant for $\check{P}$, and $\check{\mathbb{P}}_{\check{\pi}'}(\check{X}_n \in \cdot) = \check{\pi}'$ for all $n$. Let $a = \check{\pi}'(\alpha)$ and $B \in \check{\mathcal{E}}$. Split the event $\{\check{X}_n \in B\}$ at the last visit to $\alpha$ before the time $n$. Part 3 of @thm:gssc-nummelin-split at the time $j$ of this visit gives
$$ \check{\pi}'(B) = \check{\mathbb{P}}_{\check{\pi}'}(\check{X}_n \in B, \, \sigma_0 \ge n) + a \sum_{i=0}^{n-1} \check{\mathbb{P}}_{\check{\nu}}(\check{X}_i \in B, \, \sigma_0 \ge i) , $$
where $i = n - 1 - j$. As $n \to \infty$, the first term tends to $0$, since $\sigma_0 < \infty$ almost surely by Step 1. The sum increases to $\check{\lambda}(B) = \check{\mathbb{E}}_{\check{\nu}}\bigl[\sum_{i=0}^{\sigma_0} \mathbf{1}_B(\check{X}_i)\bigr]$. So $\check{\pi}' = a \check{\lambda}$. The total masses give $1 = a m$, and the first coordinate gives $\pi' = \lambda/m = \pi$.
:::

For a countable chain and $C = \{x\}$, the proof is the proof of @thm:cmc-invariant-measure, with a coin added at each visit to $x$. The bound $m \le 2M/\varepsilon$ is crude; the exact value is $m = 1/(\varepsilon \pi(C))$ (@exr:gssc-cycle-length).

## The cycles of the AR(1) chain

For the AR(1) chain with $\rho = 0.9$ and $C = [-1, 1]$, (H1) holds with $\varepsilon = 0.03895$ (@prop:gssc-ar1-small). We check (H2) and (H3) in @sec:gssc-ergodic. Since $\pi = \mathcal{N}(0, 1)$ and $\pi(C) = 0.682689$, the mean cycle length is $1/(\varepsilon \pi(C)) = 37.610$. The program draws $10^5$ cycles with the seed $(2026, 66)$. Their mean length is $37.463$ with the standard error $0.124$, and the longest has $471$ steps. For a function $f$, let $Z_k$ be the sum of $f(X_n)$ over the cycle $\mathsf{C}_k$. The cycle formula suggests the ratio estimate
$$ \hat{\theta} = \frac{\sum_k Z_k}{\sum_k L_k} , \qquad \widehat{\operatorname{se}} = \frac{1}{\sum_k L_k} \Bigl( \sum_k (Z_k - \hat{\theta} L_k)^2 \Bigr)^{1/2} , $$
whose standard error comes from the central limit theorem for the i.i.d. pairs $(L_k, Z_k)$. For $f(x) = x^2$ it gives $0.9971$ with the standard error $0.0022$, against $\pi(f) = 1$. For $f = \mathbf{1}_C$, with the seed $(2026, 67)$, it gives $0.6831 \pm 0.0006$, against $0.6827$. @fig:gssc-cycles shows the pairs $(L_k, Z_k)$ for $f(x) = x^2$.

::: figure fig:gssc-cycles {fig=c13-gssc-cycles width=0.85}
The lengths $L_k$ and the sums $Z_k = \sum X_n^2$ over 400 cycles of the split AR(1) chain with $C = [-1, 1]$. The pairs are i.i.d. The line through $0$ has the slope $\pi(f) = 1$: by @eq:gssc-cycle-formula, $\mathbb{E} Z_k = \pi(f) \, \mathbb{E} L_k$.
:::

::: check chk:gssc-harris

1. Where does the proof use (H3), and where only (H2)?
2. In Step 4, why may we not replace $f(X_{T_1})$ by $f(X_0)$ path by path?
3. Let $E = \{1, 2\}$ and $P(x, \{x\}) = 1$. Which hypothesis fails for $C = \{1\}$, and how many invariant laws are there?
:::
