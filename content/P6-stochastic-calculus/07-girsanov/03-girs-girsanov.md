---
title: "Girsanov's theorem"
---

Let $L$ be a continuous local martingale with $L_0 = 0$. By @thm:itof-exponential, $\mathcal{E}(L)$ is a positive continuous local martingale and a supermartingale, so $\mathbb{E} \, \mathcal{E}(L)_t \le 1$. If $\mathbb{E} \, \mathcal{E}(L)_T = 1$ for a time $T < \infty$, then the stopped process $\mathcal{E}(L)^T$ is a martingale: a supermartingale whose mean does not fall cannot fall anywhere, since $\mathbb{E}[\mathcal{E}(L)_T \mid \mathcal{F}_t] \le \mathcal{E}(L)_t$ with equal means forces equality. So $\mathcal{E}(L)_T$ is the density of a probability, and its density process is $\mathcal{E}(L)^T$. The theorem says what this change of measure does to local martingales.

::: theorem thm:girs-girsanov (Girsanov's theorem)
Let $L$ be a continuous local martingale with $L_0 = 0$, let $T \in (0, \infty)$ with $\mathbb{E} \, \mathcal{E}(L)_T = 1$, and let $\mathbb{Q}$ be the probability on $\mathcal{F}_\infty$ with $d\mathbb{Q}/d\mathbb{P} = \mathcal{E}(L)_T$.

1. $\mathbb{Q} \sim \mathbb{P}$ on $\mathcal{F}_\infty$, and the density process of $\mathbb{Q}$ is $Z = \mathcal{E}(L)^T$.
2. For every continuous local martingale $M$ under $\mathbb{P}$, the process
$$ \widetilde M = M - \langle M, L \rangle^T $$ {#eq:girs-new-martingale}
is a continuous local martingale under $\mathbb{Q}$.
3. For continuous $\mathbb{P}$-local martingales $M$ and $N$, the covariation of $\widetilde M$ and $\widetilde N$ under $\mathbb{Q}$ is $\langle M, N \rangle$, the covariation under $\mathbb{P}$.
4. Let $X$ be a continuous $\mathbb{P}$-semimartingale, so a $\mathbb{Q}$-semimartingale by 2. If $H$ is continuous and adapted, or $H_s = f(Y_s)$ for a continuous adapted $Y$ in $\mathbb{R}^d$ and a bounded Borel $f$, then $\int H \, dX$ is the same process under $\mathbb{P}$ and under $\mathbb{Q}$, up to indistinguishability.
:::

::: proof
1. The density $\mathcal{E}(L)_T$ is positive, so $\mathbb{P} \ll \mathbb{Q}$ as well. For $t \le T$, $\mathbb{E}[\mathcal{E}(L)_T \mid \mathcal{F}_t] = \mathcal{E}(L)_t$ by the martingale property, and for $t \ge T$ the density is $\mathcal{F}_t$-measurable. Since $\mathbb{Q} \sim \mathbb{P}$ on $\mathcal{F}_\infty$, the filtration satisfies the usual conditions under $\mathbb{Q}$ too.

2. First a lemma: if $X$ is continuous and adapted with $X_0 = 0$, and $XZ$ is a $\mathbb{P}$-local martingale, then $X$ is a $\mathbb{Q}$-local martingale. Let $T_n = \inf\{t : \lvert X_t \rvert \ge n \text{ or } \lvert X_t Z_t \rvert \ge n\}$. Then $(XZ)^{T_n}$ is a bounded local martingale, hence a martingale (@prop:qvs-supermartingale). Let $s \le t$. On $\{T_n \le s\}$ the variable $X_{T_n \wedge t} = X_{T_n}$ is $\mathcal{F}_s$-measurable, so $\mathbb{E}[X_{T_n \wedge t} Z_t \mid \mathcal{F}_s] = X_{T_n} Z_s$ there. For $A \in \mathcal{F}_s$ the event $C = A \cap \{T_n > s\}$ lies in $\mathcal{F}_{T_n \wedge s} \subseteq \mathcal{F}_{T_n \wedge t}$, and optional stopping for $Z$ between $T_n \wedge t$ and $t$ gives $\mathbb{E}[X_{T_n \wedge t} Z_t \mid \mathcal{F}_{T_n \wedge t}] = (XZ)_{T_n \wedge t}$. Since $(XZ)^{T_n}$ is a martingale,
$$ \mathbb{E}[X_{T_n \wedge t} Z_t \mathbf{1}_C] = \mathbb{E}[(XZ)_{T_n \wedge t} \mathbf{1}_C] = \mathbb{E}[(XZ)_{T_n \wedge s} \mathbf{1}_C] = \mathbb{E}[X_{T_n \wedge s} Z_s \mathbf{1}_C] . $$
So $\mathbb{E}[X_{T_n \wedge t} Z_t \mid \mathcal{F}_s] = X_{T_n \wedge s} Z_s$ on $\{T_n > s\}$ as well. Thus $X^{T_n} Z$ is a $\mathbb{P}$-martingale, and $X^{T_n}$ is a bounded $\mathbb{Q}$-martingale by the criterion after @prop:girs-bayes. As $T_n \to \infty$, $X$ is a $\mathbb{Q}$-local martingale.

Now let $M$ be given; subtracting $M_0$ we may take $M_0 = 0$. By @thm:itof-exponential, $Z = 1 + \int Z \, dL^T$, so $\langle \widetilde M, Z \rangle = \langle M, Z \rangle = \int Z \, d\langle M, L \rangle^T$ by @prop:itoi-stopping, since a process of finite variation adds nothing to a covariation (@thm:qvs-semimartingale-bracket). The product rule (@thm:itof-product) gives
$$ \widetilde M_t Z_t = \int_0^t \widetilde M_s \, dZ_s + \int_0^t Z_s \, dM_s - \int_0^t Z_s \, d\langle M, L \rangle^T_s + \langle \widetilde M, Z \rangle_t = \int_0^t \widetilde M_s \, dZ_s + \int_0^t Z_s \, dM_s , $$
a $\mathbb{P}$-local martingale. By the lemma, $\widetilde M$ is a $\mathbb{Q}$-local martingale.

3. Fix $t$ and partitions of $[0, t]$ with mesh tending to $0$. Under $\mathbb{P}$, $\widetilde M$ and $\widetilde N$ are semimartingales with the martingale parts $M$ and $N$, so the sums of products of their increments tend to $\langle M, N \rangle_t$ in $\mathbb{P}$-probability (@thm:qvs-semimartingale-bracket). Under $\mathbb{Q}$ they are local martingales, and the same sums tend to their $\mathbb{Q}$-covariation in $\mathbb{Q}$-probability (@prop:qvs-covariation-properties). A sequence converges in probability to $X$ exactly when each subsequence has a further subsequence that converges to $X$ almost surely, and the null sets of $\mathbb{P}$ and $\mathbb{Q}$ are the same. So the two limits agree almost surely for each $t$, and for all $t$ at once by continuity.

4. By the same argument, the left sums of @prop:itoi-riemann give the same limit under both measures when $H$ is continuous and adapted. Let $\mathcal{D}$ be the class of Borel sets $A \subseteq \mathbb{R}^d$ for which the claim holds with $f = \mathbf{1}_A$. An open set $A$ is in $\mathcal{D}$: $f_k(y) = \min(1, k \operatorname{dist}(y, A^c))$ is continuous and increases to $\mathbf{1}_A$, and @thm:itoi-dominated passes to the limit in probability under each measure. Since $\mathbf{1}_{A^c} = 1 - \mathbf{1}_A$ and increasing unions pass to the limit in the same way, $\mathcal{D}$ is a Dynkin system, and it contains all Borel sets by the π-λ theorem (@thm:salg-pi-lambda). Linear combinations and uniform limits of simple functions give every bounded Borel $f$.
:::

This is **Girsanov's theorem**. A change of measure with a continuous density process adds the drift $\langle M, L \rangle$ to each local martingale and keeps the brackets. So the bracket cannot be changed by an equivalent measure: the laws of $B$ and of $2B$ on $C[0, 1]$ are singular, since $\langle B \rangle_1 = 1$ and $\langle 2B \rangle_1 = 4$ are limits of sums along the path.

::: corollary cor:girs-brownian (A Brownian motion with drift)
Let $B$ be an $(\mathcal{F}_t)$ Brownian motion in $\mathbb{R}^d$, let $\theta$ be progressive with values in $\mathbb{R}^d$ and $\int_0^T \lvert \theta_s \rvert^2 \, ds < \infty$ almost surely, and let $L = \int \mathbf{1}_{[0, T]} \theta \cdot dB$ with $\mathbb{E} \, \mathcal{E}(L)_T = 1$. Under $\mathbb{Q} = \mathcal{E}(L)_T \cdot \mathbb{P}$ the process
$$ W_t = B_t - \int_0^{t \wedge T} \theta_s \, ds $$ {#eq:girs-new-brownian}
is an $(\mathcal{F}_t)$ Brownian motion in $\mathbb{R}^d$.
:::

::: proof
By @prop:itoi-stopping, $\langle B^i, L \rangle = \sum_j \int \mathbf{1}_{[0, T]} \theta^j \, d\langle B^i, B^j \rangle = \int \mathbf{1}_{[0, T]} \theta^i \, ds$. So $W^i = B^i - \langle B^i, L \rangle^T$ is a continuous $\mathbb{Q}$-local martingale by @thm:girs-girsanov, with $W_0 = 0$ and $\langle W^i, W^j \rangle_t = \langle B^i, B^j \rangle_t = \delta_{ij} t$ under $\mathbb{Q}$. By Lévy's characterization (@thm:bdg-levy) under $\mathbb{Q}$, $W$ is an $(\mathcal{F}_t)$ Brownian motion.
:::

So under $\mathbb{Q}$ the process $B$ solves $dB_t = \theta_t \, dt + dW_t$ on $[0, T]$: the measure $\mathbb{Q}$ gives $B$ the drift $\theta$. Read the other way, a process with a drift becomes a Brownian motion under the measure with the density $\mathcal{E}(-\int \theta \cdot dB)_T$.

::: example ex:girs-constant-drift (A constant drift)
For a constant $\theta \in \mathbb{R}$, $\mathcal{E}(\theta B)$ is a martingale (@prop:itof-exp-bm), and under $\mathbb{Q} = e^{\theta B_T - \theta^2 T/2} \cdot \mathbb{P}$ the process $B_t - \theta t$ is a Brownian motion on $[0, T]$. So for every Borel set $A$ of paths on $[0, T]$,
$$ \mathbb{P}\big( (B_s + \theta s)_{s \le T} \in A \big) = \mathbb{Q}\big( (B_s)_{s \le T} \in A \big) = \mathbb{E}\big[ \mathbf{1}_A(B) \, e^{\theta B_T - \theta^2 T/2} \big] , $$
which is the weight of Section 7.1 with $\theta = -\frac12$. For $A = \{x : x(T) \le c\}$ this is the change of the normal density computed there.
:::

::: check chk:girs-girsanov
1. Under $\mathbb{Q} = \mathcal{E}(\theta B)_T \cdot \mathbb{P}$, what is the $\mathbb{Q}$-local martingale part of $B^2$ on $[0, T]$?
2. Let $M = \int H \, dB$. Which process of finite variation must be subtracted from $M$ to get a $\mathbb{Q}$-local martingale?
:::
