---
title: Harris's theorem
---

This section proves that a drift condition and a minorization on one level set of $V$ make $P$ a strict contraction for $\rho_\beta$, for a suitable $\beta > 0$. The proof is the short one of Hairer and Mattingly [@hairermattingly2011], and every constant in it is explicit.

## The contraction

::: theorem thm:drmc-harris-contraction (Harris's theorem, contraction form) {lean="none: not in Mathlib; Mathlib has no weighted distance for kernels"}
Let $P$ satisfy the geometric drift condition @eq:drmc-drift with $V$, $\gamma \in (0, 1)$ and $K > 0$. Let $R > 2K/(1 - \gamma)$, and let the level set $C = \{V \le R\}$ be $(1, \varepsilon, \nu)$-small (@def:gssc-small-set) with $0 < \varepsilon \le 1$:
$$ P(x, \cdot) \ge \varepsilon \, \nu \qquad \text{for all } x \in C . $$
Fix $\varepsilon_0 \in (0, \varepsilon)$ and put
$$ \beta = \frac{\varepsilon_0}{K} , \qquad \gamma_0 = \gamma + \frac{2K}{R} , \qquad \bar\alpha = \max\Bigl( 1 - \varepsilon + \varepsilon_0 , \ \frac{2 + \beta \gamma_0 R}{2 + \beta R} \Bigr) . $$ {#eq:drmc-harris-constants}
Then $\gamma < \gamma_0 < 1$ and $\bar\alpha < 1$, and for all $\mu_1, \mu_2 \in \mathcal{P}_V$,
$$ \rho_\beta(\mu_1 P, \mu_2 P) \le \bar\alpha \, \rho_\beta(\mu_1, \mu_2) . $$
:::

::: proof
*Plan.* (i) By @lem:drmc-lipschitz-norm it is enough to show $|P\varphi(x) - P\varphi(y)| \le \bar\alpha \, d_\beta(x, y)$ when $[\varphi]_\beta \le 1$, and we may take $\|\varphi\|_\beta \le 1$. (ii) If $V(x) + V(y) \ge R$, the drift gives the bound. (iii) If $V(x) + V(y) < R$, then $x, y \in C$, and the common part $\varepsilon \nu$ of $P(x, \cdot)$ and $P(y, \cdot)$ cancels. (iv) Duality turns the bound on functions into the bound on measures.

*Constants.* Since $R > 2K/(1 - \gamma)$, $2K/R < 1 - \gamma$, so $\gamma < \gamma_0 < 1$. Then $\frac{2 + \beta\gamma_0 R}{2 + \beta R} < 1$ and $1 - \varepsilon + \varepsilon_0 < 1$, so $\bar\alpha < 1$. The second term in $\bar\alpha$ is a weighted mean of $1$ and $\gamma_0$, so it is at least $\gamma_0$, and $\gamma < \bar\alpha$.

*Reduction.* Let $\varphi$ be measurable with $[\varphi]_\beta \le 1$. By Part 2 of @lem:drmc-lipschitz-norm there is $c$ with $\|\varphi + c\|_\beta \le 1$. Replacing $\varphi$ by $\varphi + c$ changes neither $[\varphi]_\beta$ nor the differences $P\varphi(x) - P\varphi(y)$, so let $\|\varphi\|_\beta \le 1$, that is, $|\varphi| \le 1 + \beta V$. Then $P|\varphi| \le 1 + \beta PV < \infty$ everywhere, so $P\varphi$ is a finite measurable function. Fix $x \ne y$. We show
$$ |P\varphi(x) - P\varphi(y)| \le \bar\alpha \bigl( 2 + \beta V(x) + \beta V(y) \bigr) . $$ {#eq:drmc-two-point}

*Case A: $V(x) + V(y) \ge R$.* By the drift,
$$ |P\varphi(x) - P\varphi(y)| \le P(1 + \beta V)(x) + P(1 + \beta V)(y) \le 2 + 2\beta K + \beta\gamma s , \qquad s = V(x) + V(y) . $$
The function $f(s) = (2 + 2\beta K + \beta\gamma s)/(2 + \beta s)$ has a derivative with the sign of $\beta\gamma(2 + \beta s) - \beta(2 + 2\beta K + \beta\gamma s) = -2\beta(1 - \gamma + \beta K) < 0$. So for $s \ge R$,
$$ f(s) \le f(R) = \frac{2 + \beta R (\gamma + 2K/R)}{2 + \beta R} = \frac{2 + \beta \gamma_0 R}{2 + \beta R} \le \bar\alpha , $$
and this is @eq:drmc-two-point.

*Case B: $V(x) + V(y) < R$.* Then $V(x) < R$ and $V(y) < R$, so $x, y \in C$. The measures $Q_x = P(x, \cdot) - \varepsilon\nu$ and $Q_y = P(y, \cdot) - \varepsilon\nu$ are nonnegative with the total mass $1 - \varepsilon$. Also $\nu(1 + \beta V) \le P(1 + \beta V)(x)/\varepsilon < \infty$, so $\nu(\varphi)$ exists, and the terms $\varepsilon\nu(\varphi)$ cancel:
$$ P\varphi(x) - P\varphi(y) = Q_x(\varphi) - Q_y(\varphi) . $$
Since $Q_x \le P(x, \cdot)$, we get $|Q_x(\varphi)| \le Q_x(1 + \beta V) \le (1 - \varepsilon) + \beta PV(x) \le 1 - \varepsilon + \beta\gamma V(x) + \beta K$, and the same for $y$. With $\beta K = \varepsilon_0$,
$$ |P\varphi(x) - P\varphi(y)| \le 2(1 - \varepsilon + \varepsilon_0) + \beta\gamma \bigl( V(x) + V(y) \bigr) \le \bar\alpha \bigl( 2 + \beta V(x) + \beta V(y) \bigr) , $$
by $1 - \varepsilon + \varepsilon_0 \le \bar\alpha$ and $\gamma < \bar\alpha$. For $\varepsilon = 1$ the measures $Q_x$ and $Q_y$ are $0$, and the same bound holds.

*Measures.* Let $\mu_1, \mu_2 \in \mathcal{P}_V$. By the drift, $\mu_i P(V) \le \gamma \mu_i(V) + K < \infty$, so $\mu_i P \in \mathcal{P}_V$. Let $\|\varphi\|_\beta \le 1$. Then $[\varphi]_\beta \le 1$, and the two cases give $[P\varphi]_\beta \le \bar\alpha$. Since $|P\varphi| \le 1 + \beta PV$ is $\mu_i$-integrable, Tonelli's theorem gives $(\mu_i P)(\varphi) = \mu_i(P\varphi)$. Part 3 of @lem:drmc-lipschitz-norm, applied to $\bar\alpha^{-1} P\varphi$, gives
$$ |(\mu_1 P)(\varphi) - (\mu_2 P)(\varphi)| = |\mu_1(P\varphi) - \mu_2(P\varphi)| \le \bar\alpha \, \rho_\beta(\mu_1, \mu_2) . $$
Take the supremum over $\varphi$.
:::

This is Theorem 1.3 of Hairer and Mattingly, with their $\alpha$ and $\alpha_0$ written $\varepsilon$ and $\varepsilon_0$ [@hairermattingly2011, Theorem 1.3]. Their $\bar\alpha$ has a third term $\gamma$ in the maximum, which the proof shows is never the largest. The two cases split the plane of pairs as in @fig:drmc-two-cases. Far out, the drift pulls both chains in; on $C \times C$, the two chains can meet.

::: figure fig:drmc-two-cases {fig=c13-drmc-two-cases width=0.6}
The two cases of the proof for the AR(1) chain with $V(x) = 1 + x^2$ and $R = 7$. Case A is the shaded region $V(x) + V(y) \ge 7$, outside the circle $x^2 + y^2 = 5$. Case B is the disc inside it, which lies in the square $C \times C$ with $C = [-\sqrt 6, \sqrt 6]$.
:::

## The invariant law and the rate

::: proposition prop:drmc-invariant-exists (The invariant law) {lean="none: not in Mathlib; Mathlib has ProbabilityTheory.Kernel.Invariant but no existence theorem of this kind"}
Under the hypotheses of @thm:drmc-harris-contraction, $P$ has exactly one invariant probability $\pi$, and $\pi(V) \le K/(1 - \gamma)$. Every invariant probability $\pi'$ of $P$ satisfies $\pi'(V) \le K/(1 - \gamma)$.
:::

::: proof
*Moments.* By induction, $P^n V \le \gamma P^{n-1} V + K$ gives
$$ P^n V \le \gamma^n V + K \, \frac{1 - \gamma^n}{1 - \gamma} \le \gamma^n V + \frac{K}{1 - \gamma} . $$ {#eq:drmc-iterated-drift}

*A bound for every invariant law.* Let $\pi'$ be an invariant probability and $M > 0$. Then $P^n(V \wedge M) \le \min(P^n V, M) \le \min(\gamma^n V + K/(1 - \gamma), M)$. Since $\pi' P^n = \pi'$,
$$ \pi'(V \wedge M) = \pi'\bigl( P^n (V \wedge M) \bigr) \le \pi'\Bigl( \min\bigl( \gamma^n V + \tfrac{K}{1 - \gamma}, M \bigr) \Bigr) . $$
The integrand is at most $M$ and tends to $\min(K/(1 - \gamma), M)$ pointwise as $n \to \infty$, since $V$ is finite. By dominated convergence, $\pi'(V \wedge M) \le K/(1 - \gamma)$. Let $M \to \infty$; monotone convergence gives $\pi'(V) \le K/(1 - \gamma)$.

*Uniqueness.* If $\pi$ and $\pi'$ are invariant, both lie in $\mathcal{P}_V$, and $\rho_\beta(\pi, \pi') = \rho_\beta(\pi P, \pi' P) \le \bar\alpha \rho_\beta(\pi, \pi')$. This finite number is $0$, so $\pi(\varphi) = \pi'(\varphi)$ for every bounded measurable $\varphi$, and $\pi = \pi'$.

*A Cauchy sequence.* Fix $x \in E$ and let $\mu_n = \delta_x P^n$. By @eq:drmc-iterated-drift, $\mu_n \in \mathcal{P}_V$. By @thm:drmc-harris-contraction and @eq:drmc-rho-point,
$$ \rho_\beta(\mu_{n+1}, \mu_n) = \rho_\beta(\mu_1 P^n, \mu_0 P^n) \le \bar\alpha^n \rho_\beta(\mu_1, \delta_x) \le \bar\alpha^n \bigl( 2 + \beta V(x) + \beta PV(x) \bigr) . $$
Since $2 d_{TV} = \rho_0 \le \rho_\beta$, the numbers $t_n = \sum_{k \ge n} d_{TV}(\mu_{k+1}, \mu_k)$ are finite and tend to $0$. For $m \ge n$ and $B \in \mathcal{E}$, $|\mu_m(B) - \mu_n(B)| \le t_n$.

*The limit.* So $\pi(B) = \lim_n \mu_n(B)$ exists for every $B \in \mathcal{E}$, and $|\pi(B) - \mu_n(B)| \le t_n$. As a limit of probability measures, $\pi \ge 0$, $\pi(E) = 1$ and $\pi$ is finitely additive. Let $B_1, B_2, \ldots$ be disjoint, and let $D_J = \bigcup_{j > J} B_j$. Given $\eta > 0$, choose $n$ with $t_n < \eta$, and then $J_0$ with $\mu_n(D_J) < \eta$ for $J \ge J_0$; this uses the countable additivity of $\mu_n$. Then $\pi(D_J) \le \mu_n(D_J) + t_n < 2\eta$ for $J \ge J_0$. By finite additivity, $\pi(\bigcup_j B_j) = \sum_{j \le J} \pi(B_j) + \pi(D_J)$, and $\pi(D_J) \to 0$. So $\pi$ is a probability measure, and $d_{TV}(\mu_n, \pi) \le t_n \to 0$.

*Invariance.* For probability measures $\mu$ and $\mu'$ and $B \in \mathcal{E}$, the function $\psi = P(\cdot, B)$ takes values in $[0, 1]$, and @eq:drmc-tv-functions gives $|\mu P(B) - \mu' P(B)| = |\mu(\psi) - \mu'(\psi)| \le d_{TV}(\mu, \mu')$. Hence $d_{TV}(\mu_{n+1}, \pi P) \le d_{TV}(\mu_n, \pi) \to 0$. Since also $d_{TV}(\mu_{n+1}, \pi) \to 0$, $\pi P = \pi$. The bound on $\pi(V)$ is the second step.
:::

::: corollary cor:drmc-geometric (Geometric convergence) {lean="none: not in Mathlib"}
Under the hypotheses of @thm:drmc-harris-contraction, let $\pi$ be the invariant probability. For every $\mu \in \mathcal{P}_V$ and $n \ge 0$,
$$ \rho_\beta(\mu P^n, \pi) \le \bar\alpha^n \rho_\beta(\mu, \pi) , \qquad d_{TV}\bigl( P^n(x, \cdot), \pi \bigr) \le \tfrac12 \bar\alpha^n \Bigl( 2 + \beta V(x) + \frac{\beta K}{1 - \gamma} \Bigr) . $$ {#eq:drmc-geometric}
For every measurable $\varphi$ with $\|\varphi\|_\beta < \infty$,
$$ \bigl\| P^n\varphi - \pi(\varphi) \bigr\|_\beta \le C_\pi \bar\alpha^n \, \bigl\| \varphi - \pi(\varphi) \bigr\|_\beta , \qquad C_\pi = 2 + \beta \pi(V) \le 2 + \frac{\beta K}{1 - \gamma} . $$ {#eq:drmc-geometric-functions}
In particular $P$ is geometrically ergodic, with $r = \bar\alpha$ and $M(x)$ finite for every $x$.
:::

::: proof
The first bound is @thm:drmc-harris-contraction applied $n$ times, with $\pi P = \pi$. For $\mu = \delta_x$, @eq:drmc-rho-point, $\pi(V) \le K/(1 - \gamma)$ and $2 d_{TV} \le \rho_\beta$ give the second. For the third, let $\psi = \varphi - \pi(\varphi)$ and $a = \|\psi\|_\beta$. Then $\pi(\psi) = 0$, $\pi P^n = \pi$, and $|\psi| \le a(1 + \beta V)$, so
$$ |P^n\varphi(x) - \pi(\varphi)| = \bigl| (\delta_x P^n)(\psi) - \pi(\psi) \bigr| \le a \, \rho_\beta(\delta_x P^n, \pi) \le a \, \bar\alpha^n \bigl( 2 + \beta V(x) + \beta\pi(V) \bigr) . $$
Finally $2 + \beta V + \beta\pi(V) \le (2 + \beta\pi(V))(1 + \beta V)$, since the right side is the left side plus $\beta V + \beta^2 \pi(V) V$.
:::

The proof needs the constant $C_\pi$, and this chapter does not show whether it can be dropped. The contraction holds for the seminorm $[\cdot]_\beta$, and by @lem:drmc-lipschitz-norm the seminorm is $\|\varphi + c\|_\beta$ for the best constant $c$, which is not $-\pi(\varphi)$ in general. Hairer and Mattingly state the bound with such a constant [@hairermattingly2011, Theorem 1.2].

Often only an iterate $P^m$ has a minorization on the level set, as for random walk Metropolis in Section 8.5.

::: corollary cor:drmc-m-step (Minorization of an iterate) {lean="none: not in Mathlib"}
Let $P$ satisfy the geometric drift condition with $V$, $\gamma \in (0, 1)$ and $K > 0$, let $R > 2K/(1 - \gamma)$, and let $C = \{V \le R\}$ be $(m, \varepsilon, \nu)$-small for an integer $m \ge 1$. Let $K_m = K(1 - \gamma^m)/(1 - \gamma)$, and let $\beta$ and $\bar\alpha_m$ be the constants @eq:drmc-harris-constants for $\gamma^m$, $K_m$, $R$, $\varepsilon$ and some $\varepsilon_0 \in (0, \varepsilon)$. Then $P$ has exactly one invariant probability $\pi$, $\pi(V) \le K/(1 - \gamma)$, and for $\mu \in \mathcal{P}_V$, $n \ge 0$ and $\|\varphi\|_\beta < \infty$,
$$ \begin{aligned} \rho_\beta(\mu P^n, \pi) &\le (1 + \beta K)^{m-1} \, \bar\alpha_m^{\lfloor n/m \rfloor} \rho_\beta(\mu, \pi) , \\ \bigl\| P^n\varphi - \pi(\varphi) \bigr\|_\beta &\le (1 + \beta K)^{m-1} (2 + \beta\pi(V)) \, \bar\alpha_m^{\lfloor n/m \rfloor} \bigl\| \varphi - \pi(\varphi) \bigr\|_\beta . \end{aligned} $$
:::

::: proof
By @eq:drmc-iterated-drift, $P^m V \le \gamma^m V + K_m$, and $2K_m/(1 - \gamma^m) = 2K/(1 - \gamma) < R$. So @thm:drmc-harris-contraction, @prop:drmc-invariant-exists and @cor:drmc-geometric apply to $P^m$. Let $\pi$ be the unique invariant probability of $P^m$. Then $\pi P$ is invariant for $P^m$, since $(\pi P) P^m = (\pi P^m) P = \pi P$, so $\pi P = \pi$. Every invariant probability of $P$ is invariant for $P^m$, so $\pi$ is the only one, and $\pi(V) \le K_m/(1 - \gamma^m) = K/(1 - \gamma)$.

For $\|\varphi\|_\beta \le 1$, $|P\varphi| \le 1 + \beta\gamma V + \beta K \le (1 + \beta K)(1 + \beta V)$. So $\|P\varphi\|_\beta \le 1 + \beta K$, and $\rho_\beta(\mu P, \mu' P) \le (1 + \beta K) \rho_\beta(\mu, \mu')$ for $\mu, \mu' \in \mathcal{P}_V$. Write $n = qm + j$ with $0 \le j < m$. Then
$$ \rho_\beta(\mu P^n, \pi) = \rho_\beta\bigl( (\mu P^{qm}) P^j, \pi P^j \bigr) \le (1 + \beta K)^j \, \bar\alpha_m^q \, \rho_\beta(\mu, \pi) . $$
The bound for functions follows from this as in the proof of @cor:drmc-geometric.
:::

## The AR(1) chain

For the AR(1) chain, $V(x) = 1 + x^2$, $\gamma = \rho^2$ and $K = 2(1 - \rho^2)$, so any $R > 4$ will do. The level set $C = \{V \le R\}$ is the interval $[-c, c]$ with $c = \sqrt{R - 1}$. By @prop:gssc-ar1-small it is $(1, \varepsilon, \nu)$-small with $\varepsilon = 2\Phi(-|\rho| c / s)$, where $\Phi$ is the standard normal distribution function. For each $R$ the program chooses $\varepsilon_0$ so that the two terms of $\bar\alpha$ agree. For $\rho = 0.5$ it gives these values.

| $R$ | $\varepsilon$ | $\varepsilon_0$ | $\beta$ | $\gamma_0$ | $\bar\alpha$ | $C_\pi$ |
| --- | --- | --- | --- | --- | --- | --- |
| $5$ | $0.2482$ | $0.2094$ | $0.1396$ | $0.8500$ | $0.9612$ | $2.279$ |
| $7$ | $0.1573$ | $0.0977$ | $0.0651$ | $0.6786$ | $0.9404$ | $2.130$ |
| $10$ | $0.0833$ | $0.0356$ | $0.0237$ | $0.5500$ | $0.9523$ | $2.047$ |

Here $C_\pi = 2 + 2\beta$, since $\pi = \mathcal{N}(0, 1)$ has $\pi(V) = 2$. A small $R$ keeps $\varepsilon$ large but pushes $\gamma_0$ toward $1$; a large $R$ does the opposite. Over $R \in (4, 84]$ the best value is $\bar\alpha = 0.9403$, at $R = 7.13$. The exact rate is much better. By @prop:gssc-ar1-invariant, $P^n(x, \cdot) = \mathcal{N}(\rho^n x, 1 - \rho^{2n})$, and for $x \ne 0$ its distance to $\mathcal{N}(0, 1)$ is of the order $0.5^n |x|$. The theorem trades sharpness for generality: it sees $P$ only through $\gamma$, $K$, $R$ and $\varepsilon$. @exr:drmc-harris-ar1 compares the two rates for other $\rho$.

::: check chk:drmc-harris

1. In @thm:drmc-harris-contraction, let $\gamma = 1/2$, $K = 1$, $R = 8$ and $\varepsilon = 1/2$. Compute $\gamma_0$, and $\bar\alpha$ for $\varepsilon_0 = 1/4$.
2. Where does the proof use $R > 2K/(1 - \gamma)$?
3. Why does uniqueness in @prop:drmc-invariant-exists need the bound on $\pi'(V)$ for every invariant $\pi'$?
:::
