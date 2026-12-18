---
title: Exercises
---

::: exercise exr:qrl-house-34 {level=1}
Use the sign rule of @sec:qrl-householder.

1. For $x = (3, 4)$ find $\alpha$, the vector $v$ with $v_1 = 1$, and $\beta$. Check that $(I - \beta v v^{\mathsf T}) x = \alpha e_1$.
2. Do the same for $x = (-3, 4)$.
3. Write out the two matrices $I - \beta v v^{\mathsf T}$, and check that each is symmetric and orthogonal.
:::

::: exercise exr:qrl-givens-34 {level=1}
1. Show that the rotation with $c = \tfrac35$ and $s = \tfrac45$ sends $(3, 4)$ to $(5, 0)$.
2. Follow @alg:qrl-givens for $(a, b) = (3, 4)$ and for $(a, b) = (4, 3)$. Which branch runs in each case?
3. Find the rotation that sends $(3, 4)$ to $(0, 5)$, that is, makes the first entry zero.
:::

::: exercise exr:qrl-cost-2n {level=1}
Let $m = 2n$.

1. Use @prop:qrl-householder-cost to count the flops of Householder QR for $R$ alone, and for $R$ and the first $n$ columns of $Q$.
2. Count the flops of the normal equations: $A^{\mathsf T} A$ (use symmetry), $A^{\mathsf T} b$ and Cholesky.
3. Count the flops of QR by Givens rotations, from @sec:qrl-givens. Rank the three methods for $R$ by cost.
:::

::: exercise exr:qrl-pivot-hand {level=1}
Let $A$ have the columns $a_1 = (1, 0, 0)$ and $a_2 = (2, 2, 1)$.

1. Which column does column pivoting take first?
2. Compute $\lvert r_{11} \rvert$, $\lvert r_{12} \rvert$ and $\lvert r_{22} \rvert$ of $A \Pi = Q R$, by Gram-Schmidt on the permuted columns.
3. Check @eq:qrl-pivot-decreasing, and check that $\lvert r_{11} r_{22} \rvert$ equals the area of the parallelogram spanned by $a_1$ and $a_2$.
:::

::: exercise exr:qrl-reflection-product {level=2}
1. Show that a Householder reflection $H = I - 2 v v^{\mathsf T}/(v^{\mathsf T} v)$ has the eigenvalue $-1$ once and the eigenvalue $1$ with multiplicity $m - 1$. Conclude that $\det H = -1$.
2. Show that a product of $k$ reflections is orthogonal with determinant $(-1)^{k}$.
3. Householder QR of a square matrix of order $n$ uses $n - 1$ or $n$ reflections. What does this give for the sign of $\det A$ in terms of the diagonal of $R$?
:::

::: exercise exr:qrl-cgs-mgs-same {level=2}
Show that, in exact arithmetic, @alg:qrl-cgs and @alg:qrl-mgs compute the same $Q$ and $R$. Use induction on $j$, and show that in @alg:qrl-mgs the vector $w$ before the subtraction of $q_i$ is $a_j - \sum_{l < i} r_{lj} q_l$.
:::

::: exercise exr:qrl-augmented-nonsingular {level=2}
Let $A \in \mathbb{R}^{m \times n}$ and $\alpha > 0$. Without the SVD, show that $K_\alpha$ of @eq:qrl-augmented is nonsingular exactly when $A$ has full column rank. Suppose $K_\alpha (y, z) = 0$, and take the inner product of the first block row with $y$.
:::

::: exercise exr:qrl-padded-two {level=2}
Let $A$ have the columns $a_1 = (3, 4)$ and $a_2 = (2, 1)$.

1. Run @alg:qrl-mgs on $A$.
2. Run @alg:qrl-householder-qr on the $4 \times 2$ matrix @eq:qrl-padded by hand. Check that $\beta_1 = \beta_2 = 1$, that $v_k = (e_k, q_k)$, and that the triangular factor is $-R$.
:::

::: exercise exr:qrl-hessenberg-rq {level=2}
Let $H$ be upper Hessenberg of order $n$, and let $H = Q R$ be its factorization by rotations, @eq:qrl-hessenberg-qr.

1. Show that $R G_1^{\mathsf T}$ has nonzeros below the diagonal only in position $(2, 1)$.
2. Show by induction that $R Q = R G_1^{\mathsf T} \cdots G_{n - 1}^{\mathsf T}$ is upper Hessenberg.
3. Show that $R Q = Q^{\mathsf T} H Q$, so $R Q$ has the eigenvalues of $H$.
:::

::: exercise exr:qrl-lean-rotation {level=2 lean=true}
Prove in Lean that a matrix of order 2 with rows $(c, -s)$ and $(s, c)$ and $c^{2} + s^{2} = 1$ is orthogonal. `Matrix.mem_orthogonalGroup_iff` turns membership into $A A^{\mathsf T} = I$, and `Matrix.mul_fin_two` writes the product entry by entry.

```lean
import Mathlib

theorem rotation_mem_orthogonalGroup (c s : ℝ) (h : c ^ 2 + s ^ 2 = 1) :
    !![c, -s; s, c] ∈ Matrix.orthogonalGroup (Fin 2) ℝ := by
  sorry
```
:::

::: exercise exr:qrl-wy-two {level=2}
Let $H_1 = I - \beta_1 v_1 v_1^{\mathsf T}$ and $H_2 = I - \beta_2 v_2 v_2^{\mathsf T}$.

1. Expand $H_1 H_2$ and find $T$ with $H_1 H_2 = I - Y T Y^{\mathsf T}$ for $Y = [v_1 \; v_2]$. Compare with @eq:qrl-wy.
2. Find $W$ with $H_1 H_2 = I - W Y^{\mathsf T}$.
3. For $m = 3$, $v_1 = (1, 1, 0)$ and $v_2 = (0, 1, 1)$, with $\beta_1 = \beta_2 = 1$, compute $T$ and check the formula on the vector $e_1$.
:::

::: exercise exr:qrl-rotation-error {level=3}
Let $c$ and $s$ be floating point numbers with $c^{2} + s^{2} = 1$ exactly, and let $\hat{y}$ be the computed value of $G x$ for $x \in \mathbb{R}^{2}$, with $y_1 = c x_1 + s x_2$ and $y_2 = -s x_1 + c x_2$.

1. Use @eq:bks-model to show $\lvert \hat{y}_i - y_i \rvert \le \gamma_2 (\lvert c \rvert \lvert x_1 \rvert + \lvert s \rvert \lvert x_2 \rvert)$ for $i = 1, 2$.
2. Conclude that $\hat{y} = G x + f$ with $\lVert f \rVert_2 \le \sqrt{2} \gamma_2 \lVert x \rVert_2$. This is the analogue of @lem:qrl-apply-reflection for one rotation.
3. In practice $c$ and $s$ are computed and satisfy $c^{2} + s^{2} = 1$ only approximately. Explain how to change the argument.
:::

::: exercise exr:qrl-padded-q {level=3}
Let $q \in \mathbb{R}^{m}$ have norm 1, and let $P = I - v v^{\mathsf T}$ with $v = (1, q) \in \mathbb{R}^{1 + m}$, the reflection of @thm:qrl-mgs-householder for $n = 1$.

1. Show that $P$ is a reflection.
2. Show that $P e_1 = (0, -q)$ and $P (0, z) = (-q^{\mathsf T} z, z - q q^{\mathsf T} z)$.
3. Explain, using part 2, why the first $n$ columns of the orthogonal factor of the padded matrix are $(0, -Q)$ in exact arithmetic.
:::

::: exercise exr:qrl-kappa-squared {level=3}
This exercise shows that the term $\kappa^{2} \tan \theta$ of @thm:qrl-ls-perturbation can be attained. Let $0 < \varepsilon < 1$ and
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & \varepsilon \\ 0 & 0 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} . $$

1. Find $x$, $r$, $\kappa_2(A)$ and $\tan \theta$.
2. Let $E$ have the single nonzero entry $\delta$ in position $(3, 2)$. Find the least squares solution for $A + E$ exactly.
3. Show that $\lVert \delta x \rVert_2 / \lVert x \rVert_2 = (\lVert E \rVert_2 / \lVert A \rVert_2) \kappa^{2} \tan \theta + O(\delta^{2})$, and compare with @eq:qrl-ls-first-order.
:::

::: exercise exr:qrl-augmented-scaling {level=3}
Let $A$ have the singular values $\sigma_1 \ge \dots \ge \sigma_n > 0$, and let $\kappa = \sigma_1 / \sigma_n$.

1. Use @prop:qrl-augmented to show that the eigenvalue of $K_\alpha$ of least size is $\min(\alpha, \lvert \lambda_n^{-} \rvert)$, and that the one of largest size is $\lambda_1^{+}$.
2. For $\alpha = \sigma_n / \sqrt{2}$, show that $\kappa_2(K_\alpha) = \tfrac12 + \sqrt{\tfrac14 + 2 \kappa^{2}} \le 1 + \sqrt{2} \kappa$.
3. For $\sigma_1 = 1$ and $\alpha = 1$, show that $\kappa_2(K_1) \ge 1.618 \kappa^{2}$. So $K_1$ is as badly conditioned as $A^{\mathsf T} A$.
:::

::: exercise exr:qrl-kahan-singular {level=4 source=kahan1966}
Let $K = K_n(\theta) = D U$ as in the proof of @prop:qrl-kahan.

1. Show that the entry $(i, j)$ of $U^{-1}$ is $c (1 + c)^{j - i - 1}$ for $j > i$.
2. Bound every entry of $K^{-1}$ by $(1 + c)^{n - 1} s^{1 - n}$, and conclude $\sigma_n(K) \ge s^{n - 1} / (n (1 + c)^{n - 1})$.
3. With @prop:qrl-kahan, show that $c (1 + c)^{n - 2} \le \lvert r_{nn} \rvert / \sigma_n \le n (1 + c)^{n - 1}$. Evaluate both sides for $n = 50$ and $\theta = 1.2$, and compare with the value $2.0 \cdot 10^{6}$ of `TestKahan`.
:::

::: exercise exr:qrl-lauchli {level=4 source=lauchli1961}
The Läuchli matrix of order 3 is
$$ A = \begin{bmatrix} 1 & 1 & 1 \\ \varepsilon & 0 & 0 \\ 0 & \varepsilon & 0 \\ 0 & 0 & \varepsilon \end{bmatrix} . $$

1. Compute $A^{\mathsf T} A$ and its eigenvalues, and show that $\kappa_2(A) = \sqrt{3 + \varepsilon^{2}}/\varepsilon$.
2. Let $\varepsilon^{2} < u$, so that $\operatorname{fl}(1 + \varepsilon^{2}) = 1$. Show that the computed $A^{\mathsf T} A$ is singular, so the normal equations fail.
3. Run classical and modified Gram-Schmidt on $A$ by hand. Round only $\operatorname{fl}(1 + \varepsilon^{2}) = 1$, and take all the other operations as exact. Show that the classical method gives $\hat{q}_2^{\mathsf T} \hat{q}_3 = \tfrac12$ and the modified method gives $\hat{q}_2^{\mathsf T} \hat{q}_3 = 0$. Compute $\hat{q}_1^{\mathsf T} \hat{q}_2$ for both.
:::

::: exercise exr:qrl-orthogonality-compute {level=3 compute=true}
Repeat the experiment of @fig:qrl-orthogonality.

1. For $\kappa = 10, 10^{2}, \dots, 10^{14}$, build a $60 \times 12$ matrix $A = U \Sigma V^{\mathsf T}$ with $\kappa_2(A) = \kappa$, and compute $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2$ for @alg:qrl-cgs, @alg:qrl-mgs, @alg:qrl-cgs2 and Householder QR.
2. Fit the slopes of the classical and modified methods on the scale of powers of ten, and compare with 2 and 1.
3. Run modified Gram-Schmidt twice, and compare it with classical Gram-Schmidt run twice.
:::

## Talk about it

- Classical Gram-Schmidt loses orthogonality as $u \kappa^{2}$, yet Krylov solvers use it, run twice. When is a cheaper or more parallel method worth twice the arithmetic?
- @thm:qrl-mgs-householder says that modified Gram-Schmidt computes the same numbers as Householder QR on a larger matrix. Is $\hat{Q}$ from modified Gram-Schmidt a bad answer or a different answer?
- The term $\kappa^{2} \tan \theta$ belongs to the problem, not to the method. If the data do not fit, what does it mean to compute the least squares solution to full accuracy?
- Column pivoting fails on the Kahan matrix and works on almost every matrix in practice. Compare with partial pivoting and the growth factor of Chapter 3.
