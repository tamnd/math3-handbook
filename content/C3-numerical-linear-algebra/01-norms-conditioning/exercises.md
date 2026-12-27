---
title: Exercises
---

::: exercise exr:cond-norms-by-hand {level=1}
Let $x = (2, -6, 3)$.

1. Compute $\lVert x \rVert_1$, $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$.
2. Find a dual vector of $x$ for each of the three norms, and check that $\lVert y \rVert_D = 1$ and $y^* x = \lVert x \rVert$ for each.
3. Show that each of the three dual vectors is unique for this $x$. Change one entry of $x$ so that the dual vector for the 1-norm is not unique, and one so that the dual vector for the $\infty$-norm is not unique.
:::

::: exercise exr:cond-kappa-by-hand {level=1}
Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.

1. Find $A^{-1}$, and compute $\kappa_1(A)$ and $\kappa_\infty(A)$.
2. $A$ is symmetric and positive definite. Find its eigenvalues, and show that $\kappa_2(A) = (7 + 3\sqrt5)/2 \approx 6.854$.
3. Check the order $\kappa_2(A) \le \kappa_\infty(A)$ against @eq:cond-two-norm-bound.
:::

::: exercise exr:cond-skeel-by-hand {level=1}
Let $A$ be the matrix of @exr:cond-kappa-by-hand.

1. Compute $|A^{-1}| \, |A|$ and $\operatorname{cond}(A)$, and compare with $\kappa_\infty(A)$.
2. Compute $\operatorname{cond}(A, x)$ for $x = (1, 0)$ and for $x = (1, -1)$.
3. Find the scaling $D$ of @thm:cond-bauer-scaling, and check that $\kappa_\infty(DA) = \operatorname{cond}(A)$.
:::

::: exercise exr:cond-distance-by-hand {level=1}
Let $A$ be the matrix of @exr:cond-kappa-by-hand.

1. Compute $\operatorname{dist}(A)$ in the $\infty$-norm with @thm:cond-gastinel-kahan.
2. Follow the proof of the theorem to find a singular matrix $A + \Delta A$ with $\lVert \Delta A \rVert_\infty = \operatorname{dist}(A)$. Check that its determinant is 0.
3. Compute the distance in the 2-norm, and compare it with the distance in the $\infty$-norm.
:::

::: exercise exr:cond-norm-equivalence {level=2}
1. Show that $\lVert x \rVert_2 \le \lVert x \rVert_1 \le \sqrt n \, \lVert x \rVert_2$ for $x \in F^n$, and find all $x$ for which each inequality is an equality.
2. Deduce that $\lVert A \rVert_2 / \sqrt n \le \lVert A \rVert_1 \le \sqrt n \, \lVert A \rVert_2$ for every $n \times n$ matrix $A$.
3. Show that $\kappa_1(A)$ and $\kappa_2(A)$ differ at most by the factor $n$, and so do $\kappa_2(A)$ and $\kappa_\infty(A)$. Which factor do you get for $\kappa_1(A)$ and $\kappa_\infty(A)$? So a matrix that is ill conditioned in one of these norms is ill conditioned in all of them.
:::

::: exercise exr:cond-weighted-dual {level=2}
Let $W$ be an invertible $n \times n$ matrix and $1 \le p \le \infty$, with the conjugate exponent $q$.

1. Show that $\lVert x \rVert_W = \lVert W x \rVert_p$ is a norm on $F^n$.
2. Show that its dual norm is $\lVert y \rVert_{W, D} = \lVert W^{-*} y \rVert_q$, where $W^{-*}$ is the inverse of $W^*$.
3. Find the dual norm of $\lVert x \rVert = \max(|x_1 + x_2|, |x_1 - x_2|)$ on $\mathbb R^2$. Explain the answer with a simpler formula for this norm.
:::

::: exercise exr:cond-dual-one-inf {level=2}
Prove directly from @def:cond-dual-norm, without @thm:cond-holder, that the dual of the 1-norm is the $\infty$-norm and that the dual of the $\infty$-norm is the 1-norm.

1. For the 1-norm, bound $|y^* x|$ by $\max_i |y_i| \sum_i |x_i|$, and choose $x = e_k$ for a suitable $k$.
2. For the $\infty$-norm, choose $x_i = y_i / |y_i|$ where $y_i \ne 0$.
3. Use part 1 and @lem:cond-rank-one to show that a matrix $ab^*$ has $\lVert ab^* \rVert_1 = \lVert a \rVert_1 \lVert b \rVert_\infty$.
:::

::: exercise exr:cond-frobenius {level=2}
1. Show that the Frobenius norm is not an operator norm for $n \ge 2$, since $\lVert I \rVert_F = \sqrt n$.
2. Prove that the Frobenius norm is consistent. Apply the Cauchy-Schwarz inequality to each entry of $AB$.
3. Prove the sharper bound $\lVert AB \rVert_F \le \lVert A \rVert_2 \, \lVert B \rVert_F$. Work column by column.
:::

::: exercise exr:cond-kappa-two {level=2}
Let $A$ be an invertible $n \times n$ matrix with the singular values $\sigma_1 \ge \dots \ge \sigma_n > 0$.

1. Show that $\kappa_2(A) = \sigma_1 / \sigma_n$, and that $\kappa_2(UAV) = \kappa_2(A)$ for unitary $U$ and $V$.
2. Show that $\kappa_2(A^* A) = \kappa_2(A)^2$.
3. For $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, find $\sigma_1$ and $\sigma_2$ from $\sigma_1^2 + \sigma_2^2 = \lVert A \rVert_F^2$ and $\sigma_1 \sigma_2 = |\det A|$, and compute $\kappa_2(A)$ and $\kappa_2(A^* A)$. Chapter 4 returns to this square in least squares.
:::

::: exercise exr:cond-schatten-two {level=2}
1. Show that the Schatten 2-norm is the Frobenius norm, the Schatten $\infty$-norm is the 2-norm, and the Ky Fan $\nu$-norm is the Schatten 1-norm.
2. Show that $\lVert A \rVert_{S_1}^2 = \lVert A \rVert_F^2 + 2 |\det A|$ for a $2 \times 2$ matrix $A$.
3. Compute the three Schatten norms of @exr:cond-kappa-two for $p = 1, 2, \infty$, and check the order $\lVert A \rVert_{S_\infty} \le \lVert A \rVert_{S_2} \le \lVert A \rVert_{S_1}$.
:::

::: exercise exr:cond-column-scaling {level=2}
@eq:cond-row-scaling says that a scaling of the rows does not change $\operatorname{cond}(A)$. A scaling of the columns does. Let $A$ be the matrix of @exr:cond-kappa-by-hand and $D_t = \operatorname{diag}(1, t)$ with $t > 0$.

1. Show that $\operatorname{cond}(A D_t) = \max(3 + 2t, \, 3 + 4/t)$.
2. Show that $\operatorname{cond}(A D_t)$ tends to infinity as $t \to 0$ and as $t \to \infty$, and that its smallest value is $3 + 2\sqrt2 \approx 5.83$, at $t = \sqrt2$.
3. A scaling of the columns is a change of the units of $x$. Explain why $\operatorname{cond}(A D_t)$ measures the error in the new units.
:::

::: exercise exr:cond-residual {level=2}
Let $Ax = b$ with $b \ne 0$, let $\hat x$ be an approximate solution, and let $r = b - A \hat x$ be its residual.

1. Show that $\lVert \hat x - x \rVert / \lVert x \rVert \le \kappa(A) \, \lVert r \rVert / \lVert b \rVert$.
2. For the matrix of @eq:cond-opening-inverse, $b = (2, 2 + \delta)$ and $\hat x = (2, 0)$, compute the residual in the $\infty$-norm. Show that it is small while the error is not.
3. Explain why a small residual does not by itself show that $\hat x$ is accurate.
:::

::: exercise exr:cond-dual-operator {level=3}
Let a norm on $F^n$ and a norm on $F^m$ be given, with the dual norms $\lVert \cdot \rVert_D$. Let $A$ be an $m \times n$ matrix.

1. Show that $|y^* A x| \le \lVert A \rVert \, \lVert x \rVert \, \lVert y \rVert_D$ for $x \in F^n$ and $y \in F^m$.
2. Use @prop:cond-dual-dual to show that $\lVert A \rVert = \max \{ |y^* A x| : \lVert x \rVert = 1, \lVert y \rVert_D = 1 \}$.
3. Deduce that the operator norm of $A^*$ from $\lVert \cdot \rVert_D$ on $F^m$ to $\lVert \cdot \rVert_D$ on $F^n$ is $\lVert A \rVert$. Why does this give $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$?
:::

::: exercise exr:cond-unitarily-bounds {level=3}
Let $\lVert \cdot \rVert$ be a unitarily invariant norm on the $m \times n$ matrices, scaled so that $\lVert E_{11} \rVert = 1$, where $E_{11}$ has a single entry 1 in position $(1, 1)$.

1. Show that $\lVert A \rVert = g(\sigma_1, \dots, \sigma_\nu)$ for a norm $g$ on $\mathbb R^\nu$, and that $g$ is absolute and does not change when its arguments are permuted.
2. Use @prop:cond-absolute-monotone to show that $\lVert A \rVert \ge \sigma_1 = \lVert A \rVert_2$.
3. Use the triangle inequality to show that $\lVert A \rVert \le \sigma_1 + \dots + \sigma_\nu = \lVert A \rVert_{S_1}$.
:::

::: exercise exr:cond-p-monotone {level=3}
Let $x \in F^n$ and $1 \le p \le r \le \infty$.

1. Show that $\lVert x \rVert_r \le \lVert x \rVert_p$. Scale $x$ so that $\lVert x \rVert_p = 1$, and compare $|x_i|^r$ with $|x_i|^p$.
2. Apply @thm:cond-holder to the vectors with the entries $|x_i|^p$ and $1$, with the exponent $r/p$, and show that $\lVert x \rVert_p \le n^{1/p - 1/r} \lVert x \rVert_r$.
3. Deduce that $\lVert x \rVert_p \to \lVert x \rVert_\infty$ as $p \to \infty$, and explain the nested unit balls of @fig:cond-unit-balls.
:::

::: exercise exr:cond-componentwise-sharp {level=3}
This exercise shows that $\operatorname{cond}(A, x)$ in @eq:cond-componentwise is reached to first order. Let $A$ be real, $Ax = b$ and $\Delta b = 0$. Let $A^{-1}$ have the entries $\xi_{jk}$, and let entry $i$ of $|A^{-1}| \, |A| \, |x|$ be the largest.

1. Let $\Delta A = -\varepsilon D_1 |A| D_2$, with $D_1 = \operatorname{diag}(\operatorname{sign} \xi_{i1}, \dots, \operatorname{sign} \xi_{in})$ and $D_2 = \operatorname{diag}(\operatorname{sign} x_1, \dots, \operatorname{sign} x_n)$. Show that $|\Delta A| \le \varepsilon |A|$.
2. Show that $\Delta x = -A^{-1} \Delta A \, x + O(\varepsilon^2)$, and that entry $i$ of $-A^{-1} \Delta A \, x$ is $\varepsilon \big( |A^{-1}| \, |A| \, |x| \big)_i$.
3. Conclude that $\lVert \Delta x \rVert_\infty / \lVert x \rVert_\infty \ge \varepsilon \operatorname{cond}(A, x) - O(\varepsilon^2)$.
:::

::: exercise exr:cond-dual-unique {level=3}
1. Let $1 < p < \infty$. Show that Young's inequality @eq:cond-young is an equality only when $a^p = b^q$.
2. Deduce that each $x \ne 0$ has exactly one dual vector in the $p$-norm, the vector of the proof of @thm:cond-holder divided by $\lVert x \rVert_p^{p - 1}$.
3. Find all dual vectors of $x = (1, 1)$ in the $\infty$-norm and of $x = (1, 0)$ in the 1-norm. Relate the answer to the corners and the edges of the unit balls in @fig:cond-unit-balls.
:::

::: exercise exr:cond-trace-inequality {level=4 source=hornjohnson2013}
Prove von Neumann's trace inequality @eq:cond-trace-inequality. One route reduces it to doubly stochastic matrices: write $A = U \Sigma_A V^*$ and $B = X \Sigma_B Y^*$, and bound $|\operatorname{tr}(A^* B)|$ by $\sum_{i,j} |w_{ij}| \, |z_{ji}| \, \sigma_i(A) \sigma_j(B)$ with the unitary matrices $W = U^* X$ and $Z = Y^* V$. Then use Birkhoff's theorem on doubly stochastic matrices, as Horn and Johnson do. Deduce the triangle inequality for the Schatten norms.
:::

::: exercise exr:cond-turing {level=4 source=turing1948}
Turing defined two condition numbers of an $n \times n$ matrix with the inverse $B = A^{-1}$: the $N$-condition number $\lVert A \rVert_F \lVert B \rVert_F / n$ and the $M$-condition number $n \max_{ij} |a_{ij}| \max_{ij} |b_{ij}|$.

1. Show that both lie between $\kappa_2(A)/n$ and $n \kappa_2(A)$, and that the $N$-condition number is even at most $\kappa_2(A)$.
2. Compute both for $H_2$ of @eq:cond-hilbert-two, and compare with $\kappa_2(H_2) \approx 19.3$.
3. Show that both numbers are at least 1, and that the $N$-condition number of $I$ is 1. Then read the part of Turing's paper where these numbers and the name "condition number" appear.
:::

::: exercise exr:cond-hilbert-compute {level=2 compute=true}
Use `Hilbert`, `HilbertKappaInf` and `KappaInf` of the package `examples/C3/norms`, and `Factor` and `Solve` of the package `examples/C3/mat`. For $n = 2, \dots, 13$ let $e = (1, \dots, 1)$ and $b = H_n e$, computed in double precision.

1. Solve $H_n \hat x = b$ by LU with partial pivoting, and print $\lVert \hat x - e \rVert_\infty$, the relative residual $\lVert b - H_n \hat x \rVert_\infty / \lVert b \rVert_\infty$ and $u \kappa_\infty(H_n)$.
2. Print the relative error of `KappaInf`, which computes $\kappa_\infty(H_n)$ in double precision, against the exact value.
3. Explain why the residual stays near $u$ while the error grows with $\kappa_\infty(H_n)$. At which $n$ is no digit of $\hat x$ correct?
:::

::: exercise exr:cond-lean-hilbert {level=2 lean=true}
Check @eq:cond-hilbert-two in Lean over $\mathbb Q$. First show $K_2 H_2 = I$ entry by entry, then deduce $H_2^{-1} = K_2$ with `Matrix.inv_eq_left_inv`. The last statement is the product of the largest row sums of $|H_2|$ and $|K_2|$.

```lean
import Mathlib

open Matrix

def H₂ : Matrix (Fin 2) (Fin 2) ℚ := !![1, 1/2; 1/2, 1/3]

def K₂ : Matrix (Fin 2) (Fin 2) ℚ := !![4, -6; -6, 12]

theorem K₂_mul_H₂ : K₂ * H₂ = 1 := by
  sorry

theorem inv_H₂ : H₂⁻¹ = K₂ := by
  sorry

theorem kappa_inf_H₂ :
    max (|(1 : ℚ)| + |1/2|) (|(1/2 : ℚ)| + |1/3|) * max (|(4 : ℚ)| + |-6|) (|(-6 : ℚ)| + |12|) = 27 := by
  sorry
```
:::

::: lean exr:cond-lean-hilbert
:::

## Talk about it

- A colleague says: "My matrix has determinant $10^{-20}$, so it is nearly singular." Discuss with $A = 10^{-1} I$ of order 20, @thm:cond-gastinel-kahan and @eq:cond-kappa.
- Is $\kappa(A)$ a property of the matrix or of the problem? Discuss with @prop:cond-matvec, the componentwise numbers of @sec:cond-componentwise and the scaling of @fig:cond-scaling.
- The rule of thumb @eq:cond-rule-of-thumb says that we lose about $\log_{10} \kappa(A)$ digits. When is this too pessimistic, and when is it too optimistic?
- Small project: write a Go program that estimates $\kappa_1(A)$ from one LU factorization, without forming $A^{-1}$. Solve $A z = y$ and $A^{\mathsf T} y = c$ for a few well chosen vectors $c$, and compare your estimate with the exact value for the Hilbert and the Vandermonde matrices of @sec:cond-pictures. Chapter 3 gives the method of Hager and Higham.
