---
title: Solutions
---

## Check yourself

::: answer chk:qrl-opening
1. The entry $(i, j)$ of $\hat{Q}^{\mathsf T} \hat{Q}$ is $\hat{q}_i^{\mathsf T} \hat{q}_j$. The columns are orthonormal exactly when these numbers are 1 for $i = j$ and 0 otherwise, that is, when $\hat{Q}^{\mathsf T} \hat{Q} = I$. A matrix has 2-norm 0 only if it is the zero matrix.
2. The ratio is $7.8 \cdot 10^{-11} / 9.5 \cdot 10^{-16} \approx 8 \cdot 10^{4}$. The predictions are $u \kappa$ and $u$, with ratio $\kappa = 10^{6}$. The measured ratio is about 12 times smaller, because Householder QR loses more than $u$ and modified Gram-Schmidt a little less than $u \kappa$.
3. Before $q_i$ is subtracted, $w = a_j - \sum_{l < i} r_{lj} q_l$. The vectors $q_l$ with $l < i$ are orthogonal to $q_i$, so $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j$.
:::

::: answer chk:qrl-householder
1. $\lVert x \rVert_2 = 5$ and $x_1 < 0$, so $\alpha = 5$. Then $v_1 = -3 - 5 = -8$, and $v = (-8, 4)/(-8) = (1, -\tfrac12)$. Finally $\beta = 1 + \lvert x_1 \rvert / \lVert x \rVert_2 = \tfrac85$.
2. By @eq:qrl-beta, $\beta = 1 + \lvert x_1 \rvert / \lVert x \rVert_2$, and $0 \le \lvert x_1 \rvert \le \lVert x \rVert_2$.
3. For $m = n = 1000$, @prop:qrl-householder-cost gives $2 n^{3} - \tfrac23 n^{3} = \tfrac43 n^{3} \approx 1.33 \cdot 10^{9}$ flops. LU takes $\tfrac23 n^{3} \approx 6.7 \cdot 10^{8}$, half as many.
:::

::: answer chk:qrl-givens
1. Since $\lvert b \rvert = \lvert a \rvert$, the last branch runs: $t = b/a = -1$, $\tau = -\sqrt{2}$, $c = 1/\tau = -1/\sqrt{2}$, $s = t/\tau = 1/\sqrt{2}$ and $r = a \tau = \sqrt{2}$. Check: $c a + s b = 1/\sqrt{2} + 1/\sqrt{2} = \sqrt{2}$ and $-s a + c b = 1/\sqrt{2} - 1/\sqrt{2} = 0$.
2. The product changes only rows $i$ and $k$. In each column it computes two new entries from two old ones, with 4 products and 2 sums.
3. The reflection has determinant $-1$, and the rotation has determinant $c^{2} + s^{2} = 1$.
:::

::: answer chk:qrl-stability
1. The matrix $\hat{P}$ is not orthogonal, since $\hat{\beta} \ne 2/(\hat{v}^{\mathsf T} \hat{v})$ in general. The proof needs an exact orthogonal map, so that a sequence of steps can be undone with no growth of the errors. The exact $P$ for $x$ is such a map, and the computed result differs from $P b$ by a small $f$.
2. The reflections $P_k$ are defined by the computed columns $k$ of the working matrix, one for each step, and every column $j$ goes through the same steps. They do not depend on $j$.
3. No. It says that $\hat{R}$ is the exact factor of a nearby matrix. The forward error $\hat{R} - R$ also depends on the condition of the map from $A$ to $R$.
:::

::: answer chk:qrl-gram-schmidt
1. They differ in line 3: classical Gram-Schmidt computes $q_i^{\mathsf T} a_j$, and modified Gram-Schmidt computes $q_i^{\mathsf T} w$. Classical Gram-Schmidt needs $a_j$ until the end of the loop, in addition to $w$.
2. The normal is $v_k = (e_k, q_k)$, with $v_k^{\mathsf T} v_k = 1 + \lVert q_k \rVert_2^{2} = 2$, and $\beta_k = 2/(v_k^{\mathsf T} v_k)$.
3. It grows from $1.7 \cdot 10^{-14}$ to $5.6 \cdot 10^{-9}$, a factor of about $3 \cdot 10^{5}$, while $\kappa$ grows by $10^{6}$.
:::

::: answer chk:qrl-ls-condition
1. Then $r = 0$, so $\theta = 0$, $\cos \theta = 1$ and $\tan \theta = 0$. The bound is $2 \kappa \varepsilon$: the problem is as sensitive as a square linear system.
2. The argument needs one orthogonal $Q$ with $A + \Delta A = Q [\hat{R}; 0]$ and $b + \Delta b = Q \hat{c}$, so that $\hat{x}$ minimizes $\lVert Q^{\mathsf T} ((b + \Delta b) - (A + \Delta A) y) \rVert_2$. With two different orthogonal matrices the two backward errors would not belong to one least squares problem.
3. $\lambda_n^{-} = \tfrac12 - \sqrt{\tfrac14 + 10^{-6}} \approx -10^{-6}$, to two digits $-1.0 \cdot 10^{-6}$.
:::

::: answer chk:qrl-pivoting
1. At step $k$ the program takes the column with the largest norm in rows $k$ to $m$, and later reflections do not change the norms of rows $k$ to $m$. Column $k + 1$ of the final $R$ has the norm $\sqrt{r_{k, k + 1}^{2} + r_{k + 1, k + 1}^{2}}$ in these rows, which is at most $\lvert r_{kk} \rvert$. So $\lvert r_{k + 1, k + 1} \rvert \le \lvert r_{kk} \rvert$.
2. $U^{-1} = \begin{pmatrix} 1 & c & c + c^{2} \\ 0 & 1 & c \\ 0 & 0 & 1 \end{pmatrix}$, and $c + c^{2} = c (1 + c)$. Multiply by $U$ to check: row 1 of $U$ times column 3 of $U^{-1}$ is $(c + c^{2}) - c \cdot c - c \cdot 1 = 0$.
3. The solutions are the $x$ with $T y_{1 : k} = c_{1 : k}$, and $y_{k + 1 : n}$ is free. Since $x = \Pi Z y$ and $\Pi Z$ is orthogonal, $\lVert x \rVert_2^{2} = \lVert y_{1 : k} \rVert_2^{2} + \lVert y_{k + 1 : n} \rVert_2^{2}$, which is least for $y_{k + 1 : n} = 0$.
:::

## Exercises

::: solution exr:qrl-house-34
1. $\alpha = -5$, $v_1 = 3 + 5 = 8$, $v = (1, \tfrac12)$, and $\beta = 2/(1 + \tfrac14) = \tfrac85$. Then $v^{\mathsf T} x = 3 + 2 = 5$, and $x - \tfrac85 \cdot 5 \, v = (3, 4) - 8 (1, \tfrac12) = (-5, 0)$.
2. $\alpha = 5$, $v_1 = -3 - 5 = -8$, $v = (1, -\tfrac12)$, and $\beta = \tfrac85$. Then $v^{\mathsf T} x = -3 - 2 = -5$, and $x + 8 v = (-3, 4) + (8, -4) = (5, 0)$.
3. For $v = (1, \pm \tfrac12)$ and $\beta = \tfrac85$, $\beta v v^{\mathsf T} = \tfrac85 \begin{pmatrix} 1 & \pm \frac12 \\ \pm \frac12 & \frac14 \end{pmatrix}$, so
$$ I - \beta v v^{\mathsf T} = \begin{pmatrix} -\frac35 & \mp \frac45 \\ \mp \frac45 & \frac35 \end{pmatrix} . $$
Both are symmetric. The columns have length $\sqrt{9 + 16}/5 = 1$ and are orthogonal, since $-\tfrac35 \cdot (\mp \tfrac45) + (\mp \tfrac45) \cdot \tfrac35 = 0$.
:::

::: solution exr:qrl-givens-34
1. $c \cdot 3 + s \cdot 4 = \tfrac{9 + 16}{5} = 5$ and $-s \cdot 3 + c \cdot 4 = \tfrac{-12 + 12}{5} = 0$.
2. For $(3, 4)$, $\lvert b \rvert > \lvert a \rvert$: $t = \tfrac34$, $\tau = \tfrac54$, $s = \tfrac45$, $c = \tfrac35$, $r = 5$. For $(4, 3)$ the last branch runs: $t = \tfrac34$, $\tau = \tfrac54$, $c = \tfrac45$, $s = \tfrac35$, $r = 5$.
3. We need $3 c + 4 s = 0$ and $-3 s + 4 c = 5$. The first gives $(c, s) = \lambda (4, -3)$, and the second gives $25 \lambda = 5$. So $c = \tfrac45$ and $s = -\tfrac35$.
:::

::: solution exr:qrl-cost-2n
1. $R$ alone costs $2 (2n) n^{2} - \tfrac23 n^{3} = \tfrac{10}{3} n^{3}$ flops, and $R$ with $Q(:, 1{:}n)$ costs $\tfrac{20}{3} n^{3}$.
2. $A^{\mathsf T} A$ costs $m n^{2} = 2 n^{3}$ with symmetry, $A^{\mathsf T} b$ costs $2 m n = 4 n^{2}$, and Cholesky $\tfrac13 n^{3}$. The total is $\tfrac73 n^{3}$ to leading order.
3. Givens QR costs $3 m n^{2} - n^{3} = 5 n^{3}$. For $R$ the order is: normal equations $\tfrac73 n^{3}$, Householder $\tfrac{10}{3} n^{3}$, Givens $5 n^{3}$.
:::

::: solution exr:qrl-pivot-hand
1. $\lVert a_1 \rVert_2 = 1$ and $\lVert a_2 \rVert_2 = 3$, so $a_2$ comes first.
2. $r_{11} = 3$ and $q_1 = (2, 2, 1)/3$. Then $r_{12} = q_1^{\mathsf T} a_1 = \tfrac23$, $w = a_1 - \tfrac23 q_1 = (\tfrac59, -\tfrac49, -\tfrac29)$ and $r_{22} = \lVert w \rVert_2 = \sqrt{45}/9 = \sqrt{5}/3 \approx 0.745$. Householder QR gives the same numbers up to signs.
3. $3 \ge 0.745$. The area is $\lVert a_1 \times a_2 \rVert_2 = \lVert (0, -1, 2) \rVert_2 = \sqrt{5}$, and $r_{11} r_{22} = 3 \cdot \sqrt{5}/3 = \sqrt{5}$.
:::

::: solution exr:qrl-reflection-product
1. $H v = v - 2 v = -v$, and $H w = w$ for every $w$ orthogonal to $v$. These are $1 + (m - 1)$ independent eigenvectors, and the determinant is the product of the eigenvalues, $-1$.
2. A product of orthogonal matrices is orthogonal, since $(H_1 H_2)^{\mathsf T} H_1 H_2 = H_2^{\mathsf T} H_2 = I$. The determinant is multiplicative, so the product of $k$ reflections has determinant $(-1)^{k}$.
3. $A = Q R$ with $Q$ the product of the $k$ reflections used, so $\det A = (-1)^{k} r_{11} \cdots r_{nn}$. A step with $\beta = 0$ uses no reflection and does not count.
:::

::: solution exr:qrl-cgs-mgs-same
Assume that both methods give the same $q_1, \dots, q_{j - 1}$, which are orthonormal. In modified Gram-Schmidt, before $q_i$ is subtracted, $w = a_j - \sum_{l < i} r_{lj} q_l$, by induction on $i$. So $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j - \sum_{l < i} r_{lj} q_i^{\mathsf T} q_l = q_i^{\mathsf T} a_j$, the coefficient of classical Gram-Schmidt. The coefficients agree, so the final $w = a_j - \sum_{i < j} r_{ij} q_i$ agrees, and so do $r_{jj}$ and $q_j$.
:::

::: solution exr:qrl-augmented-nonsingular
Let $K_\alpha (y, z) = 0$, that is, $\alpha y + A z = 0$ and $A^{\mathsf T} y = 0$. Then $0 = y^{\mathsf T} (\alpha y + A z) = \alpha \lVert y \rVert_2^{2} + (A^{\mathsf T} y)^{\mathsf T} z = \alpha \lVert y \rVert_2^{2}$, so $y = 0$, and then $A z = 0$. If $A$ has full column rank, $z = 0$, and $K_\alpha$ is nonsingular. If $A z = 0$ for some $z \ne 0$, then $K_\alpha (0, z) = 0$, and $K_\alpha$ is singular.
:::

::: solution exr:qrl-padded-two
1. $r_{11} = 5$ and $q_1 = (0.6, 0.8)$. Then $r_{12} = q_1^{\mathsf T} a_2 = 1.2 + 0.8 = 2$, $w = (2, 1) - 2 (0.6, 0.8) = (0.8, -0.6)$, $r_{22} = 1$ and $q_2 = (0.8, -0.6)$.
2. The padded matrix has the columns $(0, 0, 3, 4)$ and $(0, 0, 2, 1)$. Step 1: $x = (0, 0, 3, 4)$, $\alpha = -5$, $x - \alpha e_1 = (5, 0, 3, 4)$, so $v_1 = (1, 0, 0.6, 0.8) = (e_1, q_1)$ and $\beta_1 = 2/2 = 1$. For column 2, $v_1^{\mathsf T} (0, 0, 2, 1) = 2$, and the new column is $(0, 0, 2, 1) - 2 v_1 = (-2, 0, 0.8, -0.6)$. Step 2 works on rows 2 to 4: $x = (0, 0.8, -0.6)$, $\alpha = -1$, $x - \alpha e_1 = (1, 0.8, -0.6)$, so $v_2 = (0, 1, 0.8, -0.6) = (e_2, q_2)$ in the full coordinates, and $\beta_2 = 1$. The triangular factor is $\begin{pmatrix} -5 & -2 \\ 0 & -1 \end{pmatrix} = -R$.
:::

::: solution exr:qrl-hessenberg-rq
1. $G_1^{\mathsf T}$ acting from the right replaces the columns 1 and 2 of $R$ by combinations of them. Column 2 of $R$ is nonzero in rows 1 and 2, and column 1 only in row 1. So the new columns 1 and 2 are nonzero at most in rows 1 and 2, and only $(2, 1)$ is below the diagonal.
2. Assume that $R G_1^{\mathsf T} \cdots G_{k - 1}^{\mathsf T}$ is upper triangular except for the entries $(i + 1, i)$ with $i < k$. The rotation $G_k^{\mathsf T}$ combines the columns $k$ and $k + 1$. Column $k + 1$ has not been touched yet, so it is zero below row $k + 1$. Column $k$ is zero below row $k$, because the earlier rotations made nonzeros only at $(i + 1, i)$ for $i < k$. So the new columns are zero below row $k + 1$, and the new nonzero below the diagonal is at most $(k + 1, k)$.
3. $R = Q^{\mathsf T} H$, so $R Q = Q^{\mathsf T} H Q$, which is similar to $H$.
:::

::: solution exr:qrl-lean-rotation
After `Matrix.mem_orthogonalGroup_iff` the goal is $A \cdot \operatorname{star} A = 1$. Over $\mathbb{R}$ the star is the transpose, `Matrix.transpose_fin_two` writes the transpose of a matrix of order 2, and `Matrix.mul_fin_two` writes the product. Then the four entries are $c^{2} + s^{2} = 1$, $c s - s c = 0$, $s c - c s = 0$ and $s^{2} + c^{2} = 1$. The off-diagonal ones are closed by `simp` with ring arithmetic, and the diagonal ones by the hypothesis.

```lean
import Mathlib

theorem rotation_mem_orthogonalGroup (c s : ℝ) (h : c ^ 2 + s ^ 2 = 1) :
    !![c, -s; s, c] ∈ Matrix.orthogonalGroup (Fin 2) ℝ := by
  rw [Matrix.mem_orthogonalGroup_iff, Matrix.star_eq_conjTranspose,
    Matrix.conjTranspose_eq_transpose_of_trivial, Matrix.transpose_fin_two, Matrix.mul_fin_two]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> linear_combination h
```
:::

::: solution exr:qrl-wy-two
1. $H_1 H_2 = I - \beta_1 v_1 v_1^{\mathsf T} - \beta_2 v_2 v_2^{\mathsf T} + \beta_1 \beta_2 (v_1^{\mathsf T} v_2) v_1 v_2^{\mathsf T}$. This is $I - Y T Y^{\mathsf T}$ with
$$ T = \begin{pmatrix} \beta_1 & -\beta_1 \beta_2 v_1^{\mathsf T} v_2 \\ 0 & \beta_2 \end{pmatrix} , $$
which is @eq:qrl-wy for $k = 2$.
2. $W = Y T = [\beta_1 v_1 \;\; \beta_2 v_2 - \beta_1 \beta_2 (v_1^{\mathsf T} v_2) v_1]$.
3. $v_1^{\mathsf T} v_2 = 1$, so $T = \begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix}$. Directly, $H_2 e_1 = e_1$ and $H_1 e_1 = e_1 - v_1 = (0, -1, 0)$. By the formula, $Y^{\mathsf T} e_1 = (1, 0)$, $T (1, 0) = (1, 0)$, $Y (1, 0) = v_1$, and $e_1 - v_1 = (0, -1, 0)$.
:::

::: solution exr:qrl-rotation-error
1. $\hat{y}_1 = (c x_1 (1 + \delta_1) + s x_2 (1 + \delta_2))(1 + \delta_3)$ with $\lvert \delta_i \rvert \le u$. So $\hat{y}_1 - y_1 = c x_1 \theta_2 + s x_2 \theta_2'$ with $\lvert \theta_2 \rvert, \lvert \theta_2' \rvert \le \gamma_2$, by @lem:bks-gamma-rules. The same holds for $\hat{y}_2$.
2. By the Cauchy-Schwarz inequality $\lvert c \rvert \lvert x_1 \rvert + \lvert s \rvert \lvert x_2 \rvert \le \sqrt{c^{2} + s^{2}} \lVert x \rVert_2 = \lVert x \rVert_2$, so each $\lvert f_i \rvert \le \gamma_2 \lVert x \rVert_2$ and $\lVert f \rVert_2 \le \sqrt{2} \gamma_2 \lVert x \rVert_2$.
3. Write the computed $\hat{c} = c (1 + \epsilon_1)$ and $\hat{s} = s (1 + \epsilon_2)$ with $c^{2} + s^{2} = 1$ exactly and $\lvert \epsilon_i \rvert$ a small multiple of $u$. The relative errors of $\hat{c}$ and $\hat{s}$ join the $\delta_i$, and the bound becomes $\tilde{\gamma}_1 \lVert x \rVert_2$ with a larger constant.
:::

::: solution exr:qrl-padded-q
1. $v^{\mathsf T} v = 1 + \lVert q \rVert_2^{2} = 2$, so $P = I - 2 v v^{\mathsf T}/(v^{\mathsf T} v)$.
2. $v^{\mathsf T} e_1 = 1$, so $P e_1 = e_1 - v = (0, -q)$. For $(0, z)$, $v^{\mathsf T} (0, z) = q^{\mathsf T} z$, so $P (0, z) = (0, z) - (q^{\mathsf T} z)(1, q) = (-q^{\mathsf T} z, z - q q^{\mathsf T} z)$.
3. In exact arithmetic $\tilde{A} = \tilde{Q} [-R; 0]$, so the first $n$ columns of $\tilde{Q}$ are $\tilde{A} (-R)^{-1} = (0, -A R^{-1}) = (0, -Q)$. For $n = 1$ this is part 2: $\tilde{Q} e_1 = P e_1 = (0, -q)$.
:::

::: solution exr:qrl-kappa-squared
1. $A^{\mathsf T} b = (1, 0)$ and $A^{\mathsf T} A = \operatorname{diag}(1, \varepsilon^{2})$, so $x = (1, 0)$, $A x = (1, 0, 0)$ and $r = (0, 0, 1)$. The singular values are 1 and $\varepsilon$, so $\kappa_2(A) = 1/\varepsilon$, and $\tan \theta = \lVert r \rVert_2 / \lVert A x \rVert_2 = 1$.
2. The columns of $A + E$ are $(1, 0, 0)$ and $(0, \varepsilon, \delta)$, which are orthogonal. So $x_1 = 1$ and $x_2 = (0, \varepsilon, \delta)^{\mathsf T} b / (\varepsilon^{2} + \delta^{2}) = \delta / (\varepsilon^{2} + \delta^{2})$.
3. $\lVert \delta x \rVert_2 / \lVert x \rVert_2 = \delta / (\varepsilon^{2} + \delta^{2}) = \delta / \varepsilon^{2} + O(\delta^{3})$. With $\lVert E \rVert_2 / \lVert A \rVert_2 = \delta$ and $\kappa^{2} \tan \theta = 1/\varepsilon^{2}$ this is the claim. In @eq:qrl-ls-first-order, $E x = 0$ and $E^{\mathsf T} r = (0, \delta)$, so $\delta x = (A^{\mathsf T} A)^{-1} (0, \delta) = (0, \delta/\varepsilon^{2})$: only the term with $r$ is present.
:::

::: solution exr:qrl-augmented-scaling
1. The eigenvalues are $\alpha$ and $\lambda_i^{\pm}$. Since $\lambda_i^{+} \lambda_i^{-} = -\sigma_i^{2}$ and $\lambda_i^{+} + \lambda_i^{-} = \alpha$, $\lvert \lambda_i^{-} \rvert = \sqrt{\alpha^{2}/4 + \sigma_i^{2}} - \alpha/2$ grows with $\sigma_i$, and $\lambda_i^{+} > \alpha$. So the least size is $\min(\alpha, \lvert \lambda_n^{-} \rvert)$, and the largest is $\lambda_1^{+}$, which exceeds $\lvert \lambda_1^{-} \rvert = \lambda_1^{+} - \alpha$.
2. For $\alpha = \sigma_n/\sqrt{2}$, $\sigma_n^{2} = 2 \alpha^{2}$ and $\lvert \lambda_n^{-} \rvert = \sqrt{\alpha^{2}/4 + 2 \alpha^{2}} - \alpha/2 = \tfrac32 \alpha - \tfrac12 \alpha = \alpha$. So $\kappa_2(K_\alpha) = \lambda_1^{+}/\alpha = \tfrac12 + \sqrt{\tfrac14 + \sigma_1^{2}/\alpha^{2}} = \tfrac12 + \sqrt{\tfrac14 + 2 \kappa^{2}}$. Since $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$, this is at most $1 + \sqrt{2} \kappa$.
3. $\lambda_1^{+} = \tfrac12 + \sqrt{\tfrac54} \approx 1.618$, and $\lvert \lambda_n^{-} \rvert = \sigma_n^{2} / (\sqrt{\tfrac14 + \sigma_n^{2}} + \tfrac12) \le \sigma_n^{2} \le 1 = \alpha$. So $\kappa_2(K_1) \ge 1.618/\sigma_n^{2} = 1.618 \kappa^{2}$.
:::

::: solution exr:qrl-kahan-singular
1. This is the computation in the proof of @prop:qrl-kahan, with $n$ replaced by $j$: column $j$ of $U^{-1}$ solves $U w = e_j$, which involves only the first $j$ rows and columns.
2. The entry $(i, j)$ of $K^{-1} = U^{-1} D^{-1}$ is $(U^{-1})_{ij} s^{1 - j}$. For $j = i$ it is $s^{1 - i} \le s^{1 - n}$, and for $j > i$ it is $c (1 + c)^{j - i - 1} s^{1 - j} \le (1 + c)^{n - 1} s^{1 - n}$. So $\lVert K^{-1} \rVert_2 \le \lVert K^{-1} \rVert_F \le n (1 + c)^{n - 1} s^{1 - n}$, and $\sigma_n = 1/\lVert K^{-1} \rVert_2 \ge s^{n - 1}/(n (1 + c)^{n - 1})$.
3. With $\lvert r_{nn} \rvert = s^{n - 1}$, part 2 gives the upper bound and part 3 of @prop:qrl-kahan the lower one. For $\theta = 1.2$, $c = 0.3624$, and the bounds are $c (1 + c)^{48} = 1.0 \cdot 10^{6}$ and $50 (1 + c)^{49} = 1.9 \cdot 10^{8}$. The value $2.0 \cdot 10^{6}$ is near the lower bound.
:::

::: solution exr:qrl-lauchli
1. $A^{\mathsf T} A = \mathbf{1} \mathbf{1}^{\mathsf T} + \varepsilon^{2} I$, with $\mathbf{1} = (1, 1, 1)$. Its eigenvalues are $3 + \varepsilon^{2}$, for $\mathbf{1}$, and $\varepsilon^{2}$ twice, for the vectors orthogonal to $\mathbf{1}$. The singular values of $A$ are their square roots, so $\kappa_2(A) = \sqrt{3 + \varepsilon^{2}}/\varepsilon$.
2. The diagonal entries $1 + \varepsilon^{2}$ round to 1, and the other entries are 1. The computed matrix is $\mathbf{1} \mathbf{1}^{\mathsf T}$, of rank 1.
3. Both methods give $r_{11} = 1$ and $\hat{q}_1 = (1, \varepsilon, 0, 0)$, then $r_{12} = 1$, $w = (0, -\varepsilon, \varepsilon, 0)$ and $\hat{q}_2 = (0, -1, 1, 0)/\sqrt{2}$. So $\hat{q}_1^{\mathsf T} \hat{q}_2 = -\varepsilon/\sqrt{2}$ for both. For column 3, both compute $r_{13} = 1$. Classical Gram-Schmidt computes $r_{23} = \hat{q}_2^{\mathsf T} a_3 = 0$, so $w = (0, -\varepsilon, 0, \varepsilon)$ and $\hat{q}_3 = (0, -1, 0, 1)/\sqrt{2}$, with $\hat{q}_2^{\mathsf T} \hat{q}_3 = \tfrac12$. Modified Gram-Schmidt computes $r_{23}$ from $w = a_3 - \hat{q}_1 = (0, -\varepsilon, 0, \varepsilon)$, so $r_{23} = \varepsilon/\sqrt{2}$, $w = (0, -\tfrac{\varepsilon}{2}, -\tfrac{\varepsilon}{2}, \varepsilon)$ and $\hat{q}_3 = (0, -1, -1, 2)/\sqrt{6}$, with $\hat{q}_2^{\mathsf T} \hat{q}_3 = 0$. The diagonal of $\hat{R}$ is $1$, $\sqrt{2} \varepsilon$, $\sqrt{2} \varepsilon$ for the classical method and $1$, $\sqrt{2} \varepsilon$, $\sqrt{3/2} \, \varepsilon$ for the modified method.
:::

::: solution exr:qrl-orthogonality-compute
The test `TestOrthogonality` of the package `qr` does part 1. It prints, for example, $8.7 \cdot 10^{-7}$, $1.7 \cdot 10^{-11}$, $6.9 \cdot 10^{-16}$ and $7.2 \cdot 10^{-16}$ for $\kappa = 10^{6}$.

1. The classical method follows $u \kappa^{2}$ up to $\kappa = 10^{7}$ and is of order 1 from $10^{9}$ on. The modified method follows $u \kappa$ over the whole range. The other two stay below $10^{-15}$.
2. A fit of $\log_{10}$ of the loss against $\log_{10} \kappa$ over $\kappa \le 10^{7}$ gives a slope near 2 for the classical method. Over the whole range the modified method gives a slope near 1, with scatter from one matrix to the next.
3. Modified Gram-Schmidt run twice also keeps the loss near $u$: the second pass removes the components along earlier columns that the first pass left, as for the classical method. It costs as much as classical Gram-Schmidt run twice and has less parallelism.
:::
