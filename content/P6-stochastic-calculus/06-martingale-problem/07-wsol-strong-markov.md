---
title: "The strong Markov property"
---

For a strong solution the Markov property came from the flow of solutions (@thm:ssde-markov). A weak solution has no flow, but a well-posed martingale problem has a replacement: after a stopping time the path again solves the martingale problem, now from its position at that time, and there is only one such law. Write $\theta_\tau X$ for the path $t \mapsto X_{\tau + t}$ on $\{\tau < \infty\}$.

::: theorem thm:wsol-strong-markov (The strong Markov property)
Let $a$ and $b$ be bounded on compact sets, let the martingale problem for $(a, b)$ be well posed with the solutions $\mathbb{P}_x$, and let $x \mapsto \mathbb{P}_x(A)$ be Borel for each $A \in \mathcal{C}$. Let $\tau$ be a stopping time of $(\mathcal{C}_t)$ with $\mathbb{P}_x(\tau < \infty) = 1$. Then for every $A \in \mathcal{C}$,
$$ \mathbb{P}_x ( \theta_\tau X \in A \mid \mathcal{C}_\tau ) = \mathbb{P}_{X_\tau}(A) \qquad \mathbb{P}_x\text{-almost surely.} $$ {#eq:wsol-strong-markov}
:::

::: proof
Write $\mathbb{P} = \mathbb{P}_x$. *Step 1: the conditional law.* The map $\theta_\tau X$ into $C^d$ is measurable, since each $X_{\tau + t}$ is. The space $C^d$ is Polish, so by @thm:cexp-regular-exists there is a kernel $(Q_\omega)$ with $Q_\omega(A) = \mathbb{P}(\theta_\tau X \in A \mid \mathcal{C}_\tau)(\omega)$ almost surely for each $A \in \mathcal{C}$. As for every continuous adapted process, $X_\tau$ is $\mathcal{C}_\tau$-measurable, so $Q_\omega(X_0 = X_\tau(\omega)) = 1$ for almost every $\omega$.

*Step 2: one test.* Fix $f \in C_c^\infty$, $s < t$ and $B \in \mathcal{C}_s$. Since $f$ has compact support, $f$ and $\mathcal{L} f$ are bounded, so $M^f$ is bounded on bounded time sets. On the shifted path, $M^f_t(\theta_\tau X) = M^f_{\tau + t}(X) - M^f_\tau(X)$. For $r \le s$ the time $\tau + r$ is a stopping time with $\mathcal{C}_{\tau + r} \subseteq \mathcal{C}_{\tau + s}$, so $\{\theta_\tau X \in B\} \in \mathcal{C}_{\tau + s}$. Let $G \in \mathcal{C}_\tau$ and $n \in \mathbb{N}$. The set $G_n = G \cap \{\tau \le n\}$ lies in $\mathcal{C}_{\tau \wedge n}$, and on it $\tau = \tau \wedge n$. Optional stopping (@thm:ctm-optional-stopping) for the bounded times $\tau \wedge n + s \le \tau \wedge n + t$ gives
$$ \mathbb{E} \bigl[ \mathbf{1}_{G_n} \mathbf{1}_{\{\theta_\tau X \in B\}} ( M^f_{\tau + t} - M^f_{\tau + s} ) \bigr] = 0 . $$
Let $n \to \infty$ by bounded convergence. By Step 1 this says $\mathbb{E} [ \mathbf{1}_G \, \mathbb{E}^{Q_\omega} [ \mathbf{1}_B (M^f_t - M^f_s) ] ] = 0$ for every $G \in \mathcal{C}_\tau$. The inner mean is $\mathcal{C}_\tau$-measurable, so it vanishes for $\omega$ outside a null set $N(f, s, t, B)$.

*Step 3: countably many tests.* Let $s < t$ be rational, and let $B$ run through the countable π-system of the sets $\{X_{r_1} \in U_1, \dots, X_{r_k} \in U_k\}$ with rational $r_i \le s$ and boxes $U_i$ with rational corners; it generates $\mathcal{C}_s$. For each $R \in \mathbb{N}$ the functions in $C_c^\infty$ with support in the ball of radius $R$ form a separable space in the norm $\lVert f \rVert_\infty + \lVert \nabla f \rVert_\infty + \lVert \nabla^2 f \rVert_\infty$, so they have a countable dense set $D_R$. Let $N$ be the union of the null sets $N(f, s, t, B)$ over these countable choices, and fix $\omega \notin N$. If $f_k \in D_R$ tends to $f$ in this norm, then $M^{f_k} \to M^f$ boundedly on $[0, t]$, because $a$ and $b$ are bounded on the ball. So the identity of Step 2 holds under $Q_\omega$ for every $f \in C_c^\infty$ and rational $s < t$. The sets $B$ for which it holds form a λ-system, so by @thm:salg-pi-lambda it holds for all $B \in \mathcal{C}_s$. For real $s < t$ take rational $s_k \downarrow s$ and $t_k \downarrow t$; then $\mathcal{C}_s \subseteq \mathcal{C}_{s_k}$, and the paths of $M^f$ are continuous and bounded. So $M^f$ is a martingale under $Q_\omega$, and $Q_\omega$ solves the martingale problem from $X_\tau(\omega)$.

*Step 4.* By well-posedness, $Q_\omega = \mathbb{P}_{X_\tau(\omega)}$ for $\omega \notin N$. The right side of @eq:wsol-strong-markov is $\mathcal{C}_\tau$-measurable since $x \mapsto \mathbb{P}_x(A)$ is Borel. This proves @eq:wsol-strong-markov.
:::

For $\tau = s$ and $A = \{X_t \in E\}$ the theorem gives the Markov property with the transition function $P_t(x, E) = \mathbb{P}_x(X_t \in E)$. By @thm:wsol-equivalence the same holds for weak solutions of @eq:wsol-sde: if uniqueness in law holds from every point, the law of the solution after $\tau$, given the past, is the law of a solution from $X_\tau$. This holds whatever the probability space and the Brownian motion are.

The Borel condition costs nothing under the hypothesis of @thm:wsol-uniqueness. There the induction in its proof writes $\mathbb{E}_x \prod_k f_k(X_{t_k})$ as a function of $x$ built from the $u_{f_k}$, which is continuous. The sets $A$ for which $x \mapsto \mathbb{P}_x(A)$ is Borel form a λ-system, and the cylinder sets form a π-system that generates $\mathcal{C}$. In general, well-posedness by itself implies that the map is Borel [@stroockvaradhan1979, Chapter 6], [@karatzasshreve1991, Section 5.4].

@fig:wsol-markov shows the theorem for the equation $dX_t = \sigma(X_t) \, dB_t$ with $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$ of @ex:wsol-scheme-law. Here $a = \sigma^2$ is continuous, bounded and at least $1$, so the martingale problem is well posed by @thm:wsol-stroock-varadhan. The time $\tau$ at which the path first reaches $1$ is a stopping time by @prop:ctm-hitting-times. After $\tau$ the path is a solution from $1$, whatever the path was before.

::: figure fig:wsol-markov {fig=p6-wsol-markov width=0.95}
A path of the scheme with the step $1/512$ for $dX_t = \sigma(X_t) \, dB_t$, $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$, from $0$ up to the time $\tau$ at which it first reaches $1$ (thick), and six continuations from $(\tau, 1)$ with new increments (thin). By @thm:wsol-strong-markov, up to the error of the scheme, each continuation shifted by $\tau$ is a sample from $\mathbb{P}_1$.
:::

::: check chk:wsol-strong-markov
1. Where in the proof is well-posedness used, and where only existence?
2. Why does the proof take $G \cap \{\tau \le n\}$ and not $G$ itself?
:::
