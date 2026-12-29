---
title: Exercises
---

::: exercise exr:mjst-lambda-ends {level=1}
Let $a, b \in [0, 1]$. Show that $\Lambda_\rho(a, b) \to \min(a, b)$ as $\rho \to 1$ and $\Lambda_\rho(a, b) \to \max(a + b - 1, 0)$ as $\rho \to -1$.
:::

::: exercise exr:mjst-halfspace-given {level=1}
Let $H = \{ z_1 \le 0 \}$ in $\mathbb{R}^n$ and let $(G, G')$ be $\rho$-correlated. Find $\Pr[G' \in H \mid G \in H]$ for $\rho = \frac{1}{2}$ and for $\rho = -\frac{1}{2}$.
:::

::: exercise exr:mjst-quotient-half {level=1}
Compute $q(-\frac{1}{2})$ exactly from @eq:mjst-quotient, and show that it exceeds $q^*$.
:::

::: exercise exr:mjst-product {level=1}
Let $F = \frac{1}{2}(1 + x_1 x_2)$. Show that $F$ satisfies the hypothesis of @cor:mjst-low-degree for $\varepsilon = \frac{1}{100}$ but not for $\varepsilon = 10^{-4}$. Show that $\operatorname{Stab}_{0.9}[F] > \Lambda_{0.9}(\frac{1}{2}, \frac{1}{2})$. Why is this no contradiction?
:::

::: exercise exr:mjst-best-rational {level=1}
Compute the bound $\frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3}$ of @cor:mjst-condorcet to five digits. A dictator gives a rational result with probability $1$. Why is it no counterexample?
:::

::: exercise exr:mjst-triangle {level=2}
Let $\Gamma$ be a triangle. Show that $\mathrm{Opt}(\Gamma) = \frac{2}{3}$ and $\mathrm{SDP}(\Gamma) = \frac{3}{4}$. Use $\lvert v_1 + v_2 + v_3 \rvert^2 \ge 0$. Compare $\mathrm{Opt}/\mathrm{SDP}$ with $q^*$.
:::

::: exercise exr:mjst-quotient-digits {level=2 compute=true}
Write a program that finds $\theta^*$ of @lem:mjst-quotient by bisection and prints $q^*$ to six digits.
:::

::: exercise exr:mjst-complement {level=2}
Let $A \subseteq \mathbb{R}^n$ be measurable and $(G, G')$ be $\rho$-correlated. Show that $\Pr[G \notin A, G' \notin A] = 1 - 2\gamma_n(A) + \Pr[G \in A, G' \in A]$. Find the stability of the two half-lines $\lvert z \rvert \ge 0.67449$ on the line for $\rho = \frac{1}{2}$.
:::

::: exercise exr:mjst-not-boolean {level=2}
Let $0 < \mu < 1$ and $0 < \rho < 1$. Find a function $f \colon \{-1, 1\}^n \to [0, 1]$ with the mean $\mu$, all influences $0$ and $\operatorname{Stab}_\rho[f] < \Lambda_\rho(\mu, \mu)$.
:::

::: exercise exr:mjst-not-concave {level=2}
Let $u$ have continuous second derivatives on an open set $D \subseteq \mathbb{R}^2$, and let its Hessian have a negative determinant at $p \in D$. Show that $u$ is not concave on any open disc round $p$.
:::

::: exercise exr:mjst-few-coordinates {level=2}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $k \ge 1$. Show that $\sum_i \operatorname{Inf}_i^{\le k}[f] \le k \operatorname{Var}(f)$. Deduce that a Boolean $f$ has at most $k/\delta$ coordinates with $\operatorname{Inf}_i^{\le k}[f] > \delta$.
:::

::: exercise exr:mjst-signed {level=2}
Let $f \colon \{-1, 1\}^n \to [-1, 1]$ have the mean $0$ and all $\operatorname{Inf}_i[f] \le 4\varepsilon$, with $0 < \varepsilon \le e^{-e}$, and let $0 \le \rho < 1$. Show that $\operatorname{Stab}_\rho[f] \le \frac{2}{\pi} \arcsin \rho + 4 C_\rho \psi(\varepsilon)$.
:::

::: exercise exr:mjst-half-lines {level=3}
Let $n = 1$, $0 < \rho < 1$ and $0 < a, b < 1$. Show that @eq:mjst-borell is an equality for $f = 1_{(-\infty, s]}$ and $g = 1_{(-\infty, t]}$ with $\Phi(s) = a$ and $\Phi(t) = b$. Show that it is strict for $g = 1_{[-t, \infty)}$.
:::

::: exercise exr:mjst-surface-limit {level=3}
Let $0 < a < 1$. Show that $(a - \Lambda_\rho(a, a))/\sqrt{1 - \rho} \to I(a)/\sqrt{\pi}$ as $\rho \to 1$.
:::

::: exercise exr:mjst-tightness {level=4}
Let $0 < \mu < 1$, $0 \le \rho < 1$ and $u = \Phi^{-1}(\mu)$. Let $f_n(x) = 1$ if $x_1 + \dots + x_n \le u \sqrt{n}$, and $f_n(x) = 0$ otherwise.

1. Show that a binomial point probability $\binom{m}{j} 2^{-m}$ is at most $1/\sqrt{m}$, and deduce $\operatorname{Inf}_i[f_n] \le 1/\sqrt{n - 1}$ for $n \ge 2$.
2. With @thm:lind-multivariate, show $\mathbb{E}[f_n] \to \mu$ and $\operatorname{Stab}_\rho[f_n] \to \Lambda_\rho(\mu, \mu)$.

So the main term of @thm:mjst-majority-stablest cannot be lowered for any mean.
:::

::: exercise exr:mjst-lean-dictator {level=2 lean=true}
On one bit, write `true` for $-1$. A $\rho$-correlated pair $(x, y)$ of one bit has the weights $\frac{1 + \rho}{4}$ for $x = y$ and $\frac{1 - \rho}{4}$ for $x \ne y$. Prove in Lean that the dictator passes the test of @sec:mjst-max-cut with the probability $\frac{1 - \rho}{2}$.

```lean
import Mathlib

noncomputable def w (ρ : ℝ) (x y : Bool) : ℝ := if x = y then (1 + ρ) / 4 else (1 - ρ) / 4

theorem dictator_accept (ρ : ℝ) :
    ∑ x : Bool, ∑ y : Bool, (if x = y then (0 : ℝ) else w ρ x y) = (1 - ρ) / 2 := by
  sorry
```
:::

## Talk about it

- A friend says that the dictator is the best rule, since it is the most stable one. Use the table of @sec:mjst-opening to answer.
- Which step of the proof of @thm:mjst-majority-stablest would you try to improve first to lower the error term? Look at @eq:mjst-error.
- *Teach it.* Explain the proof of @thm:mjst-borell in ten minutes with @fig:mjst-flow.
