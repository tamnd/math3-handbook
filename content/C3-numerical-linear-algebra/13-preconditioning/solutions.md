---
title: Solutions
---

## Check yourself

::: answer chk:pcd-opening
1. $M = 4I$, so $z_k = r_k / 4$. The factor $1/4$ cancels in $\beta_k$ and is undone in $\alpha_k$, so $x_k$ is the same.
2. $\sqrt{103.1 / 9.96} \approx 3.2$.
3. A solve with $M = A$ is the problem we started with.
:::

::: answer chk:pcd-forms
1. In $\langle x, y \rangle = x^{\mathsf T} M^{-1} y$, by @prop:pcd-pcg.
2. Right preconditioning (@prop:pcd-left-right-norms).
3. The vectors $z_j = M_j^{-1} v_j$. With a fixed $M$, one more solve gives $x_k = M^{-1} V_k y_k$.
:::

::: answer chk:pcd-equivalence
1. $\kappa(M^{-1} A) \le 4 / 0.5 = 8$.
2. The $2 \times 2$ principal submatrix with rows $i$ and $j$ is positive definite, so $\hat{a}_{ij}^{2} < \hat{a}_{ii} \hat{a}_{jj} = 1$.
3. Take $S$ diagonal and positive. The diagonal of $S T S$ is $S^{2} D_T$, so $(S^{2} D_T)^{-1/2} S T S (S^{2} D_T)^{-1/2} = D_T^{-1/2} T D_T^{-1/2}$.
:::

::: answer chk:pcd-incomplete
1. Level $0 + 0 + 1 = 1$.
2. Each dropped update goes to the diagonal of its own row, so every row of $R$ sums to zero and $R e = 0$.
3. It is not a Z-matrix: $a_{14} = 2 > 0$.
:::

::: answer chk:pcd-splitting
1. $\check{L}$ of @eq:pcd-ssor-factor.
2. In the disc of radius $0.5^{3} = 0.125$ about 1.
3. $\lVert A M - I \rVert_F^{2}$ is a sum of one term for each column, and the term for column $j$ depends only on $m_j$.
:::

::: answer chk:pcd-saddle
1. $m = 8$. The block factorization is a congruence of $K$ with $\operatorname{diag}(A, -S)$, and Sylvester's law of inertia counts $m$ negative eigenvalues.
2. $\varphi / (\varphi - 1) = \varphi^{2} \approx 2.618$ with $\varphi = (1 + \sqrt{5})/2$, since $\varphi - 1 = 1/\varphi$.
3. $S$ needs $m$ solves with $A$ and is a dense $m \times m$ matrix. That costs as much as the solve itself.
:::

::: answer chk:pcd-next
1. A global exchange of information in every step, which makes the bound on $\kappa$ independent of the number of subdomains.
2. It is a fixed linear map, symmetric positive definite when the smoothing is symmetric and convergent.
3. Jacobi, the polynomial preconditioners and the sparse approximate inverses.
:::

## Solutions

::: solution exr:pcd-pcg-hand
1. $z_0 = (1/4, 2/3)$, $r_0^{\mathsf T} z_0 = 19/12$, $A p_0 = (5/3, 9/4)$ and $p_0^{\mathsf T} A p_0 = 23/12$, so $\alpha_0 = 19/23$. PCG ends in $n = 2$ steps, so $x_2 = A^{-1} b = (1/11, 7/11)$.
2. $r_1 = b - \alpha_0 A p_0 = (-26/69, 13/92)$, and $r_0^{\mathsf T} M^{-1} r_1 = -26/276 + 26/276 = 0$.
:::

::: solution exr:pcd-scaling-2x2
The eigenvalues of $A$ are $(101 \pm \sqrt{9805})/2$, that is, 100.0101 and 0.9899, so $\kappa(A) \approx 101.03$. The scaled matrix has unit diagonal and the off-diagonal entry $1/10$, with eigenvalues 1.1 and 0.9, so $\kappa = 11/9$. With $q = 2$ the theorem gives only $\kappa(E A E) \ge 0.611$, which says less than $\kappa \ge 1$. In fact equal diagonal entries are optimal for a $2 \times 2$ matrix. For a $2 \times 2$ SPD matrix, $\kappa + 1/\kappa + 2 = \operatorname{tr}^{2} / \det$, so $\kappa$ grows with $\operatorname{tr}^{2} / \det$. The determinant of $E A E$ is fixed up to the factor $e_1^{2} e_2^{2}$, and the trace $a_{11} e_1^{2} + a_{22} e_2^{2}$ is least for a fixed product when the two terms are equal.
:::

::: solution exr:pcd-ic0-tridiagonal
Step $k$ of elimination changes only the entry $(k + 1, k + 1)$, through $l_{k + 1, k} u_{k, k + 1}$. Both positions lie in the pattern, so no update is skipped. So IC(0) equals the exact factorization, which for a symmetric positive definite matrix is Cholesky. No position fills.
:::

::: solution exr:pcd-breakdown
Row 2: $l_{21} = -2/3$, $u_{22} = 3 - 4/3 = 5/3$, and the fill $4/3$ at $(2, 4)$ is dropped. Row 3: $l_{32} = -6/5$, $u_{33} = 3 - 12/5 = 3/5$, $u_{34} = -2$. Row 4: $l_{41} = 2/3$, the fill $4/3$ at $(4, 2)$ is dropped, the diagonal becomes $3 - 4/3 = 5/3$, then $l_{43} = -10/3$ and $u_{44} = 5/3 - 20/3 = -5$. For $v = (1, \sqrt{2}, 1, 0)$, $A v = (3 - 2\sqrt{2}, 3\sqrt{2} - 4, 3 - 2\sqrt{2}, 0) = (3 - 2\sqrt{2}) v$.
:::

::: solution exr:pcd-three-eigenvalues
$K$ has the rows $(1, 0, 1)$, $(0, 1, 0)$ and $(1, 0, 0)$, $S = B A^{-1} B^{\mathsf T} = 1$ and $P = I$. The second coordinate splits off with eigenvalue 1 and eigenvector $(0, 1, 0)$, which spans the null space of $B$. The first and third coordinates give $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, with $\lambda^{2} - \lambda - 1 = 0$.
:::

::: solution exr:pcd-left-right
1. $\lVert r_k \rVert \le \lVert M \rVert \lVert M^{-1} r_k \rVert \le \lVert M \rVert \epsilon \lVert M^{-1} b \rVert \le \lVert M \rVert \lVert M^{-1} \rVert \epsilon \lVert b \rVert$.
2. Both iterates are $x = t M^{-1} b = t (1, 1/2)$. Right preconditioning minimizes $(1 - t)^{2} + (1 - t/2)^{2}$, so $t = 6/5$. Left preconditioning minimizes $(1 - t)^{2} + (1 - t/2)^{2} / 4$, so $t = 18/17$.
:::

::: solution exr:pcd-neumann
$B = D^{1/2} (I - D^{-1} A) D^{-1/2}$ is similar to $I - D^{-1} A$. Row $i$ of that matrix has the absolute sum $\sum_{j \ne i} \lvert a_{ij} \rvert / a_{ii} < 1$, so $\rho(B) \le \lVert I - D^{-1} A \rVert_\infty < 1$. For $k = 2$, $p_2 = I + B = 2I - D^{-1/2} A D^{-1/2}$, and as a preconditioner for $A$ this is $M^{-1} = 2 D^{-1} - D^{-1} A D^{-1}$.
:::

::: solution exr:pcd-spai-columns
The proof is that of @prop:pcd-spai-columns. For the tridiagonal matrix, $J_j = \{ j - 1, j, j + 1 \}$ and $I_j = \{ j - 2, \dots, j + 2 \}$, so each problem is $5 \times 3$.
:::

::: solution exr:pcd-split-symmetric
$(C^{-1} A C^{-\mathsf T})^{\mathsf T} = C^{-1} A^{\mathsf T} C^{-\mathsf T}$ is the same matrix, and $x^{\mathsf T} C^{-1} A C^{-\mathsf T} x = y^{\mathsf T} A y > 0$ for $y = C^{-\mathsf T} x \ne 0$. For $M = \operatorname{diag}(1, 2)$ and $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, $M^{-1} A$ has the rows $(2, 1)$ and $(1/2, 1)$. Finally $\langle M^{-1} A x, y \rangle_M = x^{\mathsf T} A y = \langle x, M^{-1} A y \rangle_M$.
:::

::: solution exr:pcd-ilu1-diagonal
A level 1 entry at $(i, j)$ comes from $l_{ik} u_{kj}$ with both entries of level 0, so $i$ and $j$ are neighbours of $k$ with larger indices. In the natural order these are $k + 1$ and $k + m$. So the fill is at $(k + m, k + 1)$, at the offset $m - 1$ in $L$. It exists when $k$ is not in the last column or the last row of the grid, which leaves $(m - 1)^{2}$ points. For $m = 8$ that is 49.
:::

::: solution exr:pcd-equivalence-proof
$M^{-1/2} A M^{-1/2}$ is symmetric, so $A x = \lambda M x$ has eigenvectors $x_1, \dots, x_n$ with $x_i^{\mathsf T} M x_j = \delta_{ij}$ and real $\lambda_i$, the eigenvalues of $M^{-1} A$. For $x = \sum c_i x_i$, $x^{\mathsf T} A x = \sum \lambda_i c_i^{2}$ and $x^{\mathsf T} M x = \sum c_i^{2}$. So the quotient lies in $[\lambda_{\min}, \lambda_{\max}]$ and attains both ends.
:::

::: solution exr:pcd-van-der-sluis
The proof is in the text. Positive definiteness gives $\lvert \hat{a}_{ij} \rvert < 1$ and $\lambda_{\min}(B) > 0$. The bound on the nonzeros in a row gives $\lVert \hat{A} \rVert_\infty \le q$.
:::

::: solution exr:pcd-meijerink
Dropping off-diagonal entries keeps strict dominance. Let $S$ be strictly dominant with $a = s_{11} > 0$ and Schur complement entries $t_{ij} = s_{ij} - s_{i1} s_{1j} / a$. Then $t_{ii} - \sum_{j \ne i} \lvert t_{ij} \rvert \ge s_{ii} - \sum_{j \ne i, 1} \lvert s_{ij} \rvert - \lvert s_{i1} \rvert \sum_{j \ne 1} \lvert s_{1j} \rvert / a$. The last sum is less than $a$, so the bound is at least $s_{ii} - \sum_{j \ne i} \lvert s_{ij} \rvert > 0$. For $i \ne j$, $s_{i1} s_{1j} \ge 0$, so $t_{ij} \le s_{ij} \le 0$ and the Schur complement is again a Z-matrix. So every pivot is positive, and the signs of the Z-matrix carry over to $L$ and $U$.
:::

::: solution exr:pcd-saddle-three
The proof is in the text. For $P = \operatorname{diag}(A, -S)$ the second equation of @eq:pcd-saddle-eig becomes $B u = -\lambda S v$. For $\lambda \ne 1$ this gives $1/(\lambda - 1) = -\lambda$, that is, $\lambda^{2} - \lambda + 1 = 0$, with roots $(1 \pm \sqrt{3} i)/2$.
:::

::: solution exr:pcd-mic-order
Take $c = 0$. In MIC, $R = L U - A$ then has nonnegative off-diagonal entries and zero row sums. So $-R$ is a weighted graph Laplacian, $x^{\mathsf T} R x \le 0$, and the eigenvalues of $M^{-1} A$ are at least 1. The row sum condition makes $R$ small on smooth vectors, where $A$ is small too. Gustafsson bounds $-x^{\mathsf T} R x \le C h^{-1} x^{\mathsf T} M x$ with the help of the perturbation, which keeps the pivots from coming too close to the off-diagonal entries. So $\lambda_{\max}(M^{-1} A) \le 1 + C h^{-1}$.
:::

::: solution exr:pcd-survey
Benzi describes factorized approximate inverses, $A^{-1} \approx Z D^{-1} W^{\mathsf T}$, which are applied by products and suit parallel machines. He also describes multilevel ILU methods, which reorder by independent sets and recurse on a Schur complement. They are meant for large unstructured problems where ILU with one level fails.
:::

::: solution exr:pcd-compute
The program gives these counts for $m = 15, 31, 63, 127$: no preconditioner and Jacobi 27, 58, 118, 237; SSOR 16, 23, 34, 49; IC(0) 16, 29, 51, 99; MIC 16, 24, 36, 54. The counts without a preconditioner, with Jacobi and with IC(0) about double as $h$ halves, as $h^{-1}$. SSOR and MIC grow by about 1.5, close to $\sqrt{2}$, as $h^{-1/2}$. This is $\sqrt{\kappa}$ for the slopes of @fig:pcd-kappa-h.
:::

::: solution exr:pcd-lean
```lean
import Mathlib

example : ((1 + Real.sqrt 5) / 2) ^ 2 - (1 + Real.sqrt 5) / 2 - 1 = 0 := by
  have h : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  linear_combination (1 / 4 : ℝ) * h
```
:::
