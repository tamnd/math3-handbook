---
title: Incomplete factorizations
---

Chapter 8 factored a sparse matrix exactly and fought the fill with good orderings. An incomplete factorization gives up exactness instead. It computes $L$ and $U$ on a prescribed pattern and drops every entry that falls outside it. The result $M = L U$ is cheap to apply and close to $A$ where $A$ is large.

## Factorization on a pattern

::: definition def:pcd-ilu0 (Incomplete LU on a pattern)
Let $\mathcal{S}$ be a set of positions $(i, j)$ that contains the diagonal. An **incomplete LU factorization** of $A$ on $\mathcal{S}$ is a unit lower triangular $L$ and an upper triangular $U$ with $l_{ij} = u_{ij} = 0$ for $(i, j) \notin \mathcal{S}$ and $(L U)_{ij} = a_{ij}$ for $(i, j) \in \mathcal{S}$. For $\mathcal{S}$ the pattern of $A$ with the diagonal it is called ILU(0).
:::

::: lean def:pcd-ilu0
:::

So $A = L U - R$, where the remainder $R$ is zero on $\mathcal{S}$. When $A$ and $\mathcal{S}$ are symmetric and the factorization exists with a positive diagonal $D$ of $U$, then $U = D L^{\mathsf T}$ by uniqueness, and $M = (L D^{1/2})(L D^{1/2})^{\mathsf T}$. This is the **incomplete Cholesky factorization**, IC(0) for the pattern of $A$. It stores no more than $A$, and a solve with $M$ is one forward and one back substitution.

The factors come from Gaussian elimination that skips every update outside $\mathcal{S}$. The row form below, the IKJ order, finishes row $i$ of $L$ and $U$ before it starts row $i + 1$.

::: algorithm alg:pcd-ic0 (IC(0) and ILU(0) in the IKJ order)
1. for $i = 2, \dots, n$
2. | for $k = 1, \dots, i - 1$ with $(i, k) \in \mathcal{S}$, in increasing order
3. | | $a_{ik} \leftarrow a_{ik} / a_{kk}$
4. | | for $j = k + 1, \dots, n$ with $(i, j) \in \mathcal{S}$: $\ a_{ij} \leftarrow a_{ij} - a_{ik} a_{kj}$
5. $L$ is the strict lower part with a unit diagonal, $U$ the upper part
:::

Each update in line 4 subtracts one term $l_{ik} u_{kj}$ of $(L U)_{ij}$, and every such term with $(i, j) \in \mathcal{S}$ and $u_{kj} \ne 0$ is subtracted. So $(L U)_{ij} = a_{ij}$ on $\mathcal{S}$. On the model problem $\mathcal{S}$ has five diagonals, and IC(0) gives the counts of @fig:pcd-opening.

Gustafsson's modified incomplete Cholesky factorization does not throw the skipped updates away [@gustafsson1978].

::: algorithm alg:pcd-mic (Modified incomplete Cholesky)
1. as @alg:pcd-ic0, but in line 4 run over all $j > k$ with $u_{kj} \ne 0$
2. | if $(i, j) \in \mathcal{S}$: $\ a_{ij} \leftarrow a_{ij} - a_{ik} a_{kj}$
3. | else: $\ a_{ii} \leftarrow a_{ii} - a_{ik} a_{kj}$
:::

Every dropped entry now goes to the diagonal of its row, so each row of $R$ sums to zero, and $L U e = A e$ for the vector $e$ of ones. This is **modified incomplete Cholesky**, MIC. The smooth eigenvectors that make CG slow are almost constant on a few neighbouring points, so a factor that is exact on constants treats them well.

## Existence for M-matrices

For a general symmetric positive definite matrix a pivot can be negative. Take
$$ A = \begin{pmatrix} 3 & -2 & 0 & 2 \\ -2 & 3 & -2 & 0 \\ 0 & -2 & 3 & -2 \\ 2 & 0 & -2 & 3 \end{pmatrix} , $$ {#eq:pcd-breakdown}
whose eigenvalues are $3 \pm 2 \sqrt{2} > 0$. IC(0) drops the fill $4/3$ at the positions $(2, 4)$ and $(4, 2)$, and its pivots are $3$, $5/3$, $3/5$ and $-5$. So $M = L U$ is not positive definite, and the square root of IC(0) fails. Meijerink and van der Vorst found the class where this cannot happen [@meijerink1977].

::: theorem thm:pcd-meijerink (Meijerink and van der Vorst) {lean="none: the proof is an induction over the steps of incomplete elimination with the M-matrix facts of thm:cit-m-matrix, which are also not stated"}
Let $A$ be an M-matrix (@def:cit-m-matrix) and let $\mathcal{S}$ contain the diagonal. Then the incomplete LU factorization of $A$ on $\mathcal{S}$ exists, its pivots $u_{kk}$ are positive, and $L$ and $U$ are M-matrices. Moreover $A = L U - R$ with $R \ge 0$ is a regular splitting, so $\rho((L U)^{-1} R) < 1$. If $A$ is symmetric and $\mathcal{S}$ is symmetric, IC on $\mathcal{S}$ exists.
:::

::: proof
Two facts about a Z-matrix come from the forms of @thm:cit-m-matrix. First, a Z-matrix $B \ge S$ with $S$ an M-matrix is an M-matrix. Indeed, take $x > 0$ with $S x > 0$ (form 3); then $B x \ge S x > 0$. Second, the Schur complement of an M-matrix is an M-matrix. Write $S = \begin{pmatrix} a & u^{\mathsf T} \\ v & C \end{pmatrix}$ with $a > 0$ and $u, v \le 0$. The off-diagonal entries of $C - v u^{\mathsf T} / a$ are at most those of $C$, so it is a Z-matrix. Its inverse is the trailing block of $S^{-1} \ge 0$, so it is an M-matrix by form 2.

Now eliminate column by column, which gives the same factors as @alg:pcd-ic0, since an entry $(i, j)$ is not used before step $\min(i, j)$. Let $S_1 = A$. At step $k$, the current Schur complement $S_k$ is an M-matrix. Set to zero the entries of its first row and column whose positions lie outside $\mathcal{S}$. These are off-diagonal and at most zero, so the result is $\tilde{S}_k = S_k + R_k$ with $R_k \ge 0$. By the first fact $\tilde{S}_k$ is an M-matrix, so its diagonal is positive. Its first row is row $k$ of $U$, with the pivot $u_{kk} > 0$. Its first column divided by $u_{kk}$ is column $k$ of $L$. Both are at most zero off the diagonal. Then $S_{k + 1}$ is the Schur complement of $\tilde{S}_k$, an M-matrix by the second fact.

So $L U = A + R$, where $R \ge 0$ collects the $R_k$. A triangular Z-matrix with a positive diagonal is $D(I - N)$ with $N \ge 0$ nilpotent, and its inverse $(I + N + \dots + N^{n - 1}) D^{-1}$ is nonnegative. So $L^{-1}, U^{-1} \ge 0$ and $(L U)^{-1} \ge 0$. The splitting $A = L U - R$ is regular, and $A^{-1} \ge 0$, so @thm:cit-regular-splitting gives $\rho((L U)^{-1} R) < 1$. In the symmetric case $U = D L^{\mathsf T}$ with $D > 0$.
:::

The 5-point matrix is an M-matrix (@prop:cit-five-point-m), so IC(0) and every incomplete factorization of it exist. The matrix @eq:pcd-breakdown has the positive entries $a_{14} = a_{41} = 2$, so it is not a Z-matrix.

## Levels of fill and drop tolerances

A larger pattern gives a better $M$ at a higher cost. The classical way to grow $\mathcal{S}$ counts how indirect each fill entry is.

::: definition def:pcd-ilu-level (Level of fill) {lean="none: a definition through the steps of elimination, written as an update rule in pseudocode"}
The **level of fill** $\operatorname{lev}_{ij}$ is defined as follows. Give each nonzero entry and each diagonal entry of $A$ the level 0 and every other position the level $\infty$. When elimination updates $a_{ij}$ with $a_{ik} a_{kj}$, set $\operatorname{lev}_{ij} \leftarrow \min(\operatorname{lev}_{ij}, \operatorname{lev}_{ik} + \operatorname{lev}_{kj} + 1)$. ILU($p$) keeps the positions with level at most $p$.
:::

The level is a graph distance. A fill entry made from two entries of $A$ has level 1. In general $\operatorname{lev}_{ij}$ is the least number of inner vertices on a fill path from $i$ to $j$ in the sense of @thm:spm-fill-path. So ILU($p$) keeps the fill paths with at most $p$ inner vertices, and ILU($\infty$) is exact LU. @fig:pcd-ilu-pattern shows the factors for the $8 \times 8$ grid. With the unit diagonal, $L$ has 176, 225 and 267 nonzeros for levels 0, 1 and 2, against 519 for the exact factor. Level 0 is the lower triangle of $A$.

::: figure fig:pcd-ilu-pattern {fig=c3-pcd-ilu-pattern width=0.95}
The patterns of $L + U$ for the 5-point matrix of the $8 \times 8$ grid, $n = 64$: ILU(0), ILU(1), ILU(2) and the exact factors. $L$ has 176, 225, 267 and 519 nonzeros. Levels 1 and 2 each add one diagonal to $L$, at the offsets 7 and 6, and its mirror to $U$.
:::

Levels look only at the pattern, not at the size of the entries. For matrices far from diagonally dominant, small entries may be kept and large ones dropped. The threshold method ILUT drops by size [@saad2003].

::: algorithm alg:pcd-ilu (ILU(0), ILU($p$) and ILUT)
1. for $i = 1, \dots, n$: $\ w \leftarrow$ row $i$ of $A$, and $\tau_i \leftarrow \tau \lVert a_i \rVert_2$ for ILUT
2. | for each $k < i$ with $w_k \ne 0$, in increasing order
3. | | $w_k \leftarrow w_k / u_{kk}$; for ILUT, if $\lvert w_k \rvert < \tau_i$, set $w_k \leftarrow 0$ and go to the next $k$
4. | | $w_j \leftarrow w_j - w_k u_{kj}$ for $j > k$, where ILU($p$) keeps a new fill entry only if its level is at most $p$
5. | for ILUT, drop each $w_j$ with $j \ne i$ and $\lvert w_j \rvert < \tau_i$
6. | row $i$ of $L$ is $w_j$ for $j < i$, row $i$ of $U$ is $w_j$ for $j \ge i$
:::

Saad's ILUT also keeps at most a given number of entries in each row. Our program uses the tolerance only. @fig:pcd-ilut runs GMRES with right preconditioning on the convection-diffusion matrix of @fig:pcd-flexible. The fill ratio counts the stored entries of $L$ and $U$ over those of $A$. ILU(0), ILU(1) and ILU(2) need 15, 10 and 9 steps. ILUT runs from 13 steps at $\tau = 3 \times 10^{-2}$ to 4 steps at $\tau = 10^{-4}$ with fill 4.47. At $\tau = 0.1$ it keeps a fill ratio of 0.205 and needs 68 steps, as many as no preconditioner.

::: figure fig:pcd-ilut {fig=c3-pcd-ilut width=0.85}
GMRES steps to $10^{-8}$ against the fill ratio. ILU(0), ILU(1) and ILU(2) need 15, 10 and 9 steps, and ILUT with $\tau$ from $3 \times 10^{-2}$ to $10^{-4}$ needs 13, 13, 9, 6 and 4. Without a preconditioner GMRES needs 68 steps.
:::

## How the condition number grows

@fig:pcd-kappa-h shows $\kappa(M^{-1} A)$ on the $m \times m$ grid for $m = 7, 15, 31, 63$. Without a preconditioner $\kappa$ grows by about 4 when $h$ halves, as $h^{-2}$. For IC(0) the ratios are 3.24, 3.76 and 3.94, so IC(0) lowers the constant and keeps the order $h^{-2}$. For MIC they are about 2. At $m = 63$, $\kappa$ is 1659.38, 147.53 and 19.58. Gustafsson proved the order $h^{-1}$ for a small change of the diagonal.

::: theorem thm:pcd-mic (Gustafsson) {lean="none: the statement has a constant independent of h over a family of grids and cites the proof in the literature, and the general case has a smooth coefficient that the text does not make precise"}
Let $A$ be the 5-point matrix of the model problem and $c > 0$ fixed. Let $M$ be the MIC factorization of $A + c h^{2} \operatorname{diag}(A)$. Then $\kappa(M^{-1} A) \le C h^{-1}$ with $C$ independent of $h$. More generally this holds for the 5-point discretizations of $-\nabla \cdot (a \nabla u)$ with a smooth $a > 0$ [@gustafsson1978].
:::

We state this without proof. Our program uses $c = 0$. In our runs this also shows the order $h^{-1}$ (@fig:pcd-kappa-h). By @prop:cgm-steps, $\kappa = O(h^{-1})$ means $O(h^{-1/2})$ steps against $O(h^{-1})$ for IC(0).

::: figure fig:pcd-kappa-h {fig=c3-pcd-kappa-h width=0.85}
$\kappa(M^{-1} A)$ against $1/h$ on log scales for the model problem with no preconditioner, IC(0), MIC and SSOR at $\omega_{\mathrm{opt}}$. The first two have slope near 2, the last two near 1. At $m = 63$ the values are 1659.38, 147.53, 19.58 and 16.20.
:::

## Incomplete Cholesky in C1 {#sec:pcd-link-c1 link=C1}

C1 met IC(0) on the model problem (@fig:itm-preconditioning) and computed its diagonal by a recurrence that tends to $\sqrt{2 + \sqrt{2}}$. The positivity of those pivots is the special case of @thm:pcd-meijerink for the 5-point matrix. C1 counted 52 steps against 119 for $m = 64$, and here we count 51 against 118 for $m = 63$. @thm:pcd-mic explains its remark that MIC improves the order.

::: check chk:pcd-incomplete
1. What is the level of the fill entry made from two entries of $A$?
2. Why does MIC keep $L U e = A e$?
3. Why does @thm:pcd-meijerink not apply to the matrix @eq:pcd-breakdown?
:::
