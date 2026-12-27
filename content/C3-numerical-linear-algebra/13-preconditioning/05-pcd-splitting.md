---
title: Splittings, polynomials and approximate inverses
---

An incomplete factorization is sequential: row $i$ waits for the rows before it. This section collects preconditioners that are built from a splitting of Chapter 9, from a polynomial in $A$, or from a least squares problem for each column, and asks what each costs.

## Jacobi and SSOR

Every convergent splitting $A = M - N$ of Chapter 9 offers its $M$ as a preconditioner. One step of the splitting from $x = 0$ gives $x_1 = M^{-1} b$, and a Krylov method does better than the fixed iteration with the same $M$. Jacobi gives $M = D$, treated in @sec:pcd-equivalence. Gauss-Seidel gives $M = D - L$, which is not symmetric. SSOR (@def:cit-ssor, recalled) gives a symmetric $M$.

::: proposition prop:pcd-ssor-symmetric (The SSOR preconditioner)
Let $A = D - L - L^{\mathsf T}$ be symmetric positive definite, with $D$ diagonal and $L$ strictly lower triangular, and $0 < \omega < 2$. Let
$$ \check{L} = \frac{1}{\sqrt{\omega (2 - \omega)}} (D - \omega L) D^{-1/2} . $$ {#eq:pcd-ssor-factor}
Then the SSOR matrix $M$ of @prop:cit-ssor-split equals $\check{L} \check{L}^{\mathsf T}$, and $\check{L}$ is lower triangular with a positive diagonal and the pattern of the lower triangle of $A$. A solve with $M$ is two triangular solves with no factorization.
:::

::: proof
Multiply: $\check{L} \check{L}^{\mathsf T} = (\omega (2 - \omega))^{-1} (D - \omega L) D^{-1/2} D^{-1/2} (D - \omega L^{\mathsf T})$, which is the $M$ of @prop:cit-ssor-split. The diagonal of $\check{L}$ is $D^{1/2} / \sqrt{\omega(2 - \omega)} > 0$, and its strict lower part is a multiple of $L D^{-1/2}$, which has the pattern of $L$.
:::

::: lean prop:pcd-ssor-symmetric
:::

So the **SSOR preconditioner** looks like IC(0) with a factor that needs no computing. By @prop:cit-ssor-split, recalled, $M$ is positive definite and the eigenvalues of $M^{-1} A$ lie in $(0, 1]$. With $\omega$ near the optimum of SOR, $\kappa(M^{-1} A)$ is of order $h^{-1}$ on the model problem, against $h^{-2}$ for $\omega = 1$ [@axelsson1994]. We state this without proof. In @fig:pcd-kappa-h, SSOR at $\omega_{\mathrm{opt}}$ has $\kappa = 16.20$ at $m = 63$ and ratios near 2. In @fig:pcd-opening it needs 34 steps, the fewest of the five.

## Polynomial preconditioners

A **polynomial preconditioner** is $M^{-1} = p(A)$ for a polynomial $p$ of low degree. It needs only products with $A$, which run well in parallel, and it needs no inner products inside $M^{-1}$.

::: proposition prop:pcd-neumann (Neumann series preconditioner)
Let $A = I - B$ with $\rho(B) < 1$, and $p_k(A) = I + B + \dots + B^{k - 1}$, a polynomial of degree $k - 1$ in $A$. Then $p_k(A) A = I - B^{k}$. Its eigenvalues are $1 - \mu^{k}$ for the eigenvalues $\mu$ of $B$, and they lie in the disc of radius $\rho(B)^{k}$ about 1.
:::

::: proof
The sum telescopes: $(I + B + \dots + B^{k - 1})(I - B) = I - B^{k}$. Since $B = I - A$, $p_k(A)$ is a polynomial in $A$. The eigenvalues of $I - B^{k}$ are $1 - \mu^{k}$, and $\lvert \mu^{k} \rvert \le \rho(B)^{k}$.
:::

::: lean prop:pcd-neumann
:::

After Jacobi scaling, $D^{-1/2} A D^{-1/2} = I - B$, and $\rho(B) < 1$ holds for a strictly diagonally dominant $A$ with a positive diagonal (@exr:pcd-neumann). The Neumann polynomial is good near $\lambda = 1$ only. If the spectrum of $A$ lies in a known interval $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$, the best choice makes $1 - \lambda p(\lambda)$ the scaled Chebyshev polynomial of @eq:cit-chebyshev-p, recalled. Then $\lambda p(\lambda)$ lies within $1 / T_k(\sigma)$ of 1 on the interval.

There is a limit. CG already applies the best polynomial for the actual spectrum. A polynomial preconditioner of degree $k - 1$ makes each outer step cost $k$ products, and the total number of products does not fall below that of CG. What it saves is inner products, which on a parallel machine each need a global sum.

## Sparse approximate inverses

Why approximate $A$ and invert, when one could approximate $A^{-1}$ directly? Then the preconditioner is a sparse matrix, and applying it is one product.

::: definition def:pcd-spai (Sparse approximate inverse)
Let $J$ be a set of positions. The **sparse approximate inverse** of $A$ on $J$, SPAI, is the matrix $M$ that minimizes $\lVert A M - I \rVert_F$ over all $M$ with $m_{ij} = 0$ for $(i, j) \notin J$.
:::

::: lean def:pcd-spai
:::

The Frobenius norm makes the problem fall apart into columns, and this is what makes SPAI parallel [@grote1997].

::: proposition prop:pcd-spai-columns (One least squares problem for each column) {lean="none: the reduction to n small least squares problems needs the restriction of A to the rows I_j and the columns J_j, a long bookkeeping of index sets that is not done here"}
Let $J_j = \{ i : (i, j) \in J \}$ be the allowed rows of column $j$ of $M$, and $I_j$ the rows in which some column $a_t$ of $A$ with $t \in J_j$ is nonzero. Then column $m_j$ of the minimizer has $m_j(J_j) = \hat{m}_j$, where $\hat{m}_j$ minimizes $\lVert A(I_j, J_j) \hat{m} - e_j(I_j) \rVert_2$. The $n$ problems are independent, and each has size $\lvert I_j \rvert \times \lvert J_j \rvert$.
:::

::: proof
$\lVert A M - I \rVert_F^{2} = \sum_j \lVert A m_j - e_j \rVert_2^{2}$, and the $j$th term depends only on $m_j$. So we minimize each term on its own. Since $m_j$ is zero outside $J_j$, $A m_j = \sum_{t \in J_j} m_{tj} a_t$, and this vector is zero outside the rows $I_j$. The rows outside $I_j$ add the constant $\lVert e_j \rVert^{2}$ restricted to those rows, which is 0 or 1. The rows in $I_j$ add $\lVert A(I_j, J_j) m_j(J_j) - e_j(I_j) \rVert_2^{2}$.
:::

::: algorithm alg:pcd-spai (Sparse approximate inverse on a fixed pattern)
1. for $j = 1, \dots, n$, independently
2. | $J_j \leftarrow$ the allowed rows of column $j$, $\ I_j \leftarrow$ the rows where $A(:, J_j)$ is nonzero
3. | solve $\min \lVert A(I_j, J_j) \hat{m} - e_j(I_j) \rVert_2$ by QR
4. | $m_j(J_j) \leftarrow \hat{m}$, and zero elsewhere
:::

Grote and Huckle grow $J_j$ step by step, adding the rows that most reduce the residual of column $j$. We keep $J$ fixed as the pattern of $A$, as in the left half of @fig:pcd-spai. For the $8 \times 8$ grid an interior column $j$ has $\lvert J_j \rvert = 5$ and $\lvert I_j \rvert = 13$. Column 27 of $M$ has $17/61$ on the diagonal and $3/61$ at its four neighbours. Then $\lVert A M - I \rVert_F = 2.013$, against 3.742 for the Jacobi matrix $M = I/4$. The column residuals are 0.155 to 0.286, against 0.354 to 0.5 for Jacobi.

::: figure fig:pcd-spai {fig=c3-pcd-spai width=0.9}
The patterns of the sparse approximate inverse $M$ on the pattern of $A$ (left, 288 nonzeros) and of $A^{-1}$ (right) for the $8 \times 8$ grid. All 4096 entries of $A^{-1}$ are nonzero, and 3756 exceed 1% of its largest entry. Entries below 1% are grey.
:::

@fig:pcd-spai shows the weakness. The inverse of an elliptic operator is a discrete Green's function, dense and slowly decaying, so a sparse $M$ catches only its large part. SPAI works best when $A^{-1}$ decays fast, as for matrices with strong diagonal dominance.

::: check chk:pcd-splitting
1. Which matrix of @prop:pcd-ssor-symmetric plays the part of the IC(0) factor?
2. For $\rho(B) = 0.5$ and $k = 3$, in what disc do the eigenvalues of $p_k(A) A$ lie?
3. Why can the columns of a sparse approximate inverse be computed in parallel?
:::
