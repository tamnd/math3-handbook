---
title: Exercises
---

::: exercise exr:drmc-ar1-quartic {level=1}
For the AR(1) chain $X' = \rho X + sZ$ with $|\rho| < 1$ and $s = \sqrt{1 - \rho^2}$, let $V(x) = 1 + x^4$. Compute $PV$, and show that @eq:drmc-drift holds with $\gamma = (1 + \rho^4)/2$ and $K = 1 + 3s^4 + 18\rho^4 s^4/(1 - \rho^4)$, the constants of @sec:drmc-chain-clt.
:::

::: exercise exr:drmc-ar1-square {level=1}
For the AR(1) chain started from $\pi = \mathcal{N}(0, 1)$, let $f(x) = x^2$. Show that $\operatorname{Cov}(X_0^2, X_k^2) = 2\rho^{2k}$, and find $\sigma^2_\infty(f)$ from @def:drmc-asymptotic-variance. Check the value against $\pi(g^2 - (Pg)^2)$ with $g(x) = (x^2 - 1)/(1 - \rho^2)$.
:::

::: exercise exr:drmc-independence-normal {level=1}
Let $\pi = \mathcal{N}(0, 1)$ and let the independence sampler propose from $q = \mathcal{N}(0, 2)$. Find $w = \pi/q$ and $M = \sup w$, and give the bound of @prop:drmc-independence-uniform. Why does the proposal $\mathcal{N}(0, 1/2)$ give no such bound?
:::

::: exercise exr:drmc-jensen {level=1}
Let $0 < \theta \le 1$. (a) Show that $(u + v)^\theta \le u^\theta + v^\theta$ for $u, v \ge 0$. (b) Show that $PV^\theta \le (PV)^\theta$, and explain how (a) and (b) give @prop:drmc-sqrt-drift. (c) For AR(1) with $V(x) = 1 + x^2$, show that $PV^{1/2}(0) < (PV(0))^{1/2}$.
:::

::: exercise exr:drmc-doeblin-case {level=2}
Let $P(x, \cdot) \ge \varepsilon\nu$ for all $x \in E$, and let $V = 1$. (a) Show that @eq:drmc-drift holds for each $\gamma \in (0, 1)$ with $K = 1 - \gamma$, and that $\rho_\beta = 2(1 + \beta) d_{TV}$. (b) Show that @thm:drmc-harris-contraction applies for every $R > 2$, and that suitable $\gamma$, $R$ and $\varepsilon_0$ make $\bar\alpha$ as close to $1 - \varepsilon$ as we like. Compare with @thm:gssc-doeblin.
:::

::: exercise exr:drmc-periodic {level=2}
Let $E = \{0, 1\}$ and $P(0, 1) = P(1, 0) = 1$. (a) Show that $E$ is not $(m, \varepsilon, \nu)$-small for any $m \ge 1$. (b) Let $V \ge 1$ satisfy @eq:drmc-drift. Show that $V \le K/(1 - \gamma)$ on $E$, so each level set $\{V \le R\}$ with $R > 2K/(1 - \gamma)$ is all of $E$. So no choice of $V$ meets the hypotheses of @thm:drmc-harris-contraction.
:::

::: exercise exr:drmc-variance-formula {level=2}
Under the hypotheses of @prop:drmc-poisson-solution with $\theta \le 1/2$, prove @eq:drmc-variance-series. Use $Pg = g - \bar f$ for the first equality. For the second one, justify the exchange of $\pi$ and the sum.
:::

::: exercise exr:drmc-two-state {level=2}
On $\{0, 1\}$ let $P(0, 1) = p$ and $P(1, 0) = q$ with $0 < p + q < 2$, and let $f = \mathbf{1}_{\{1\}}$. Show that $P\bar f = (1 - p - q)\bar f$. Solve the Poisson equation with $\pi(g) = 0$, and show that $\sigma^2_\infty(f) = \operatorname{Var}_\pi f \cdot (2 - p - q)/(p + q)$. Evaluate for $p = 0.2$ and $q = 0.3$.
:::

::: exercise exr:drmc-independent-clt {level=2}
Let $\xi_1, \xi_2, \ldots$ be independent with $\mathbb{E}\xi_k = 0$ and $\mathbb{E}\xi_k^2 < \infty$. Let $\frac1n \sum_{k \le n} \mathbb{E}\xi_k^2 \to \sigma^2$ and $\frac1n \sum_{k \le n} \mathbb{E}[\xi_k^2 \mathbf{1}\{|\xi_k| > \varepsilon\sqrt n\}] \to 0$ for each $\varepsilon > 0$. Deduce from @thm:drmc-martingale-clt that $n^{-1/2} \sum_{k \le n} \xi_k$ converges in law to $\mathcal{N}(0, \sigma^2)$. Compare with @thm:lind-lindeberg-feller.
:::

::: exercise exr:drmc-random-variance {level=2}
Let $Z$ take the values $1$ and $2$ with the probability $1/2$ each, let $\varepsilon_1, \varepsilon_2, \ldots$ be independent signs with $\mathbb{P}(\varepsilon_k = \pm 1) = 1/2$, independent of $Z$, and let $\xi_k = Z\varepsilon_k$. Show that $(\xi_k)$ is a martingale difference sequence for $\mathcal{F}_k = \sigma(Z, \varepsilon_1, \ldots, \varepsilon_k)$ and that the conditional Lindeberg condition holds. Find the limit law of $n^{-1/2} \sum_{k \le n} \xi_k$, and show that it is not normal.
:::

::: exercise exr:drmc-laplace {level=2}
Let $\pi(x) = \frac12 e^{-|x|}$, and let random walk Metropolis use the uniform step on $[-1, 1]$. Show that @eq:drmc-exp-tails holds with $a = 1$ and $x_0 = 0$. Compute $r(1/2)$ in closed form and the constant $K$ of @thm:drmc-rwm-geometric. Why does the theorem not apply to $\pi(x) \propto e^{-|x|^{1/2}}$?
:::

::: exercise exr:drmc-batch-compute {level=2 compute=true}
Show that $\Gamma = -2\sum_{k \ge 1} k\rho^k = -2\rho/(1 - \rho)^2$ for AR(1) with $f(x) = x$. Repeat the batch means table of @sec:drmc-batch-means for $\rho = 0.5$ and $\rho = 0.99$, with $n = 10^6$ and $b$ from $10$ to $10^4$. Compare the means with $\sigma^2_\infty + \Gamma/b$, and explain why $\rho = 0.99$ needs longer batches.
:::

::: exercise exr:drmc-independence-no-gap {level=3}
Let $\pi(x) = e^{-x}$ and $q(x) = 2e^{-2x}$ on $(0, \infty)$, and let $P$ be the independence sampler. The spectral gap of a $\pi$-reversible $P$ is the infimum of $\mathcal{E}(\varphi) / \operatorname{Var}_\pi \varphi$ over nonconstant $\varphi \in L^2(\pi)$, with $\mathcal{E}(\varphi) = \frac12 \iint (\varphi(x) - \varphi(y))^2 \, \pi(dx) P(x, dy)$. (a) Show that the probability of a move from $x$ is at most $1/w(x)$. (b) Let $A_t = \{w > t\}$. Show that $\mathcal{E}(\mathbf{1}_{A_t}) \le \pi(A_t)/t$. (c) Deduce that the spectral gap is $0$.
:::

::: exercise exr:drmc-harris-ar1 {level=3}
For AR(1) with $V(x) = 1 + x^2$, use the minorization of @prop:gssc-ar1-small on $C = \{V \le R\}$. (a) Show that $1 - \bar\alpha < 2\Phi(-|\rho|\sqrt{R - 1}/s)$ for the constants @eq:drmc-harris-constants. (b) Deduce that $1 - \bar\alpha < 2\Phi(-\sqrt3 |\rho|/s)$ for every admissible $R$ and $\varepsilon_0$. (c) Use $\Phi(-t) \le e^{-t^2/2}/(t\sqrt{2\pi})$ for $t > 0$ to show that $(1 - \bar\alpha)/(1 - |\rho|) \to 0$ as $|\rho| \to 1$. What does this say about the rate of @thm:drmc-harris-contraction against the exact rate $|\rho|$?
:::

::: exercise exr:drmc-cauchy {level=3}
Let random walk Metropolis have a step density $g$ with $g = 0$ off $[-b, b]$, and a target $\pi$ that is positive on $\mathbb{R}$. (a) Show that $P^n(x, \cdot)$ gives no mass to $\{|y| > |x| + nb\}$, so $d_{TV}(P^n(x, \cdot), \pi) \ge \pi(|y| > |x| + nb)$. (b) For the Cauchy law, deduce that this distance is at least of the order $1/n$, and that the chain is not geometrically ergodic. (c) Show that if the chain is geometrically ergodic for some $\pi$, then $\int e^{t|y|} \pi(dy) < \infty$ for some $t > 0$.
:::

::: exercise exr:drmc-lean-contraction {level=2 lean=true}
Let $T$ be a map of a metric space with $\operatorname{dist}(Tx, Ty) \le a \operatorname{dist}(x, y)$ for some $a \ge 0$. Show on paper that $\operatorname{dist}(T^n x, T^n y) \le a^n \operatorname{dist}(x, y)$, as in @cor:drmc-geometric. Then prove it in Lean.

```lean
example {X : Type*} [PseudoMetricSpace X] (T : X → X) (a : ℝ) (ha : 0 ≤ a)
    (hT : ∀ x y, dist (T x) (T y) ≤ a * dist x y) (n : ℕ) (x y : X) :
    dist (T^[n] x) (T^[n] y) ≤ a ^ n * dist x y := by
  sorry
```
:::

## Talk about it

- Harris's theorem gives the rate $0.94$ for an AR(1) chain whose true rate is $0.5$. Is a true but poor bound useful to a person who runs a chain?
- Batch means needs one run, and many short coupled runs can remove the bias. When would you pay for many runs?
