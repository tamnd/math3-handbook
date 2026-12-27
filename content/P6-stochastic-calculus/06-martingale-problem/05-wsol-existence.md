---
title: "Existence"
---

Picard's iteration needs Lipschitz coefficients. For coefficients that are only continuous we take a weaker route. The scheme of Euler and Maruyama (@def:ssde-euler-maruyama) gives processes $X^h$ for each step $h$. They need not converge on one space, but their laws on $C^d$ have limit points, by Prokhorov's theorem, and each limit point solves the martingale problem. The key is a bound on the modulus of continuity of $X^h$ that does not depend on $h$ (@fig:wsol-modulus).

::: figure fig:wsol-modulus {fig=p6-wsol-modulus width=0.95 panels=2}
The scheme for $dX_t = \sigma(X_t) \, dB_t$ from $0$ with $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$. (a) The approximations with $h = 1/4$ (dotted), $1/16$ (dashed) and $1/256$ (solid) on one Brownian path. (b) The mean over $500$ paths of the modulus $\max \{ \lvert X^h_t - X^h_s \rvert : \lvert t - s \rvert \le \delta \}$ on $[0, 1]$, for $\delta$ from $1/64$ to $1/4$. For $h = 1/4$ it rises from $0.619$ to $1.761$, and for $h = 1/256$ from $0.647$ to $1.888$.
:::

::: theorem thm:wsol-existence (Existence of weak solutions)
Let $m = d$, let $b$ and $\sigma$ be bounded and continuous, and let $a = \sigma \sigma^{\mathsf T}$ be uniformly elliptic: $\xi^{\mathsf T} a(y) \xi \ge \lambda \lvert \xi \rvert^2$ for all $y, \xi \in \mathbb{R}^d$, with a constant $\lambda > 0$. Then @eq:wsol-sde has a weak solution from each $x \in \mathbb{R}^d$.
:::

::: proof
*Step 1: moments.* Let $0 < h \le 1$, let $B$ be a Brownian motion in $\mathbb{R}^d$, and let $X^h$ be the continuous scheme of @def:ssde-euler-maruyama from $x$, with $\eta(s) = h \lfloor s/h \rfloor$. Let $K$ bound $\lvert b \rvert$ and $\lvert \sigma \rvert$. For $s < t \le T$ the drift part of $X^h_t - X^h_s$ is at most $K (t - s)$. Each component of the stochastic part is a martingale in $t$ with the bracket $\int_s^t \sum_k \sigma_{ik}(X^h_{\eta(r)})^2 \, dr \le K^2 (t - s)$, so @thm:bdg-bdg with $p = 4$ bounds its fourth moment by $C_4 K^4 (t - s)^2$. Hence
$$ \mathbb{E} \lvert X^h_t - X^h_s \rvert^4 \le C \, (t - s)^2 \qquad \text{for } 0 \le s \le t \le T , $$ {#eq:wsol-moment}
with $C$ depending on $K$, $d$ and $T$ but not on $h$.

*Step 2: tightness.* Fix $N$ and $\gamma = 1/8$. Steps 1 and 2 of the proof of @thm:bmc-kolmogorov-chentsov, with $\alpha = 4$, $\beta = 1$ and $T = N$, apply to each coordinate $Y$ of $X^h$. They give a random $K_Y$ with $\lvert Y_t - Y_s \rvert \le c \, K_Y \lvert t - s \rvert^\gamma$ for $s, t \in [0, N]$ with $\lvert t - s \rvert < 1$, first on the dyadic points and then everywhere by continuity, where $c$ depends only on $\gamma$ and $\mathbb{E} K_Y^4 \le N C \sum_n 2^{-n/2}$. By Markov's inequality the modulus of $Y$ on $[0, N]$ satisfies $\mathbb{P}(\omega_Y(\delta) \ge \varepsilon) \le c^4 \, \mathbb{E} K_Y^4 \, \delta^{1/2} / \varepsilon^4$, uniformly in $h$. Fix a sequence $h_n \to 0$ in $(0, 1]$. After the change of time $u \mapsto N u$, @thm:dnsk-tightness, applied to the sequence of the laws of $X^{h_n}$, shows that the laws of each coordinate on $[0, N]$ are tight, and so are the laws of $X^{h_n}$ on $C([0, N], \mathbb{R}^d)$, since a finite product of compact sets is compact. Given $\eta > 0$, choose compact sets $K_N$ with $\mathbb{P}(X^{h_n}|_{[0, N]} \notin K_N) \le \eta 2^{-N}$ for all $n$. The set of paths $y$ with $y|_{[0, N]} \in K_N$ for all $N$ is compact for $\rho$, by a diagonal argument, and $X^{h_n}$ lies outside it with probability at most $\eta$. So the laws $\mathbb{P}^{h_n}$ of $X^{h_n}$ are tight on $C^d$. By @thm:wconv-prokhorov a subsequence, which we again call $\mathbb{P}^{h_n}$, converges weakly to a law $\mathbb{P}$.

*Step 3: the limit solves the martingale problem.* First, $\mathbb{E}^{\mathbb{P}} \min(1, \lvert X_0 - x \rvert) = \lim_n \mathbb{E}^{\mathbb{P}^{h_n}} \min(1, \lvert X_0 - x \rvert) = 0$, so $\mathbb{P}(X_0 = x) = 1$. Fix $f \in C_c^\infty$, $s < t$, and $G(y) = g(y(s_1), \dots, y(s_k))$ with $s_i \le s$ and $g$ bounded and continuous. Since $\mathcal{L} f$ is bounded and continuous,
$$ \Phi(y) = \Bigl( f(y(t)) - f(y(s)) - \int_s^t \mathcal{L} f(y(r)) \, dr \Bigr) G(y) $$
is bounded and continuous on $C^d$, so $\mathbb{E}^{\mathbb{P}^{h_n}} \Phi \to \mathbb{E}^{\mathbb{P}} \Phi$. By Itô's formula, $f(X^h_t) - f(x) - \int_0^t \mathcal{L}^h_r \, dr$ is a martingale, where $\mathcal{L}^h_r$ is $\mathcal{L} f(X^h_r)$ with the coefficients taken at $X^h_{\eta(r)}$ in place of $X^h_r$. As $G(X^h)$ is $\mathcal{F}_s$-measurable,
$$ \mathbb{E} \, \Phi(X^h) = \mathbb{E} \Bigl[ G(X^h) \int_s^t \bigl( \mathcal{L}^h_r - \mathcal{L} f(X^h_r) \bigr) \, dr \Bigr] . $$
The integrand is bounded, and it vanishes unless $X^h_r$ lies in the support of $f$. There it is small when $\lvert X^h_{\eta(r)} - X^h_r \rvert$ is small, by the uniform continuity of $a$ and $b$ on compact sets, and $\mathbb{E} \lvert X^h_r - X^h_{\eta(r)} \rvert^4 \le C h^2$ by @eq:wsol-moment. So the integrand tends to $0$ in probability, and by bounded convergence $\mathbb{E} \, \Phi(X^h) \to 0$. Hence $\mathbb{E}^{\mathbb{P}} \Phi = 0$. The events $A \in \mathcal{C}_s$ with $\mathbb{E}^{\mathbb{P}}[(M^f_t - M^f_s) \mathbf{1}_A] = 0$ are closed under proper differences and increasing unions. They contain the sets $\{y(s_1) \in U_1, \dots, y(s_k) \in U_k\}$ with open $U_i$, since $\mathbf{1}_{U_i}$ is an increasing limit of continuous functions. These sets form a π-system that generates $\mathcal{C}_s$, so by @thm:salg-pi-lambda $M^f$ is a martingale under $\mathbb{P}$.

*Step 4: a weak solution.* For $\xi \in \mathbb{R}^d$, $\lvert \sigma^{\mathsf T} \xi \rvert^2 = \xi^{\mathsf T} a \xi \ge \lambda \lvert \xi \rvert^2$, so $\sigma(y)$ is invertible and $\lvert \sigma(y)^{-1} \rvert \le \lambda^{-1/2}$. By @thm:wsol-equivalence, part 3, $\mathbb{P}$ is the law of a weak solution from $x$.
:::

Ellipticity enters only in Step 4. Skorokhod proved that continuous coefficients with $\lvert b(y) \rvert + \lvert \sigma(y) \rvert \le K (1 + \lvert y \rvert)$ give a weak solution from each $x$, with no condition on $a$ [@skorokhod1965]. The proof is the one above, with the general form of part 3 and a cut-off for the growth [@ikedawatanabe1989, Chapter IV]. We state this theorem without proof. It applies to the equation of Cox, Ingersoll and Ross of @ex:ssde-cir, whose coefficients $\kappa(\theta - y)$ and $\sigma \sqrt{\lvert y \rvert}$ are continuous and grow at most linearly. That equation has pathwise uniqueness by @thm:ssde-yamada, so @thm:wsol-yamada-watanabe turns the weak solution into a strong one, unique in law.

::: example ex:wsol-scheme-law (The law of the scheme as the step decreases)
Let $d = m = 1$, $b = 0$, $x = 0$ and $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$. This $\sigma$ is continuous, lies in $[1, 2]$ and is not Lipschitz at $0$. @thm:wsol-existence gives a weak solution. Since $\lvert \sigma(y) - \sigma(z) \rvert \le \sqrt{\lvert y - z \rvert}$, @thm:ssde-yamada gives pathwise uniqueness, so the law $\mathbb{P}$ of the solution is unique. Every limit point of $\mathbb{P}^h$ is $\mathbb{P}$, and then, by tightness, the whole family converges to $\mathbb{P}$ as $h \to 0$. The function `EulerEnds` of `examples/P6/weaksolutions`, with the seed $62$ and $100000$ paths for each step, gives:

| $h$ | $\mathbb{E} X_1$ | $\mathbb{E} X_1^2$ | $\mathbb{P}(X_1 \le 1)$ |
| --- | --- | --- | --- |
| $1/4$ | $0.0006$ | $2.4601$ | $0.7635$ |
| $1/16$ | $0.0034$ | $2.7935$ | $0.7595$ |
| $1/64$ | $-0.0037$ | $2.8772$ | $0.7642$ |
| $1/256$ | $-0.0014$ | $2.8776$ | $0.7634$ |

The means stay near $0$, as the symmetry $\sigma(-y) = \sigma(y)$ requires. The second moment is $\mathbb{E} \int_0^1 \sigma(X_s)^2 \, ds$, between $1$ and $4$. It rises from $2.46$ to $2.88$ and then stays within one standard error, about $0.013$, of $2.88$. @fig:wsol-tightness shows that the histogram of the coarsest scheme is lower at the centre.
:::

::: figure fig:wsol-tightness {fig=p6-wsol-tightness width=0.95}
The histograms of $X^h_1$ in @ex:wsol-scheme-law over $100000$ paths, for $h = 1/4$ (dotted), $1/16$ (dashed) and $1/256$ (solid). The peak at $0$ rises as the step decreases, from about $0.31$ to $0.35$ and $0.42$; away from the centre the three histograms are close.
:::

::: check chk:wsol-existence
1. Where does Step 3 of the proof use that $b$ and $\sigma$ are continuous?
2. Why does the bound $\mathbb{E} \lvert X^h_t - X^h_s \rvert^2 \le C (t - s)$ not suffice for Step 2?
:::
