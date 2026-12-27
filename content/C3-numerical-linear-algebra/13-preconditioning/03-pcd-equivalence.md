---
title: Spectral equivalence and diagonal scaling
---

To bound $\kappa(M^{-1} A)$ we rarely compute eigenvalues. We compare quadratic forms instead, since these are sums over the edges or elements of a mesh and can be bounded term by term.

## Spectral equivalence

::: definition def:pcd-spectral-equivalence (Spectral equivalence)
Let $A$ and $M$ be symmetric positive definite of order $n$. They are **spectrally equivalent** with constants $0 < c_1 \le c_2$ if
$$ c_1 \, x^{\mathsf T} M x \le x^{\mathsf T} A x \le c_2 \, x^{\mathsf T} M x \quad \text{for all } x \in \mathbb{R}^{n} . $$ {#eq:pcd-equivalence}
:::

::: lean def:pcd-spectral-equivalence
:::

For a single pair some constants always exist. The definition earns its name for a family $A_h$, $M_h$ indexed by the mesh width, when $c_1$ and $c_2$ do not depend on $h$.

::: theorem thm:pcd-equivalence (Equivalence bounds the condition number)
If $A$ and $M$ satisfy @eq:pcd-equivalence, then every eigenvalue of $M^{-1} A$ lies in $[c_1, c_2]$, and $\kappa(M^{-1} A) \le c_2 / c_1$. The best constants are $c_1 = \lambda_{\min}(M^{-1} A)$ and $c_2 = \lambda_{\max}(M^{-1} A)$.
:::

::: proof
Factor $M = C C^{\mathsf T}$ and put $\hat{A} = C^{-1} A C^{-\mathsf T}$, which is similar to $M^{-1} A$. For $x \ne 0$ let $y = C^{\mathsf T} x$. Then
$$ \frac{x^{\mathsf T} A x}{x^{\mathsf T} M x} = \frac{y^{\mathsf T} \hat{A} y}{y^{\mathsf T} y} , $$
and $y$ runs over all nonzero vectors as $x$ does. The Rayleigh quotient of the symmetric $\hat{A}$ takes its least value $\lambda_{\min}(\hat{A})$ and its greatest value $\lambda_{\max}(\hat{A})$ at eigenvectors. So @eq:pcd-equivalence holds exactly when $c_1 \le \lambda_{\min}(\hat{A})$ and $\lambda_{\max}(\hat{A}) \le c_2$.
:::

::: lean thm:pcd-equivalence
:::

Example: let $A$ be $h^{2}$ times the 5-point matrix of $-\nabla \cdot (a \nabla u)$ with $a_{\min} \le a(x, y) \le a_{\max}$, with $a$ taken at the midpoint of each edge. Then $x^{\mathsf T} A x$ is a sum of terms $a_e (x_i - x_j)^{2}$ over the edges $e$, plus boundary terms $a_e x_i^{2}$. With $M$ the matrix for $a = 1$, every term compares, and $\kappa(M^{-1} A) \le a_{\max} / a_{\min}$ for every $h$. A fast solver for the Laplacian is then a preconditioner for every such $A$.

Non-example: the incomplete factorizations of @sec:pcd-incomplete are not spectrally equivalent to $A$ uniformly in $h$. Their $\kappa$ grows as $h$ shrinks (@fig:pcd-kappa-h). Multigrid gives uniform constants, and C10 Numerical PDE builds it.

## Diagonal scaling

The cheapest preconditioner is a diagonal $M = D$. For PCG, $D^{-1/2} A D^{-1/2}$ plays the part of $\hat{A}$. When $D = \operatorname{diag}(A)$ this is the Jacobi scaling, and it gives a matrix with unit diagonal. On the model problem it changes nothing, since the diagonal is constant (@pit:itm-jacobi-constant). On a badly scaled matrix it can change everything. Van der Sluis proved that no other diagonal does much better [@vandersluis1969].

::: theorem thm:pcd-van-der-sluis (Van der Sluis) {lean="none: the proof bounds the extreme eigenvalues of the scaled matrix by the number of nonzero entries in a row, and Mathlib has no minimax characterization of the eigenvalues"}
Let $A$ be symmetric positive definite with at most $q$ nonzero entries in each row, and $D = \operatorname{diag}(A)$. Then
$$ \kappa ( D^{-1/2} A D^{-1/2} ) \le q \min_{E} \kappa ( E A E ) , $$ {#eq:pcd-van-der-sluis}
where $E$ runs over the positive diagonal matrices.
:::

::: proof
Let $\hat{A} = D^{-1/2} A D^{-1/2}$, so $\hat{a}_{ii} = 1$. Its $2 \times 2$ principal submatrices are positive definite, so $\hat{a}_{ij}^{2} < \hat{a}_{ii} \hat{a}_{jj} = 1$ for $i \ne j$. A row has at most $q$ nonzero entries, each of size at most 1. So $\lambda_{\max}(\hat{A}) \le \lVert \hat{A} \rVert_\infty \le q$.

Fix a positive diagonal $E$ and let $B = E A E$. Then $\hat{A} = F B F$ with $F = D^{-1/2} E^{-1}$, and $f_{ii} = b_{ii}^{-1/2}$ because $b_{ii} = e_{ii}^{2} a_{ii}$. For $x \ne 0$,
$$ \frac{x^{\mathsf T} \hat{A} x}{x^{\mathsf T} x} = \frac{(F x)^{\mathsf T} B (F x)}{(F x)^{\mathsf T} (F x)} \cdot \frac{\lVert F x \rVert^{2}}{\lVert x \rVert^{2}} \ge \lambda_{\min}(B) \min_i f_{ii}^{2} = \frac{\lambda_{\min}(B)}{\max_i b_{ii}} . $$
Since $b_{ii} = e_i^{\mathsf T} B e_i \le \lambda_{\max}(B)$, this gives $\lambda_{\min}(\hat{A}) \ge 1 / \kappa(B)$. Together, $\kappa(\hat{A}) \le q \kappa(B)$, and $E$ was arbitrary.
:::

For the 5-point matrix $q = 5$, so Jacobi scaling is within a factor 5 of the best diagonal scaling. In fact Jacobi scaling undoes any diagonal scaling exactly. If $A = S T S$ with $S$ diagonal and positive, then $D^{-1/2} A D^{-1/2} = D_T^{-1/2} T D_T^{-1/2}$ with $D_T = \operatorname{diag}(T)$. @fig:pcd-scaling shows this for $T = \operatorname{tridiag}(-1, 2.5, -1)$ of order 50 and $S = \operatorname{diag}(10^{s i / 49})$ for $i = 0, \dots, 49$.

::: figure fig:pcd-scaling {fig=c3-pcd-scaling width=0.85}
The condition number of $S T S$ against the grading $s$, before and after Jacobi scaling. Before, it is 8.92, 457.0, $3.42 \times 10^{4}$, $2.81 \times 10^{6}$ and $2.42 \times 10^{8}$ for $s = 0, \dots, 4$. After, it is 8.9247 for every $s$.
:::

::: pitfall pit:pcd-scaling-not-enough
A small $\kappa$ after scaling does not mean that the problem is well conditioned. The scaled system can still be hard when the ill conditioning comes from the operator, as for the model problem, whose diagonal is already constant. Diagonal scaling removes bad units, not bad geometry.
:::

::: check chk:pcd-equivalence
1. If $0.5 \, x^{\mathsf T} M x \le x^{\mathsf T} A x \le 4 \, x^{\mathsf T} M x$, what bound on $\kappa(M^{-1} A)$ follows?
2. Why is every off-diagonal entry of $D^{-1/2} A D^{-1/2}$ less than 1 in absolute value?
3. Why does Jacobi scaling return the same matrix for $T$ and for $S T S$?
:::
