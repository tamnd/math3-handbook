---
title: Exercises
---

::: exercise exr:svdc-running {level=1}
Let $A = \begin{pmatrix} 3 & 0 \\ 4 & 5 \end{pmatrix}$.

1. Compute $A^{\mathsf T} A$ and its eigenvalues, and show that the singular values are $3 \sqrt 5$ and $\sqrt 5$.
2. Check that $\sigma_1 \sigma_2 = \lvert \det A \rvert$ and $\sigma_1^{2} + \sigma_2^{2} = \lVert A \rVert_F^{2}$.
3. By @thm:svdc-perturbation, how large must $\lVert E \rVert_2$ be for $A + E$ to be singular?
:::

::: exercise exr:svdc-rank-diag {level=1}
Let $A = \operatorname{diag}(1, 10^{-3}, 10^{-12})$. Find $\operatorname{rank}_\tau(A)$ for $\tau = 10^{-8}$, and the nearest matrix of that rank in the 2-norm. For which $\eta$ does @eq:svdc-rank-gap guarantee the same numerical rank for every $A + E$ with $\lVert E \rVert_2 \le \eta$?
:::

::: exercise exr:svdc-tik-half {level=1}
Show that the Tikhonov factor @eq:svdc-tik-filter is $\tfrac12$ at $\sigma = \lambda$. Find the $\sigma$ where it is $0.99$ and where it is $0.01$, and compare with @fig:svdc-filter.
:::

::: exercise exr:svdc-jordan-wielandt {level=2}
Prove @prop:svdc-jordan-wielandt. Find the eigenvalues of $J(A)$ for a $3 \times 2$ matrix with singular values 2 and 1.
:::

::: exercise exr:svdc-bidiag-cost {level=2}
Count the flops of @alg:svdc-bidiagonalize. Show that step $k$ costs $4(m - k + 1)(n - k) + 4(m - k)(n - k)$ flops to leading order and that the total is $4 m n^{2} - \tfrac43 n^{3}$.
:::

::: exercise exr:svdc-distance {level=2}
Let $A$ be square and nonsingular. Show that $\sigma_n = \min \{ \lVert E \rVert_2 : A + E \text{ singular} \}$, and find an $E$ of rank one that attains it. Conclude that $\lVert A^{-1} \rVert_2^{-1}$ is the distance to the nearest singular matrix.
:::

::: exercise exr:svdc-stacked {level=2}
Show that the stacked matrix in @eq:svdc-stacked has the singular values $(\sigma_i^{2} + \lambda^{2})^{1/2}$, and find its condition number. Why is Householder QR of the stacked matrix better than a Cholesky factorization of $A^{\mathsf T} A + \lambda^{2} I$ when $\lambda$ is small?
:::

::: exercise exr:svdc-tsvd-min {level=2}
Let $x_k = \sum_{i \le k} (u_i^{\mathsf T} b / \sigma_i) v_i$ with $\sigma_k > 0$. Show that $x_k$ minimizes $\lVert A_k x - b \rVert$, and that every other minimizer is $x_k + w$ with $w \perp x_k$, so $x_k$ has the least norm.
:::

::: exercise exr:svdc-chan {level=2}
Show that QR followed by the bidiagonalization of $R$ costs $2 m n^{2} + 2 n^{3}$ flops, and that it is cheaper than @alg:svdc-bidiagonalize when $m > \tfrac53 n$. What is the saving as $m / n \to \infty$?
:::

::: exercise exr:svdc-perturbation {level=3}
Give a second proof of @thm:svdc-perturbation from Weyl's inequality @lem:weyl-singular. Then show by an example of order 2 that the same bound fails for the eigenvalues of a nonsymmetric matrix.
:::

::: exercise exr:svdc-filter {level=3}
Give a second proof of the formula for $x_\lambda$ in @thm:svdc-filter from the equations of @prop:svdc-tikhonov-stacked. Show that $x_\lambda \to x_{\mathrm{LS}}$ as $\lambda \to 0$ when $A$ has full column rank, and $x_\lambda \to A^{+} b$ in general.
:::

::: exercise exr:svdc-tls {level=3}
Under the hypothesis of @thm:svdc-tls, prove that $(A^{\mathsf T} A - \sigma_{n + 1}(C)^{2} I) x_{\mathrm{TLS}} = A^{\mathsf T} b$ and that $\lVert x_{\mathrm{TLS}} \rVert \ge \lVert x_{\mathrm{LS}} \rVert$.
:::

::: exercise exr:svdc-implicit-shift {level=3}
Prove @prop:svdc-implicit-shift. First show that $Q^{\mathsf T} T Q$ is an unreduced tridiagonal matrix. Then use the Lanczos recurrence of Chapter 10 (@eq:arn-lanczos), which determines each column from the previous two, for the two tridiagonal matrices with the same first vector.
:::

::: exercise exr:svdc-lcurve {level=3}
Let $\rho(\lambda) = \lVert A x_\lambda - b \rVert$ and $\eta(\lambda) = \lVert x_\lambda \rVert$. From @eq:svdc-lnorms show that $\rho$ increases and $\eta$ decreases as $\lambda$ grows, unless $b$ is orthogonal to the range of $A$, and that $d(\eta^{2}) / d(\rho^{2}) = -1/\lambda^{2}$.
:::

::: exercise exr:svdc-demmel-kahan {level=4 source=demmel1990}
Prove @thm:svdc-demmel-kahan. Show first that $\sigma_i(D_1 B D_2) \le \lVert D_1 \rVert_2 \lVert D_2 \rVert_2 \, \sigma_i(B)$ for diagonal $D_1$ and $D_2$. Then write the change of one entry of a bidiagonal matrix by the factor $\alpha$ as such a scaling with $\lVert D_1 \rVert_2 \lVert D_2 \rVert_2 = \max(\lvert \alpha \rvert, 1/\lvert \alpha \rvert)$.
:::

::: exercise exr:svdc-history {level=4 source=stewart1993}
Beltrami and Jordan found the SVD in 1873 and 1874 [@beltrami1873; @jordan1874]. Following Stewart's history, describe what each of them proved. Explain how the approximation theorem of Schmidt and of Eckart and Young came to be attached to the SVD.
:::

::: exercise exr:svdc-deblur {level=2 compute=true}
Use the package `examples/C3/svd` or your own program. Build $A$ = `Blur(128, 4)` and a signal of your own with a jump and a smooth part, and add noise of relative size $10^{-2}$ and then $10^{-4}$.

1. Draw the Picard plot and find where the noise takes over.
2. Find the best truncated SVD and the corner of the L-curve, and compare their errors.
3. Repeat in two dimensions: blur a picture $X$ of order 48 by $A X A^{\mathsf T}$, and undo it with the SVD of $A$.
:::

::: exercise exr:svdc-lean {level=2 lean=true}
In Lean with Mathlib, prove that for $A$ with rows $(3, 0)$ and $(4, 5)$ the matrix $A^{\mathsf T} A$ has rows $(25, 20)$ and $(20, 25)$ and determinant 225. The lemmas `Matrix.mul_fin_two` and `Matrix.det_fin_two_of` write the product and the determinant entry by entry, and `norm_num` does the rest.

```lean
import Mathlib

theorem svdc_gram :
    !![(3 : ℝ), 4; 0, 5] * !![(3 : ℝ), 0; 4, 5] = !![25, 20; 20, 25] ∧
      (!![(25 : ℝ), 20; 20, 25]).det = 225 := by
  sorry
```
:::

::: lean exr:svdc-lean
:::

## Talk about it

- The numerical rank depends on a tolerance. Who should choose it: the program, the user, or the source of the data?
- The corner of the L-curve needs no knowledge of the noise. When would you trust it, and when would you prefer an estimate of the noise level?
- Total least squares treats every column as noisy. Name a fit where this is right and one where it is wrong.
