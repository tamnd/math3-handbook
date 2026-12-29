---
title: Exercises
---

::: exercise exr:vred-exp-antithetic {level=1}
Let $f(x) = 1/(1 + x)$ on $[0, 1]$, so $\theta = \ln 2$. Find $\operatorname{Var} f(U)$, $\operatorname{Cov}(f(U), f(1 - U))$ and the variance of the antithetic pair. What is the gain per value of $f$?
:::

::: exercise exr:vred-exp-beta {level=1}
For $f(x) = e^x$ and $h(x) = x$ on $[0, 1]$, show that $\beta^* = 6(3 - e)$. Find the variance of one term of $\hat{\theta}_\beta$ for $\beta = 1.5$.
:::

::: exercise exr:vred-two-strata {level=1}
Let $f(x) = x$ on $[0, 1]$, with $K$ strata of length $1/K$ and proportional allocation. Find $\operatorname{Var} \hat{\theta}_{\mathrm{str}}$ and the gain over crude sampling.
:::

::: exercise exr:vred-latin-hand {level=1}
Let $n = 4$, $d = 2$, $V_{ij} = \frac{1}{2}$ for all $i, j$, and $(\tau_1(i))_{i=1}^{4} = (2, 0, 3, 1)$, $(\tau_2(i))_{i=1}^{4} = (1, 3, 0, 2)$. Write down the four points, and check that each row and each column holds one point. Find the estimate of $\int x_1 x_2 \, dx = \frac{1}{4}$.
:::

::: exercise exr:vred-antithetic-worse {level=2}
Let $f(x) = (x - \frac{1}{2})^2$ on $[0, 1]$. Show that the antithetic pair has twice the variance of the mean of two independent values. Then find a function that is not monotone and for which the pair has the variance 0.
:::

::: exercise exr:vred-multiple-r2 {level=2}
Let $\Sigma_h$ be invertible and $\sigma^2 > 0$. Show that the largest squared correlation of $f(X)$ with $a^{\top} h(X)$ over $a \ne 0$ is $R^2$, and that $a = \beta^*$ reaches it.
:::

::: exercise exr:vred-pilot {level=2}
A pilot run, independent of the main run, gives numbers $s_k > 0$ in place of the $\sigma_k$. The main run uses $n_k = n p_k s_k/\sum_j p_j s_j$. Show that its variance is $\frac{1}{n}(\sum_k p_k s_k)(\sum_k p_k \sigma_k^2/s_k)$. If $\lvert s_k/\sigma_k - 1 \rvert \le \varepsilon < 1$ for all $k$, show that it is at most $\frac{1 + \varepsilon}{1 - \varepsilon}$ times the Neyman minimum. When does a pilot of $m$ points pay, against proportional allocation with all $n + m$ points?
:::

::: exercise exr:vred-post-stratification {level=2}
Draw $X_1, \dots, X_n$ independent with the law $\pi$, and let $N_k$ be the number of points in $A_k$. On the event that all $N_k \ge 1$, let $\tilde{\theta} = \sum_k p_k \bar{f}_k$, with $\bar{f}_k$ the mean of $f$ over the points in $A_k$. Show that given $N_1, \dots, N_K$, the estimator is unbiased with the variance $\sum_k p_k^2 \sigma_k^2/N_k$. Let $E$ be the event that all $N_j \ge 1$. Use Jensen's inequality and $\mathbb{E}[N_k 1_E] \le n p_k$ to show $\mathbb{E}[1/N_k \mid E] \ge \mathbb{P}(E)/(n p_k)$, and compare with proportional allocation.
:::

::: exercise exr:vred-max-normals {level=2}
Let $Z_1, Z_2$ be independent and standard normal, with the density $\varphi$ and the distribution function $\Phi$. Show that $\mathbb{E}[\max(Z_1, Z_2) \mid Z_1] = Z_1 \Phi(Z_1) + \varphi(Z_1)$. Show that $\operatorname{Var} \max(Z_1, Z_2) = 1 - 2\varphi(0)^2$, and find the gain of conditioning by a program.
:::

::: exercise exr:vred-crn-calls {level=2}
For the two calls of @sec:vred-conditional, show that $0 \le f - g \le 5e^{-rT}$, and deduce $\operatorname{Var}(f - g) \le 25 e^{-2rT}/4$. How many pairs with independent numbers give the error of 100 pairs with common random numbers?
:::

::: exercise exr:vred-cube-sharp {level=2}
Let $f(x) = x_1$ on $[0, 1]^d$. Show that the root mean square error of $\hat{\theta}_{\mathrm{cube}}$ is exactly $n^{-1/2 - 1/d}/\sqrt{12}$. Compare it with the bound of @thm:vred-stratified-lipschitz.
:::

::: exercise exr:vred-compute-table {level=2 compute=true}
Use `Crude`, `Antithetic`, `Latin` and `ReplicateSE` of examples/C13/varred to repeat the rows for the product in $d = 5$ of the table in @sec:vred-compare. Take $4000$ estimates and seeds of your own. Do your values agree with the table within three standard errors? Explain the formula of `ReplicateSE` for the standard error of a sample variance.
:::

::: exercise exr:vred-dependent-harris {level=3}
Give a random vector $(U_1, U_2)$ and nondecreasing $f, g$ with $\operatorname{Cov}(f(U), g(U)) < 0$. Which step of the proof of @lem:vred-monotone-correlation fails? Then show that the lemma holds if $U_2 = \phi(U_1)$ with a nondecreasing Borel $\phi$.
:::

::: exercise exr:vred-latin-product {level=3}
Let $f(x) = x_1 x_2$ and $n \ge 2$. Show that $\mathbb{E}[X_{11} X_{21}] = c_n = \frac{1}{4} - \frac{n + 1}{12 n^2}$, and that

$$ \operatorname{Var} \hat{\theta}_{\mathrm{LHS}} = \frac{7}{144 \, n} + \frac{n - 1}{n} \Big( c_n^2 - \frac{1}{16} \Big) . $$

Show that $n \operatorname{Var} \hat{\theta}_{\mathrm{LHS}}$ tends to the variance $\frac{1}{144}$ of the rest $r$ of @eq:vred-anova.
:::

::: exercise exr:vred-latin-owen-bound {level=3 source=owen1997}
Prove @thm:vred-latin-owen. Let $a = n/(n - 1)$, and let $S(s, t) = 1$ if $s$ and $t$ lie in the same interval $[m/n, (m + 1)/n)$, and $S(s, t) = 0$ otherwise.

1. Show that $(X_1, X_2)$ has the density $\prod_{j=1}^{d} a(1 - S(x_j, y_j))$ on $[0, 1)^{2d}$.
2. Let $P_j g$ be the mean of $g$ over $x_j$, and $A_j g$ the mean of $g$ over the interval of $x_j$. Show that $P_j$, $A_j$ and $Q_j = A_j - P_j$ are orthogonal projections on $L^2[0, 1]^d$ that commute for different $j$, and that $P_j Q_j = 0$.
3. Show that $\mathbb{E}[f(X_1) f(X_2)] = \langle f, \prod_j (P_j - Q_j/(n - 1)) f \rangle$.
4. Expand the product as $\sum_{B} (-1/(n - 1))^{\lvert B \rvert} \Pi_B$ with $\Pi_B = \prod_{j \in B} Q_j \prod_{j \notin B} P_j$. For $\theta = 0$, deduce $\operatorname{Cov}(f(X_1), f(X_2)) \le \sigma^2/(n - 1)^2$, and finish the proof.
:::

::: exercise exr:vred-lean-total-variance {level=2 lean=true}
Prove in Lean the step of @prop:vred-conditional: if $Y - G$ and $G$ are uncorrelated, then $\operatorname{Var} Y = \operatorname{Var}(Y - G) + \operatorname{Var} G$. For $G = \mathbb{E}[Y \mid \mathcal{G}]$ with $\mathcal{G}$ generated by a finite partition, this is the law of total variance. Use `ProbabilityTheory.variance_add` for $(Y - G) + G$.

```lean
open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {Y G : Ω → ℝ} (hY : MemLp Y 2 μ) (hG : MemLp G 2 μ) (horth : cov[Y - G, G; μ] = 0) :
    Var[Y; μ] = Var[Y - G; μ] + Var[G; μ] := by
  sorry
```
:::

## Talk about it

- Which method of this chapter would you try first on an integral you know nothing about, and why?
- A colleague reports a gain of 100 from a control variate, measured on 20 samples. What do you ask?
- Why can a method that wins in one variable lose almost all its gain in ten?
- *Teach it.* Draw @fig:vred-strata at a blackboard. Explain why the stratified sample leaves no square empty, and why this makes the error smaller.
- Project: For the call of @sec:vred-control, combine 64 strata of $u$ with the control $e^{-rT} S_T$. Measure the gain over each method used on its own.
