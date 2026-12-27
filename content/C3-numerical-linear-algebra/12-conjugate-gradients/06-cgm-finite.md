---
title: CG in floating point
---

The derivation of @sec:cgm-derivation used the orthogonality of the residuals, and rounding destroys it. By Paige's theorem (@thm:arn-paige), the Lanczos vectors lose orthogonality as soon as a Ritz value converges. By @thm:cgm-lanczos-cg, the residuals of CG are Lanczos vectors, so CG inherits this.

## The delay

@fig:cgm-finite runs CG on a diagonal matrix of order 48 with eigenvalues of Strakoš, $\lambda_i = 0.1 + \tfrac{i - 1}{47} (100 - 0.1) \, 0.875^{48 - i}$. They crowd near 0.1 and spread out near 100. With full reorthogonalization of the residuals, which imitates exact arithmetic, the error reaches $10^{-8}$ at step 47. Without it, CG needs 90 steps. At the level $10^{-4}$ the counts are 40 and 60.

::: figure fig:cgm-finite {fig=c3-cgm-finite width=0.85}
The energy norm of the error of CG in double precision on the diagonal matrix of Strakoš of order 48, with full reorthogonalization (dashed) and without it. The steps to $10^{-8}$ are 47 and 90.
:::

CG in floating point does converge, but later. Each time a Ritz value converges to a large eigenvalue, the loss of orthogonality lets a second copy of it appear some steps later. The polynomial $p_k$ of @eq:cgm-ritz-poly then spends two zeros, or more, on one eigenvalue, and the zeros it needs elsewhere come later.

## Greenbaum's theorem

A. Greenbaum found a model that explains the delay quantitatively.

::: theorem thm:cgm-greenbaum (Greenbaum) {lean="none: a statement about rounding errors in floating point with intervals of unspecified width, and the book has no model of floating point in Lean"}
Run $k$ steps of CG in floating point on $A x = b$. There is a symmetric positive definite matrix $\hat A$, of larger order in general, whose eigenvalues lie in small intervals about the eigenvalues of $A$. There is also a right side $\hat b$ such that exact CG on $\hat A \hat x = \hat b$ produces residual norms close to the computed ones for these $k$ steps. The width of the intervals tends to 0 with the unit roundoff $u$.
:::

We do not prove it; @exr:cgm-greenbaum outlines the proof of [@greenbaum1989]. In experiments the width is a modest multiple of $u \lVert A \rVert$. Many eigenvalues of $\hat A$ near one eigenvalue of $A$ act like a tight cluster. A tight cluster acts like one eigenvalue only while the error is large compared with $C\delta$ of @prop:cgm-cluster. Here $C$ is huge, so CG places a zero near each copy, and each copy costs a step. This is the delay. The model also shows that bounds by the min-max of @eq:cgm-minmax over small intervals hold in floating point, with intervals in place of points [@meurantstrakos2006].

@fig:cgm-greenbaum looks at the eigenvalues of the Lanczos matrix $J_{120}$, built by @thm:cgm-lanczos-cg from 120 steps of CG on the matrix of Strakoš. Every eigenvalue of $A$ has at least one copy among them within $10^{-8}$. The 24 smallest have exactly one, and the number grows with $\lambda_i$ to 7 for the two largest. The 7 copies of $\lambda_{48} = 100$ lie within $5 \cdot 10^{-13}$ of it, fewer than 50 units $u \lVert A \rVert$. About ten of the 120 eigenvalues are farther than $10^{-8}$ from every $\lambda_i$; the exact number depends on the rounding of the machine.

::: figure fig:cgm-greenbaum {fig=c3-cgm-greenbaum width=0.85}
The eigenvalues of $J_{120}$ from CG on the matrix of Strakoš. (a) The number of eigenvalues within $10^{-8}$ of each $\lambda_i$: one for $i \le 24$, rising to 7 for $i = 47, 48$. (b) The 7 copies of $\lambda_{48} = 100$, as the differences $\theta - 100$ in units of $10^{-13}$.
:::

## Estimating the error during the run

The residual norm is cheap, but it is not the energy norm of the error. A short identity gives an estimate.

::: theorem thm:cgm-error-estimate (The error from the coefficients) {lean="none: the identity is about the coefficients and residuals of the CG recurrence, and the CG iteration is not modelled in Lean"}
In exact arithmetic, for $k \ge 0$ and $d \ge 1$,
$$ \lVert e_k \rVert_A^{2} - \lVert e_{k + d} \rVert_A^{2} = \sum_{j = k}^{k + d - 1} \alpha_j \lVert r_j \rVert^{2} . $$ {#eq:cgm-estimate}
:::

::: proof
From $e_j = e_{j + 1} + \alpha_j p_j$,
$$ \lVert e_j \rVert_A^{2} = \lVert e_{j + 1} \rVert_A^{2} + 2 \alpha_j p_j^{\mathsf T} A e_{j + 1} + \alpha_j^{2} p_j^{\mathsf T} A p_j . $$
Here $A e_{j + 1} = r_{j + 1}$ is orthogonal to $p_j \in \mathcal{K}_{j + 1}$, and $\alpha_j p_j^{\mathsf T} A p_j = \lVert r_j \rVert^{2}$. So $\lVert e_j \rVert_A^{2} - \lVert e_{j + 1} \rVert_A^{2} = \alpha_j \lVert r_j \rVert^{2}$. Sum over $j$.
:::

When $\lVert e_{k + d} \rVert_A$ is much smaller than $\lVert e_k \rVert_A$, the sum is a lower estimate of $\lVert e_k \rVert_A^{2}$ that becomes known $d$ steps late. Strakoš and Tichý showed that the identity holds in floating point up to small terms, because each step of the proof uses only the local orthogonality between consecutive vectors [@strakostichy2002].

::: algorithm alg:cgm-error-estimate (The error estimate with delay $d$)
1. run @alg:cgm-cg and keep $\alpha_j$ and $\lVert r_j \rVert^{2}$
2. after step $k + d$: $\nu_k \leftarrow \bigl( \sum_{j = k}^{k + d - 1} \alpha_j \lVert r_j \rVert^{2} \bigr)^{1/2}$
3. stop when $\nu_k \le \mathrm{tol} \cdot \nu_0$, and return $x_{k + d}$
:::

```go file=examples/C3/cg/cg.go region=estimate
for k := 0; k+d <= len(alpha); k++ {
    s := 0.0
    for j := k; j < k+d; j++ {
        s += alpha[j] * rr[j]
    }
    est = append(est, math.Sqrt(s))
}
```

@fig:cgm-estimate compares the estimate with $d = 4$ to the true error on the model problem with $m = 31$. The estimate never exceeds the error, and their ratio stays between 0.59 and 1 while the error is above $10^{-10}$.

::: figure fig:cgm-estimate {fig=c3-cgm-estimate width=0.85}
The energy norm of the error of CG on the model problem with $m = 31$ (solid) and its estimate @eq:cgm-estimate with $d = 4$ (dashed), both divided by $\lVert e_0 \rVert_A$. The estimate lies below the error and within the factor 0.59 of it.
:::

The usual rule stops when $\lVert r_k \rVert \le \mathrm{tol} \, \lVert b \rVert$. Since $\lVert e \rVert_A^{2} = r^{\mathsf T} A^{-1} r$ lies between $\lVert r \rVert^{2}/\lambda_n$ and $\lVert r \rVert^{2}/\lambda_1$,
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le \sqrt{\kappa} \, \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} . $$ {#eq:cgm-stop}
So the residual rule can stop too early by the factor $\sqrt{\kappa}$, or too late. C1 discussed this in @pit:itm-cg-stopping. The estimate @eq:cgm-estimate measures the quantity that CG minimizes.

::: check chk:cgm-finite
1. Why does the loss of orthogonality appear first at the large eigenvalues of the matrix of Strakoš?
2. Why is the sum in @eq:cgm-estimate a lower bound for $\lVert e_k \rVert_A^{2}$?
3. Prove the two inequalities $\lVert r \rVert^{2}/\lambda_n \le \lVert e \rVert_A^{2} \le \lVert r \rVert^{2}/\lambda_1$.
:::
