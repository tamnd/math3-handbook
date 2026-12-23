---
title: The Kolmogorov-Chentsov theorem
---

Suppose that we know a process at the dyadic times. If its path there is uniformly continuous, it extends to a continuous path on all times. So the question is whether the steps on the dyadic grids shrink fast enough, for all grids at once. A bound on the moments of the increments decides it.

Recall from N3 that a function $f$ on a set $A \subseteq \mathbb{R}$ is Hölder continuous of order $\gamma > 0$ if there is an $L$ with $\lvert f(t) - f(s) \rvert \le L \lvert t - s \rvert^\gamma$ for all $s, t \in A$. On a bounded set a larger $\gamma$ is a stronger demand. N3 takes $\gamma \le 1$. We allow $\gamma > 1$ too, but then only the constant functions on an interval have the property.

::: theorem thm:bmc-kolmogorov-chentsov (Kolmogorov-Chentsov theorem) {lean="none: Mathlib has the moment condition IsKolmogorovProcess but not the Kolmogorov-Chentsov theorem"}
Let $(X_t)_{t \ge 0}$ be a real process. Suppose that there are $\alpha, \beta > 0$, and for each $T > 0$ a constant $C_T$, such that
$$ \mathbb{E} \lvert X_t - X_s \rvert^\alpha \le C_T \lvert t - s \rvert^{1 + \beta} \qquad \text{for all } s, t \in [0, T] . $$ {#eq:bmc-moment}
Then $X$ has a modification $\tilde X$ such that every path of $\tilde X$ is continuous, and for each $\gamma \in (0, \beta/\alpha)$ and each $T > 0$ every path is Hölder continuous of order $\gamma$ on $[0, T]$.
:::

This is the **Kolmogorov-Chentsov theorem**. The Hölder constant $L$ depends on the path, on $\gamma$ and on $T$.

The exponent has two parts. There are $2^n$ steps of the length $2^{-n}$ in $[0, 1]$, and the largest of them is controlled by the sum of all. The $1$ in $1 + \beta$ pays for this number of steps, and $\beta$ is what is left for the smoothness.

@fig:bmc-dyadic shows the idea of the proof. To compare two dyadic times $s < t$, start at the scale at which they are neighbours and go down to the finer scales. Each scale adds at most one step on each side.

::: figure fig:bmc-dyadic {fig=p4-bmc-dyadic width=1.0}
The chain between the dyadic times $s = \frac{15}{64}$ and $t = \frac{21}{64}$. Each row is one grid $D_n$ with the mesh $2^{-n}$. The two chains start at the neighbours $s_3 = \frac18$ and $t_3 = \frac14$ of $D_3$ and reach $s$ and $t$ at the level $6$. Between two rows a chain stays or moves by one step of the finer grid.
:::

::: proof
Let $D_n = \{k 2^{-n} : k = 0, 1, 2, \ldots\}$ and $D = \bigcup_n D_n$. Fix a whole number $N \ge 1$, and let
$$ M_n = \max_{0 \le k < N 2^n} \big\lvert X_{(k+1) 2^{-n}} - X_{k 2^{-n}} \big\rvert $$
be the largest step of the grid $D_n$ in $[0, N]$.

*Step 1: the steps shrink.* A maximum of nonnegative numbers is at most their sum. So by @eq:bmc-moment with $T = N$,
$$ \mathbb{E}[M_n^\alpha] \le \sum_{k < N 2^n} \mathbb{E} \big\lvert X_{(k+1) 2^{-n}} - X_{k 2^{-n}} \big\rvert^\alpha \le N 2^n \, C_N \, 2^{-n(1 + \beta)} = N C_N 2^{-n \beta} . $$ {#eq:bmc-max-step}
Let $0 < \gamma < \beta/\alpha$. By monotone convergence $\mathbb{E} \sum_n (2^{n \gamma} M_n)^\alpha \le N C_N \sum_n 2^{-n(\beta - \alpha \gamma)} < \infty$. So the sum is finite almost surely, and then
$$ K = \sup_n 2^{n \gamma} M_n < \infty \quad \text{almost surely} . $$ {#eq:bmc-steps}

*Step 2: chaining.* Let $K(\omega) < \infty$, and let $s < t$ be points of $D \cap [0, N]$ with $t - s < 1$. Choose $m \ge 0$ with $2^{-(m+1)} \le t - s < 2^{-m}$. For $n \ge m$ let $s_n$ be the largest point of $D_n$ with $s_n \le s$, and define $t_n$ in the same way. Then $s_m$ and $t_m$ are equal or neighbours in $D_m$, since $t - s < 2^{-m}$. The difference $s_{n+1} - s_n$ is $0$ or $2^{-(n+1)}$, so $\lvert X_{s_{n+1}} - X_{s_n} \rvert \le M_{n+1}$, and the same holds for $t$. Since $s, t \in D$, $s_n = s$ and $t_n = t$ for all large $n$. The triangle inequality along the chain from $s$ to $s_m$, to $t_m$ and to $t$ gives
$$ \lvert X_t - X_s \rvert \le M_m + 2 \sum_{n > m} M_n \le 2 K \sum_{n \ge m} 2^{-n \gamma} = \frac{2K}{1 - 2^{-\gamma}} \, 2^{-m \gamma} \le \frac{2^{1 + \gamma} K}{1 - 2^{-\gamma}} \, (t - s)^\gamma . $$ {#eq:bmc-chain}
In the last step $2^{-m} \le 2 (t - s)$. If $t - s \ge 1$, cut $[s, t]$ at the points $s + \frac12, s + 1, \ldots$ into at most $2N$ pieces and add the bounds of the pieces. So $X$ is Hölder continuous of order $\gamma$ on $D \cap [0, N]$.

*Step 3: the modification.* Let $\Omega_0$ be the set of all $\omega$ such that for each whole $N \ge 1$ and each rational $\gamma \in (0, \beta/\alpha)$ the quotients $\lvert X_t - X_s \rvert / \lvert t - s \rvert^\gamma$ are bounded over the pairs $s \ne t$ in $D \cap [0, N]$. These are countably many conditions on countably many variables. So $\Omega_0$ is an event, and $\mathbb{P}(\Omega_0) = 1$ by the first two steps.

For $\omega \in \Omega_0$ the path on $D \cap [0, N]$ is uniformly continuous for each $N$. So by @thm:cmpl-extension it has a unique continuous extension $t \mapsto \tilde X_t(\omega)$ to $[0, \infty)$. For $\omega \notin \Omega_0$ let $\tilde X_t(\omega) = 0$ for all $t$. The bounds on the quotients pass to the limit, and a bound for one order on $[0, N]$ gives a bound for each smaller order. So every path of $\tilde X$ has the claimed properties. Let $\tau_n(t)$ be the largest point of $D_n$ in $[0, t]$. Then $\tilde X_t = \lim_n X_{\tau_n(t)} \mathbf{1}_{\Omega_0}$, a limit of random variables, so $\tilde X_t$ is a random variable.

*Step 4: it is a modification.* Fix $t$. By Markov's inequality and @eq:bmc-moment, for $\varepsilon > 0$ and $T \ge t$,
$$ \mathbb{P}\big(\lvert X_{\tau_n(t)} - X_t \rvert > \varepsilon\big) \le \varepsilon^{-\alpha} \, C_T \, 2^{-n (1 + \beta)} \to 0 . $$
So $X_{\tau_n(t)} \to X_t$ in probability, and $X_{\tau_n(t)} \to \tilde X_t$ almost surely. Limits in probability are unique up to null sets, hence $\tilde X_t = X_t$ almost surely.
:::

The proof changes $X_t$ on a null set that depends on $t$. This is allowed, since Step 4 treats one fixed time. It also shows which values matter: $\tilde X$ depends on $X$ at the dyadic times only.

::: example ex:bmc-poisson-fails (The exponent 1 is not enough)
Let $N$ be a Poisson process of rate $1$. For $\lvert t - s \rvert \le 1$ and each $\alpha > 0$, $\mathbb{E} \lvert N_t - N_s \rvert^\alpha \le c_\alpha \lvert t - s \rvert$ with $c_\alpha = \sum_{k \ge 1} k^\alpha / k!$, since $\mathbb{P}(N_h = k) \le h^k / k! \le h / k!$ for $h \le 1$ and $k \ge 1$. For $\lvert t - s \rvert > 1$ the left side is bounded on $[0, T]$. So @eq:bmc-moment holds with $\beta = 0$, for every $\alpha$. But no modification of $N$ has continuous paths. A continuous modification would be indistinguishable from $N$ by @prop:bmc-indistinguishable, and the paths of $N$ jump. So the condition $\beta > 0$ cannot be dropped.
:::

::: remark rem:bmc-metric (Other state spaces)
The proof uses only the triangle inequality and the completeness of $\mathbb{R}$. It works word for word for processes with values in a complete separable metric space $(S, \rho)$, with $\rho(X_s, X_t)$ in place of $\lvert X_t - X_s \rvert$. Off $\Omega_0$ take a fixed point of $S$ as the value.
:::

::: check chk:bmc-chentsov
1. A process satisfies $\mathbb{E} \lvert X_t - X_s \rvert^6 \le 5 \lvert t - s \rvert^2$ on $[0, \infty)$. For which orders does the theorem give Hölder continuous paths?
2. Where does the proof use $\beta > 0$, and where $\gamma < \beta/\alpha$?
3. In @fig:bmc-dyadic, which steps does the chain use between the levels $3$ and $6$ on the side of $s$, and which on the side of $t$?
:::
