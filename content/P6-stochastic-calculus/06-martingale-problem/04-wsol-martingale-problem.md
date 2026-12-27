---
title: "The martingale problem"
---

Let $(X, B)$ be a weak solution and put $a = \sigma \sigma^{\mathsf T}$, a symmetric $d \times d$ matrix with $a \ge 0$. Then $\langle X^i, X^j \rangle_t = \int_0^t a_{ij}(X_s) \, ds$, and Itô's formula turns $f(X_t)$ into a stochastic integral plus the integral of
$$ \mathcal{L} f(x) = \sum_{i=1}^d b_i(x) \, \partial_i f(x) + \frac12 \sum_{i, j = 1}^d a_{ij}(x) \, \partial_{ij} f(x) . $$ {#eq:wsol-generator}
For $f \in C_c^\infty$ the stochastic integral is a martingale, and it is the only part that involves $B$. What remains is a statement that involves only the law of $X$.

In this section $b$ and $\sigma$ are bounded on compact sets, so $\mathcal{L} f$ is bounded for $f \in C_c^\infty(\mathbb{R}^d)$. On $C^d$ with the coordinate process $X$ put
$$ M^f_t = f(X_t) - f(X_0) - \int_0^t \mathcal{L} f(X_s) \, ds , $$ {#eq:wsol-mf}
a continuous process with $\lvert M^f_t \rvert \le 2 \sup \lvert f \rvert + t \sup \lvert \mathcal{L} f \rvert$.

::: definition def:wsol-martingale-problem (Martingale problem)
A law $\mathbb{P}$ on $(C^d, \mathcal{C})$ solves the martingale problem for $(a, b)$ from $x \in \mathbb{R}^d$ if $\mathbb{P}(X_0 = x) = 1$ and $M^f$ is a $(\mathcal{C}_t)$ martingale under $\mathbb{P}$ for every $f \in C_c^\infty(\mathbb{R}^d)$. The martingale problem is well posed if it has exactly one solution $\mathbb{P}_x$ from each $x$.
:::

This is the **martingale problem** of @eq:wsol-sde. It involves only $a$, $b$ and a law on paths. Under a solution $\mathbb{P}$ we may use the filtration $(\mathcal{C}_t)$ completed and made right-continuous: for $A \in \mathcal{C}_{s+}$ and $\varepsilon > 0$, $\mathbb{E}[(M^f_t - M^f_{s + \varepsilon}) \mathbf{1}_A] = 0$, and $\varepsilon \downarrow 0$ by bounded convergence. So $M^f$ stays a martingale, and the usual conditions hold.

::: theorem thm:wsol-equivalence (Weak solutions and the martingale problem)
Let $b$ and $\sigma$ be Borel and bounded on compact sets, $a = \sigma \sigma^{\mathsf T}$, and $x \in \mathbb{R}^d$.

1. If $(X, B)$ is a weak solution from $x$, then the law of $X$ solves the martingale problem for $(a, b)$ from $x$.
2. If $\mathbb{P}$ solves the martingale problem from $x$, then under $\mathbb{P}$ the process $M_t = X_t - x - \int_0^t b(X_s) \, ds$ is a continuous local martingale with $\langle M^i, M^j \rangle_t = \int_0^t a_{ij}(X_s) \, ds$.
3. If moreover $m = d$ and $\sigma(y)$ is invertible for each $y$, with $\sigma^{-1}$ bounded on compact sets, then each solution of the martingale problem from $x$ is the law of a weak solution from $x$.
:::

::: proof
*Part 1.* We have $X^i = x_i + \int b_i(X) \, ds + \sum_k \int \sigma_{ik}(X) \, dB^k$, so by @prop:itoi-stopping and $\langle B^k, B^l \rangle_t = \delta_{kl} t$ the covariation is $\langle X^i, X^j \rangle_t = \int_0^t a_{ij}(X_s) \, ds$. For $f \in C_c^\infty$, Itô's formula (@thm:itof-ito) gives
$$ f(X_t) - f(x) - \int_0^t \mathcal{L} f(X_s) \, ds = \sum_{i, k} \int_0^t \partial_i f(X_s) \, \sigma_{ik}(X_s) \, dB^k_s . $$
The integrands vanish outside the support of $f$, where $\sigma$ is bounded, so the right side is a martingale (@prop:qvs-h2-bracket). For $A \in \mathcal{C}_s$ the event $\{X \in A\}$ lies in $\mathcal{F}_s$, so $\mathbb{E}[(M^f_t - M^f_s)(X) \, \mathbf{1}_A(X)] = 0$. This is the martingale property of $M^f$ under the law of $X$.

*Part 2.* Fix $n > \lvert x \rvert$ and let $\tau_n = \inf\{t : \lvert X_t \rvert \ge n\}$, a stopping time (@prop:ctm-hitting-times) with $\tau_n \to \infty$. Take $f, g \in C_c^\infty$ with $f(y) = y_i$ and $g(y) = y_i y_j$ for $\lvert y \rvert \le n$. Up to $\tau_n$, $M^f = M^i$ and $M^g = X^i X^j - x_i x_j - \int (b_i X^j + b_j X^i + a_{ij})(X_s) \, ds$, and the stopped martingales are martingales (@thm:ctm-optional-stopping). So $M^i$ and $N = X^i X^j - \int (b_i X^j + b_j X^i + a_{ij})(X_s) \, ds$ are continuous local martingales. Now $X^i = x_i + M^i + \int b_i(X) \, ds$ is a continuous semimartingale, and the product rule (@thm:itof-product) gives $X^i_t X^j_t = x_i x_j + \int_0^t X^i \, dX^j + \int_0^t X^j \, dX^i + \langle M^i, M^j \rangle_t$. Subtract it from $N$:
$$ x_i x_j + \int_0^t X^i_s \, dM^j_s + \int_0^t X^j_s \, dM^i_s - N_t = \int_0^t a_{ij}(X_s) \, ds - \langle M^i, M^j \rangle_t . $$
The left side is a continuous local martingale and the right side has finite variation, both $0$ at $t = 0$. By @thm:qvs-fv-constant both vanish.

*Part 3.* The process $\sigma^{-1}(X)$ is progressive and bounded up to each $\tau_n$, so $B = \int \sigma^{-1}(X) \, dM$ is a continuous local martingale in $\mathbb{R}^d$. By part 2 and @prop:itoi-stopping,
$$ \langle B^k, B^l \rangle_t = \int_0^t \bigl( \sigma^{-1} a \, (\sigma^{-1})^{\mathsf T} \bigr)_{kl}(X_s) \, ds = \delta_{kl} \, t , $$
since $\sigma^{-1} \sigma \sigma^{\mathsf T} (\sigma^{\mathsf T})^{-1} = I$. By @thm:bdg-levy, $B$ is a Brownian motion for the filtration. By @eq:itoi-associativity, $\int \sigma(X) \, dB = \int \sigma \sigma^{-1}(X) \, dM = M$, so $X_t = x + \int_0^t b(X_s) \, ds + \int_0^t \sigma(X_s) \, dB_s$. Hence $(X, B)$ on $(C^d, \mathcal{C}, \mathbb{P})$ is a weak solution from $x$, and the law of $X$ is $\mathbb{P}$.
:::

Part 3 holds without the invertibility of $\sigma$ and for every $m$, but then $B$ must be built on a larger space. That space carries a Brownian motion independent of $X$ that fills the directions in which $\sigma$ is degenerate [@karatzasshreve1991, Section 5.4], [@ikedawatanabe1989, Chapter IV]. We use this general form only as a stated fact. With it, uniqueness in law from $x$ means that the martingale problem has at most one solution from $x$.

::: example ex:wsol-drift-mp (Brownian motion with drift)
Let $d = m = 1$, $b = \mu$ and $\sigma = 1$, so $\mathcal{L} f = \mu f' + \frac12 f''$. Let $\mathbb{P}$ solve the martingale problem from $x$. The test functions $y$ and $y^2$, cut off outside $[-n, n]$, give in part 2 that $M_t = X_t - x - \mu t$ is a continuous local martingale with $\langle M \rangle_t = t$. By @thm:bdg-levy, $M$ is a Brownian motion, so $\mathbb{P}$ is the law of $x + \mu t + W_t$ for a Brownian motion $W$. This law solves the problem by part 1, so the problem is well posed. Here $f(y) = y$ gives the drift and $f(y) = y^2$ gives the bracket.
:::

::: example ex:wsol-generator-sample (The martingale problem by simulation)
Take the Ornstein-Uhlenbeck equation $dX_t = -X_t \, dt + dB_t$ from $1$, with $\mathcal{L} f(y) = -y f'(y) + \frac12 f''(y)$. The function `Generator` of `examples/P6/weaksolutions` runs the scheme with the step $1/256$ on $[0, 1]$ and returns the left-sum version of $M^f_1$ on each path. For $20000$ paths with the seed $65$ the sample means of $M^f_1$ are $0.0100$ for $f(y) = y^2$ (standard error $0.0119$), $0.0053$ for $f(y) = y$ (standard error $0.0071$) and $-0.0070$ for $f(y) = \cos y$ (standard error $0.0047$). The functions $y$ and $y^2$ are not in $C_c^\infty$, but here $M^f$ is a martingale all the same, by @prop:qvs-h2-bracket. For $f(y) = y$ the left sums give exactly the sum of the Brownian steps, $B_1$, so that sample mean has the law $N(0, 1/20000)$. @fig:wsol-generator shows the case $f(y) = y^2$.
:::

::: figure fig:wsol-generator {fig=p6-wsol-generator width=0.95 panels=2}
(a) $30$ paths of the Ornstein-Uhlenbeck process from $1$ of @ex:wsol-generator-sample. (b) The processes $f(X_t) - \int_0^t \mathcal{L} f(X_s) \, ds$ for $f(y) = y^2$ on the same paths, and their mean over $20000$ paths (thick), which stays near $f(1) = 1$ and ends at $1.0100$.
:::

::: check chk:wsol-martingale-problem
1. Compute $\mathcal{L} f$ for geometric Brownian motion $dX_t = \mu X_t \, dt + \nu X_t \, dB_t$, with constants $\mu$ and $\nu$.
2. In part 3 of @thm:wsol-equivalence, which Brownian motion do we get for $b = 0$ and $\sigma = 1$?
:::
