---
title: Solutions
---

## Check yourself

::: answer chk:cgm-opening
1. $\cot x \approx 1/x$ for small $x$, so $\sqrt{\kappa} \approx 2(m + 1)/\pi$. By @prop:cgm-steps the steps grow like $\sqrt{\kappa}$, so like $m$.
2. $\sqrt{414.3} = 20.35$ and $\sigma = 19.35/21.35 = 0.9063$.
3. The energy norm $\lVert x^{*} - x \rVert_A$.
:::

::: answer chk:cgm-derivation
1. $y^{\mathsf T} J_k y = \lVert V_k y \rVert_A^{2} > 0$ for $y \ne 0$. So $J_k y_k = \lVert b \rVert e_1$ has one solution and the $L D L^{\mathsf T}$ factorization exists.
2. $p_k = r_k + \beta_{k - 1} p_{k - 1}$ and $r_k \perp p_{k - 1} \in \mathcal{K}_k$, so $p_k^{\mathsf T} r_k = r_k^{\mathsf T} r_k$.
3. Two conjugate directions span the plane, and @prop:cgm-conjugate-directions gives the minimum over it.
:::

::: answer chk:cgm-polynomial
1. $p(\lambda) = 1 - \lambda q(\lambda)$.
2. The large ones: their terms carry the small weights $c_i^{2}$.
3. $\delta_1 = v_1^{\mathsf T} A v_1 = 4$, so $p_1(\lambda) = 1 - \lambda/4$, which matches $\alpha_0 = 1/4$.
:::

::: answer chk:cgm-chebyshev
1. $x_j = 5 - 4 \cos(j\pi/2)$: 1, 5, 9. With $\gamma = 5/4$, $T_2(\gamma) = 2\gamma^{2} - 1 = 17/8$ and $M = 8/17$.
2. Then 0 is not one of the $k$ zeros in $(a, b)$, so $d$ has $k + 1$ distinct zeros.
3. Both terms of @eq:cgm-cosh are positive at $\gamma$, and the first is $\sigma^{-k}$.
:::

::: answer chk:cgm-superlinear
1. The factor $1 - x/\lambda_n$ removes $\lambda_n$ and is at most 1 in size on $[a, b]$.
2. $(10 - 0.1)/0.1 = 99$.
3. A smooth start has small components along the large eigenvalues, and the small eigenvalues set $\kappa$ through $\lambda_1$.
:::

::: answer chk:cgm-finite
1. The Ritz values converge first where the eigenvalues are far apart, at the large end.
2. Each term $\alpha_j \lVert r_j \rVert^{2}$ is positive, and the sum misses only $\lVert e_{k + d} \rVert_A^{2} \ge 0$.
3. $\lVert e \rVert_A^{2} = r^{\mathsf T} A^{-1} r$, and the eigenvalues of $A^{-1}$ lie in $[1/\lambda_n, 1/\lambda_1]$.
:::

::: answer chk:cgm-normal
1. By @eq:cgm-ls-pythagoras the two differ by a constant.
2. The rate is that of $\kappa^{2} = 100$, so $\tfrac12 (10 + 1) \ln(2 \cdot 10^{6})$, rounded up to 80.
3. $B_k^{\mathsf T} B_k = V_k^{\mathsf T} A^{\mathsf T} A V_k$ is symmetric, and the product of a lower and an upper bidiagonal matrix is tridiagonal.
:::

## Exercises

::: solution exr:cgm-hand
1. $r_0 = p_0 = (1, 2)$, $A p_0 = (6, 7)$, $\alpha_0 = 5/20 = 1/4$, $x_1 = (1/4, 1/2)$, $r_1 = (-1/2, 1/4)$. Then $\beta_0 = 1/16$, $p_1 = (-7/16, 3/8)$, $A p_1 = (-11/8, 11/16)$, $\alpha_1 = 4/11$, and $x_2 = (1/11, 7/11)$. The Go test `TestTwoByTwo` checks it.
2. $(1, 2) \cdot (-11/8, 11/16) = 0$.
3. $\delta_1 = 4$, $\eta_1 = \sqrt{\beta_0}/\alpha_0 = 1$, $\delta_2 = 11/4 + 1/4 = 3$. So $J_2 = A$, with the eigenvalues $(7 \pm \sqrt{5})/2$, as termination requires.
:::

::: solution exr:cgm-sigma
$\sqrt{\kappa} = 10$ gives $9/11$. $T_1(\gamma) = \gamma = 101/99$, and $2/(9/11 + 11/9) = 198/202 = 99/101$.
:::

::: solution exr:cgm-t3
$\cos 3t = 4 \cos^{3} t - 3 \cos t$. The points $\cos(j\pi/3)$ are $1, \tfrac12, -\tfrac12, -1$ with the values $1, -1, 1, -1$. The map $x = 5.5 - 4.5 y$ sends them to 1, 3.25, 7.75 and 10.
:::

::: solution exr:cgm-gamma
Let $\gamma = \cosh t$. Step 4 of the proof gives $e^{t} = \gamma + \sqrt{\gamma^{2} - 1} = 1/\sigma$, so $T_k(\gamma) = \cosh k t = (\sigma^{-k} + \sigma^{k})/2$.
:::

::: solution exr:cgm-steps-100
$\tfrac12 \cdot 11 \cdot \ln(2 \cdot 10^{6}) = 79.8$. With $\ln(11/9) = 0.20067$, $2\sigma^{73} = 8.7 \cdot 10^{-7}$ and $2\sigma^{72} = 1.06 \cdot 10^{-6}$. The test `TestSteps` checks 80, 73 and 72.
:::

::: solution exr:cgm-outliers-m
Use $q(x) = \prod_{i} (1 - x/\lambda_i) \, p^{*}_{k - m}(x)$ over the $m$ outliers $\lambda_i$. Each factor lies in $(0, 1)$ on $[a, b]$, so the bound is $1/T_{k - m}(\gamma)$.
:::

::: solution exr:cgm-small-outlier
With $q(x) = (1 - x/\lambda_1) p^{*}_{k - 1}(x)$, $\lvert 1 - x/\lambda_1 \rvert \le (b - \lambda_1)/\lambda_1$ on $[a, b]$. The factor costs about $\ln((b - \lambda_1)/\lambda_1) / \ln(1/\sigma_{b/a})$ steps, about 11 in @fig:cgm-outliers.
:::

::: solution exr:cgm-cgnr
$A = U \Sigma V^{\mathsf T}$ gives $A^{\mathsf T} A = V \Sigma^{2} V^{\mathsf T}$. With $\sqrt{\kappa(A^{\mathsf T} A)} = \kappa(A)$, @eq:cgm-sigma gives $(\kappa - 1)/(\kappa + 1) = 1 - 2/(\kappa + 1)$.
:::

::: solution exr:cgm-conjugate
Compare $x_{j + 1} = x_j + \zeta_{j + 1} \tilde p_{j + 1}$ from the proof with $x_{j + 1} = x_j + \alpha_j p_j$. So $p_j$ is a multiple of $\tilde p_{j + 1}$, and $P_k^{\mathsf T} A P_k = D_k$ is diagonal. If $\sum c_j p_j = 0$, multiply by $p_i^{\mathsf T} A$ to get $c_i p_i^{\mathsf T} A p_i = 0$, so $c_i = 0$.
:::

::: solution exr:cgm-stop
By the third check question of @sec:cgm-finite, $\lVert e_k \rVert_A \le \lVert r_k \rVert / \sqrt{\lambda_1}$ and $\lVert e_0 \rVert_A \ge \lVert r_0 \rVert / \sqrt{\lambda_n}$. Divide. For $r = (1, 0)$, $\lVert e \rVert_A = 1$; for $r = (0, 1)$, $\lVert e \rVert_A = 1/10$.
:::

::: solution exr:cgm-minmax-unique
At each $x_j$, $(-1)^j d(x_j) \ge 0$, so $d$ has a zero in each $[x_{j - 1}, x_j]$. If $d(x_j) = 0$ at an inner $x_j$, both $p^{*}_k$ and $p$ have a local extremum there, so $d'(x_j) = 0$ and the zero is double. Counting in this way, $d$ has $k$ zeros in $[a, b]$ with multiplicity, and $d(0) = 0$ makes $k + 1$. So $d = 0$.
:::

::: solution exr:cgm-lanczos-cg
From @alg:cgm-cg, $A p_j = (r_j - r_{j + 1})/\alpha_j$ and $A r_j = A p_j - \beta_{j - 1} A p_{j - 1}$, so
$$ A r_j = -\frac{r_{j + 1}}{\alpha_j} + \Bigl( \frac{1}{\alpha_j} + \frac{\beta_{j - 1}}{\alpha_{j - 1}} \Bigr) r_j - \frac{\beta_{j - 1}}{\alpha_{j - 1}} r_{j - 1} . $$
Put $r_j = (-1)^j \rho_j v_{j + 1}$ with $\rho_j = \lVert r_j \rVert$. The coefficients of $v_{j + 2}$ and $v_j$ become $\rho_{j + 1}/(\alpha_j \rho_j) = \sqrt{\beta_j}/\alpha_j$ and $\sqrt{\beta_{j - 1}}/\alpha_{j - 1}$, both positive. This is the Lanczos recurrence from $v_1$, which is unique with positive $\eta_j$.
:::

::: solution exr:cgm-error-estimate
$e_0 = e_k + x_k$ with $x_k^{\mathsf T} A e_k = x_k^{\mathsf T} r_k = 0$, so $\lVert e_k \rVert_A^{2} = \lVert e_0 \rVert_A^{2} - \lVert x_k \rVert_A^{2}$. Here $\lVert e_0 \rVert_A^{2} = b^{\mathsf T} A^{-1} b$ and $\lVert x_k \rVert_A^{2} = y_k^{\mathsf T} J_k y_k = \lVert b \rVert^{2} e_1^{\mathsf T} J_k^{-1} e_1$, the Gauss rule of @thm:arn-gauss-quadrature for $f(\lambda) = 1/\lambda$. Also $x_k = \sum_{j < k} \alpha_j p_j$ with conjugate $p_j$, so $\lVert x_k \rVert_A^{2} = \sum_{j < k} \alpha_j^{2} p_j^{\mathsf T} A p_j = \sum_{j < k} \alpha_j \lVert r_j \rVert^{2}$. Subtract the formulas for $k$ and $k + d$.
:::

::: solution exr:cgm-lsqr-cgls
Induction as for Lanczos: $u_{j + 1}^{\mathsf T} u_j = (v_j^{\mathsf T} A^{\mathsf T} u_j - \mu_j)/\nu_{j + 1} = 0$, since $A^{\mathsf T} u_j = \mu_j v_j + \nu_j v_{j - 1}$; the older vectors drop out in the same way. Column $j$ of @eq:cgm-gkl-relation is the first recurrence. Then $B_k^{\mathsf T} B_k = V_k^{\mathsf T} A^{\mathsf T} A V_k$, and $V_k$ comes from the three-term recurrence in the proof of @thm:cgm-lsqr-cgls.
:::

::: solution exr:cgm-hestenes
Induction on @alg:cgm-cg gives $p_j = \lVert r_j \rVert^{2} \sum_{i \le j} r_i / \lVert r_i \rVert^{2}$, so $p_i^{\mathsf T} p_j > 0$ for all $i, j$. With termination, $e_k = \sum_{j \ge k} \alpha_j p_j$. Then $\lVert e_k \rVert^{2} - \lVert e_{k + 1} \rVert^{2} = \alpha_k p_k^{\mathsf T} (e_k + e_{k + 1})$, a sum of positive terms.
:::

::: solution exr:cgm-greenbaum
Write the computed recurrence as exact Lanczos with a small perturbation. Continue it past step $k$ with vectors orthogonal to the earlier ones, until it stops; the result is an exact tridiagonal $\hat J$. Paige's analysis places the eigenvalues of $\hat J$ near those of $A$. CG on $\hat J$ from $e_1$ reproduces the computed coefficients.
:::

::: solution exr:cgm-compute
`CG` with `PoissonKappa` and `ChebyshevBound` gives the curves. The steps about double with $m$, as $\sqrt{\kappa}$ does: 42, 83 and 166 for the first three grids, as in @fig:cgm-opening. The bound needs about $1.8$ times as many.
:::

::: solution exr:cgm-lean
```lean
import Mathlib

open Polynomial Polynomial.Chebyshev

example {n : ℕ} {P : ℝ[X]} {x : ℝ} (hx : 1 ≤ x) (hdeg : P.degree ≤ n)
    (hbnd : ∀ y ∈ Set.Icc (-1 : ℝ) 1, |P.eval y| ≤ 1) :
    P.eval x ≤ (T ℝ n).eval x := by
  simpa using eval_iterate_derivative_le_of_forall_abs_le_one (k := 0) hx hdeg hbnd
```
:::
