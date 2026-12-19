---
title: Solutions
---

## Check yourself

::: answer chk:qra-subspace
1. The entry $(3, 2)$ falls by $0.5 / 2 = 0.25$ per step and the entry $(2, 1)$ by $2 / 3$.
2. $A_k = Q_k^{\mathsf T} A_{k - 1} Q_k$ with $Q_k$ orthogonal, so $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$ with $\bar Q_k = Q_1 \cdots Q_k$.
3. $2 - 2 \cos(\pi / 7) = 0.19806$ and $2 - 2 \cos(2 \pi / 7) = 0.75302$; the ratio is $0.26303$.
:::

::: answer chk:qra-hessenberg
1. Then $P_1$ is the identity on coordinate 1, and multiplying by it on the right does not change column 1 or its new zeros.
2. $4 n^{3} / 3 \approx 1.3 \cdot 10^{9}$ flops.
3. $h_{ij} = 0$ for $i > j + 1$, and by symmetry $h_{ij} = h_{ji} = 0$ for $j > i + 1$.
:::

::: answer chk:qra-step
1. $6 n^{2} = 6 \cdot 10^{6}$ flops, and $1.2 \cdot 10^{7}$ with $Z$.
2. Its entry $h_{21}$ is zero; the eigenvalues are 1 and 3.
3. At $(3, 1)$ after $G_1$ and at $(4, 2)$ after $G_2$.
:::

::: answer chk:qra-shifts
1. $10^{-6}$ after one step and $10^{-12}$ after two.
2. The block has the eigenvalues $1 \pm \sqrt 2$, and the one nearer to 0 is $1 - \sqrt 2 = -0.414$.
3. The ratio 3, giving $-1, -3, -9, -27$.
:::

::: answer chk:qra-francis
1. $M e_1 = (1 + 6, 3 \cdot 5, 3 \cdot 6) = (7, 15, 18)$.
2. At $(5, 3)$, $(6, 3)$ and $(6, 4)$.
3. A graded matrix has small eigenvalues in a corner of small entries. A test against $\lVert H \rVert$ would discard entries that are large next to their neighbours, and spoil these eigenvalues.
:::

::: answer chk:qra-schur
1. $1 \pm \sqrt{-2} = 1 \pm i \sqrt 2$.
2. The block below $S$ is $Q_2^{\mathsf T} A W$, which is zero exactly when $A W$ lies in the span of $W$.
3. $C$ has rows $(0, 0, 6)$, $(1, 0, -11)$ and $(0, 1, 6)$. Its characteristic polynomial is $(x - 1)(x - 2)(x - 3)$.
:::

::: answer chk:qra-symmetric
1. $f(\lambda) = 1 + 0.5 / (1 - \lambda) + 0.5 / (2 - \lambda) = 0$ gives $\lambda^{2} - 4 \lambda + 3.5 = 0$, so $\lambda = 2 \pm \sqrt{0.5}$, that is 1.293 and 2.707. Then $1 < 1.293 < 2 < 2.707 < 3$.
2. With $m = 2$, $T_1'$ has rows $(a_1, b_1)$ and $(b_1, a_2 - b_2)$, $T_2'$ has rows $(a_3 - b_2, b_3)$ and $(b_3, a_4)$, and $v = e_2 + e_3$.
3. $4 \cdot 2^{-k} \le 10^{-12}$ needs $k = 42$.
:::

## Exercises

::: solution exr:qra-unshifted-2x2
The first column $(2, 1)$ gives $Q$ with rows $(2, -1)$ and $(1, 2)$ over $\sqrt 5$, and $R$ with rows $(\sqrt 5, 4 / \sqrt 5)$ and $(0, 3 / \sqrt 5)$. Then $R Q$ has rows $(2.8, 0.6)$ and $(0.6, 1.2)$. The entry fell by 0.6, not by $\lambda_2 / \lambda_1 = 1/3$. The entry is $(\lambda_1 - \lambda_2) \sin\theta \cos\theta$, and $\tan\theta$ falls by $1/3$, from 1 to $1/3$. The factor tends to $1/3$ as $\theta \to 0$.
:::

::: solution exr:qra-hessenberg-cost
Step 1 has $m = 3$: $4 \cdot 3 \cdot 4 = 48$ flops from the left and 48 from the right. Step 2 has $m = 2$: $4 \cdot 2 \cdot 3 = 24$ and $4 \cdot 2 \cdot 4 = 32$. The total 152 (updates of $H$ only; $Q$ not accumulated) is below $10 \cdot 64 / 3 \approx 213$, since the lower order terms matter for small $n$.
:::

::: solution exr:qra-block-complex
$(a - \lambda)^{2} = b c$, so $\lambda = a \pm i \sqrt{-b c}$.
:::

::: solution exr:qra-tridiagonal-kept
$H' = Q^{\mathsf T} T Q$ is symmetric, and Hessenberg by @prop:qra-step-cost. A symmetric Hessenberg matrix is tridiagonal.
:::

::: solution exr:qra-rayleigh-fails
For the proposition, see its proof. If $H$ has rows $(0, b)$ and $(b, 0)$ with $b \ne 0$, the shift is 0, and $H = (H / \lvert b \rvert) \cdot \lvert b \rvert I$ is a QR factorization, since $H^{2} = b^{2} I$. Then $R Q = H$.
:::

::: solution exr:qra-first-column
$H e_1$ has two nonzero entries, and $H (H e_1)$ three, since $H$ moves nonzeros down by at most one place. This gives @eq:qra-first-column. With $\sigma_2 = \bar\sigma_1$ we have $s = 2 \operatorname{Re} \sigma_1$ and $t = \lvert \sigma_1 \rvert^{2}$, both real.
:::

::: solution exr:qra-interlace
The characteristic polynomial is $g(\lambda) = (d_1 + \rho z_1^{2} - \lambda)(d_2 + \rho z_2^{2} - \lambda) - \rho^{2} z_1^{2} z_2^{2}$. Then $g(d_1) = \rho z_1^{2} (d_2 - d_1) > 0$ and $g(d_2) = \rho z_2^{2} (d_1 - d_2) < 0$, while $g \to +\infty$ at both ends. So one root lies in $(d_1, d_2)$ and one above $d_2$. For $\rho < 0$ the signs flip, and $\lambda_1 < d_1 < \lambda_2 < d_2$.
:::

::: solution exr:qra-cuppen-cost
See the proof of @prop:qra-cuppen-cost. With $r^{2}$ per merge, level $j$ costs $2^{j} (n / 2^{j})^{2} = n^{2} / 2^{j}$, and the total is below $2 n^{2}$.
:::

::: solution exr:qra-exact-shift
In @eq:qra-step each $r_{kk}$ for $k < n$ has size at least $\lvert h_{k + 1, k} \rvert > 0$. Since $H - \lambda I$ is singular, $r_{nn} = 0$, so the last row of $R Q$ is zero and that of $H'$ is $\lambda e_n^{\mathsf T}$.
:::

::: solution exr:qra-cyclic
The trailing block has rows $(0, 0)$ and $(1, 0)$, so $s = t = 0$ and $M = H^{2}$. This is a permutation matrix, so $M = M \cdot I$ is a QR factorization. Since $M$ commutes with $H$, $M^{\mathsf T} H M = H$. The result is unreduced, so by @thm:qra-implicit-q the Francis step gives $D H D$.
:::

::: solution exr:qra-implicit-q-proof
See the proof of the theorem. For the example take $Q = I$ and $V = [e_1, e_3, e_2]$. Both give diagonal matrices, $\operatorname{diag}(1, 1, 2)$ and $\operatorname{diag}(1, 2, 1)$, with the same first column $e_1$. The theorem does not apply, since the results are reduced.
:::

::: solution exr:qra-rayleigh-quadratic-proof
See the proof of the theorem. For a shift $s = h_{nn} + \eta$ the last row becomes $(\dots, h_{n, n - 1}, -\eta)$, and the same computation gives $\lvert h'_{n, n - 1} \rvert \le \varepsilon (\varepsilon \lvert y \rvert + \lvert x \eta \rvert) / x^{2}$. The eigenvalue of the trailing block near $d = h_{nn}$ is $d + b c / (d - a) + O(\varepsilon^{2})$, so $\eta = O(\varepsilon)$. This gives $O(\varepsilon^{2})$, and $O(\varepsilon^{3})$ when $b = c = \varepsilon$.
:::

::: solution exr:qra-real-schur-proof
See the proof of the theorem. At each stage of the induction choose the eigenvalue or pair to be split off next. It lands in the leading block, so any order can be reached.
:::

::: solution exr:qra-secular-proof
See the proof of the theorem. For the formula, $\det (D + \rho z z^{\mathsf T} - \lambda I) = \prod_i (d_i - \lambda) + \rho \sum_j z_j^{2} \prod_{i \ne j} (d_i - \lambda)$, and it equals $\prod_i (\lambda_i - \lambda)$. Set $\lambda = d_j$.
:::

::: solution exr:qra-francis-kublanovskaya
Francis started from Rutishauser's LR algorithm and replaced the triangular factors by orthogonal ones for stability [@francis1961]. The second paper gave the implicit double shift and the practical algorithm [@francis1962]. Kublanovskaya proposed the same factorization independently and studied its convergence for eigenvalues of distinct modulus [@kublanovskaya1962].
:::

::: solution exr:qra-wilkinson-global
Wilkinson follows a quantity built from the last two off-diagonal entries, and shows that it decreases at each step and tends to zero [@wilkinson1968]. The Rayleigh shift has fixed points such as the matrix of @prop:qra-rayleigh-fails, so no such argument can work for it.
:::

::: solution exr:qra-laplacian
The program finds the errors $2.2 \cdot 10^{-14}$ for `Francis` after 137 double shift steps, $1.0 \cdot 10^{-14}$ for `SymmetricQR` after 210 steps, and $6.7 \cdot 10^{-16}$ for `DivideConquer`.
:::

::: solution exr:qra-lean-trace
Move $Q$ to the front by `Matrix.trace_mul_comm`, and use $Q Q^{\mathsf T} = I$, which follows from $Q^{\mathsf T} Q = I$ for square matrices.

```lean
import Mathlib

open Matrix

theorem qra_trace {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix n n ℝ) (Q : Matrix.orthogonalGroup n ℝ) :
    ((Q : Matrix n n ℝ)ᵀ * A * Q).trace = A.trace := by
  have h : (Q : Matrix n n ℝ) * (Q : Matrix n n ℝ)ᵀ = 1 := by
    have h' : (Q : Matrix n n ℝ)ᵀ * (Q : Matrix n n ℝ) = 1 := by
      simpa [Matrix.star_eq_conjTranspose] using (Matrix.mem_orthogonalGroup_iff' n ℝ).1 Q.2
    exact mul_eq_one_comm.1 h'
  rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc, h, Matrix.one_mul]
```
:::
