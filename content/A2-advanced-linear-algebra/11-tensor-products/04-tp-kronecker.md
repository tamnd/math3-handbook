---
title: Tensor products of maps and the Kronecker product
---

Two linear maps $S : V \to V'$ and $T : W \to W'$ act on the two factors of $V \otimes W$ at once. In coordinates this gives a product of matrices that is not the usual one.

::: proposition prop:tp-map-product (Tensor product of maps)
Let $S : V \to V'$ and $T : W \to W'$ be linear. There is exactly one linear map $S \otimes T : V \otimes W \to V' \otimes W'$ with
$$ (S \otimes T)(v \otimes w) = Sv \otimes Tw \quad \text{for all } v \in V, \ w \in W. $$
For linear maps $S' : V'' \to V$ and $T' : W'' \to W$ it satisfies $(S \otimes T)(S' \otimes T') = SS' \otimes TT'$, and $\mathrm{id}_V \otimes \mathrm{id}_W$ is the identity of $V \otimes W$. If $S$ and $T$ are invertible, so is $S \otimes T$, with inverse $S^{-1} \otimes T^{-1}$.
:::

::: proof
The map $(v, w) \mapsto Sv \otimes Tw$ is bilinear, because $S$ and $T$ are linear and $\otimes$ is bilinear. The universal property gives exactly one linear map with the stated values. The two sides of the product rule are linear maps that agree on pure tensors: both send $v \otimes w$ to $SS'v \otimes TT'w$. Pure tensors span, so the two maps are equal. The identity statement is proved in the same way, and the inverse follows from the product rule with $S' = S^{-1}$ and $T' = T^{-1}$.
:::

## The Kronecker product

::: definition def:tp-kronecker (Kronecker product)
The **Kronecker product** of an $m \times n$ matrix $A = [a_{ij}]$ and a $p \times q$ matrix $B$ is the $mp \times nq$ block matrix
$$ A \otimes B = \begin{bmatrix} a_{11} B & a_{12} B & \cdots & a_{1n} B \\ \vdots & \vdots & & \vdots \\ a_{m1} B & a_{m2} B & \cdots & a_{mn} B \end{bmatrix}. $$ {#eq:tp-kronecker}
Its entry in row $(i - 1)p + k$ and column $(j - 1)q + l$ is $a_{ij} b_{kl}$.
:::

@fig:tp-kronecker-pattern shows the block pattern for two $2 \times 2$ matrices. The Kronecker product of two column vectors is a column vector: for $u \in F^m$ and $w \in F^p$, the vector $u \otimes w$ has the blocks $u_1 w, \dots, u_m w$. Under the isomorphism @eq:tp-matrices it is the matrix $u w^{\mathsf T}$ read row by row.

::: figure fig:tp-kronecker-pattern {fig=a2-tp-kronecker-pattern width=1}
The Kronecker product of $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. The heavy lines cut $A \otimes B$ into four blocks of the size of $B$, and the block in place $(i, j)$ is $a_{ij} B$.
:::

The name tensor product of matrices is also in use, and the next theorem justifies it.

::: theorem thm:tp-kronecker-matrix (The matrix of $S \otimes T$)
Let $S : V \to V'$ have the $m \times n$ matrix $A$ in the bases $e_1, \dots, e_n$ of $V$ and $e'_1, \dots, e'_m$ of $V'$, and let $T : W \to W'$ have the $p \times q$ matrix $B$ in the bases $f_1, \dots, f_q$ of $W$ and $f'_1, \dots, f'_p$ of $W'$. Order the bases $e_j \otimes f_l$ of $V \otimes W$ and $e'_i \otimes f'_k$ of $V' \otimes W'$ lexicographically:
$$ e_1 \otimes f_1, \ e_1 \otimes f_2, \ \dots, \ e_1 \otimes f_q, \ e_2 \otimes f_1, \ \dots, \ e_n \otimes f_q, $$
and the same for the second basis. Then the matrix of $S \otimes T$ in these bases is $A \otimes B$.
:::

::: proof
The columns of $A$ and $B$ give $Se_j = \sum_i a_{ij} e'_i$ and $Tf_l = \sum_k b_{kl} f'_k$. So
$$ (S \otimes T)(e_j \otimes f_l) = Se_j \otimes Tf_l = \sum_{i=1}^{m} \sum_{k=1}^{p} a_{ij} b_{kl} \, e'_i \otimes f'_k. $$
The basis vector $e_j \otimes f_l$ is number $(j - 1)q + l$ in the order of $V \otimes W$, and $e'_i \otimes f'_k$ is number $(i - 1)p + k$ in the order of $V' \otimes W'$. So the matrix has the entry $a_{ij} b_{kl}$ in row $(i - 1)p + k$ and column $(j - 1)q + l$, which is the entry of $A \otimes B$.
:::

With @prop:tp-map-product, the theorem turns rules for maps into rules for matrices.

::: proposition prop:tp-kronecker-rules (Rules of the Kronecker product)
For matrices of sizes for which the products are defined,

1. $(A \otimes B)(C \otimes D) = AC \otimes BD$;
2. $(A \otimes B)^{\mathsf T} = A^{\mathsf T} \otimes B^{\mathsf T}$;
3. if $A$ and $B$ are invertible, $(A \otimes B)^{-1} = A^{-1} \otimes B^{-1}$;
4. if $A$ and $B$ are square, $\operatorname{tr}(A \otimes B) = \operatorname{tr} A \cdot \operatorname{tr} B$.
:::

::: proof
Rule 1 is the product rule of @prop:tp-map-product read through @thm:tp-kronecker-matrix, with $A$, $B$, $C$, $D$ the matrices of maps between spaces of columns. Rule 3 follows from rule 1. For rule 2, the entry of $(A \otimes B)^{\mathsf T}$ in row $(j - 1)q + l$ and column $(i - 1)p + k$ is $a_{ij} b_{kl}$, and this is the entry of $A^{\mathsf T} \otimes B^{\mathsf T}$ in that place. For rule 4, the diagonal blocks of $A \otimes B$ are $a_{11} B, \dots, a_{nn} B$, so the trace is $\sum_i a_{ii} \operatorname{tr} B$.
:::

The Kronecker product is not commutative: $B \otimes A$ has the blocks $b_{kl} A$, and for the matrices of @fig:tp-kronecker-pattern it differs from $A \otimes B$. The two products are the matrices of $S \otimes T$ and $T \otimes S$, which correspond under the isomorphism $V \otimes W \to W \otimes V$ of @thm:tp-isomorphisms. That isomorphism permutes the basis vectors, so $B \otimes A = P (A \otimes B) Q$ for two permutation matrices $P$ and $Q$, and $P = Q^{-1}$ when $A$ and $B$ are square.

::: algorithm alg:tp-kronecker (Kronecker product)
1. let $A$ be $m \times n$ and $B$ be $p \times q$; create an $mp \times nq$ matrix $C$
2. for each $i \le m$, $j \le n$, $k \le p$, $l \le q$
3. | set $C[(i - 1)p + k, (j - 1)q + l] = a_{ij} b_{kl}$
4. return $C$
:::

In Go, with indices from 0:

```go file=examples/A2/tensor/kron.go region=kron
// Kron returns the Kronecker product of an m by n matrix a and a
// p by q matrix b: the mp by nq matrix whose block (i, j) is a[i][j] b.
func Kron(a, b Matrix) Matrix {
    m, n, p, q := len(a), cols(a), len(b), cols(b)
    c := Zero(m*p, n*q)
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            for k := 0; k < p; k++ {
                for l := 0; l < q; l++ {
                    c[i*p+k][j*q+l] = a[i][j] * b[k][l]
                }
            }
        }
    }
    return c
}
```

The tests of the package check the example of @fig:tp-kronecker-pattern and rule 1 of @prop:tp-kronecker-rules on random matrices.

## Eigenvalues and determinant

::: proposition prop:tp-kronecker-eigen (Eigenvalues of $A \otimes B$)
Let $A$ be a complex $n \times n$ matrix with eigenvalues $\lambda_1, \dots, \lambda_n$ and $B$ a complex $m \times m$ matrix with eigenvalues $\mu_1, \dots, \mu_m$, each list with algebraic multiplicities. Then the $nm$ eigenvalues of $A \otimes B$ are the products $\lambda_i \mu_k$, and those of $A \otimes I_m + I_n \otimes B$ are the sums $\lambda_i + \mu_k$.
:::

::: proof
By @thm:inv-triangularization there are invertible $P$ and $Q$ with $A = P R P^{-1}$ and $B = Q R' Q^{-1}$, where $R$ and $R'$ are upper triangular with the diagonals $\lambda_1, \dots, \lambda_n$ and $\mu_1, \dots, \mu_m$. By rules 1 and 3 of @prop:tp-kronecker-rules,
$$ A \otimes B = (P \otimes Q)(R \otimes R')(P \otimes Q)^{-1}. $$
The matrix $R \otimes R'$ has the blocks $r_{ij} R'$, which are zero below the diagonal of blocks, and its diagonal blocks $\lambda_i R'$ are upper triangular. So $R \otimes R'$ is upper triangular, with the diagonal entries $\lambda_i \mu_k$. Similar matrices have the same characteristic polynomial, and the eigenvalues of a triangular matrix are its diagonal entries. For the sum, the same similarity sends $A \otimes I_m + I_n \otimes B$ to $R \otimes I_m + I_n \otimes R'$, which is upper triangular with the diagonal entries $\lambda_i + \mu_k$.
:::

The determinant needs no complex numbers, and it holds over every field.

::: proposition prop:tp-kronecker-det (Determinant of a Kronecker product)
For an $n \times n$ matrix $A$ and an $m \times m$ matrix $B$ over $F$,
$$ \det(A \otimes B) = (\det A)^m (\det B)^n. $$ {#eq:tp-kronecker-det}
:::

::: proof
By rule 1 of @prop:tp-kronecker-rules, $A \otimes B = (A \otimes I_m)(I_n \otimes B)$. The matrix $I_n \otimes B$ is block diagonal with $n$ blocks $B$, so its determinant is $(\det B)^n$. The matrix $A \otimes I_m$ is the matrix of $S \otimes \mathrm{id}$, and after the permutation of the basis of @thm:tp-isomorphisms it becomes the matrix of $\mathrm{id} \otimes S$, which is $I_m \otimes A$. So $A \otimes I_m = P^{-1} (I_m \otimes A) P$ for a permutation matrix $P$, and $\det(A \otimes I_m) = \det(I_m \otimes A) = (\det A)^m$. The product rule @thm:det-product finishes the proof.
:::

The exponents are easy to get wrong. A check: if $A = cI_n$ and $B = I_m$, then $A \otimes B = cI_{nm}$ has determinant $c^{nm} = (c^n)^m$.

## The vec identity

Many matrix equations have the unknown in the middle of a product, such as $AXB = C$. The tensor product turns them into ordinary linear systems. Write $\operatorname{vec} X$ for the column of length $np$ obtained from an $n \times p$ matrix $X$ by stacking its columns, the first column on top, as in @fig:tp-vec-trick (a). Then $\operatorname{vec}$ is an isomorphism from $F^{n \times p}$ to $F^{np}$, and $\operatorname{vec}(u w^{\mathsf T}) = w \otimes u$ for columns $u \in F^n$ and $w \in F^p$, since column $j$ of $u w^{\mathsf T}$ is $w_j u$.

::: proposition prop:tp-vec (The vec identity)
For an $m \times n$ matrix $A$, an $n \times p$ matrix $X$ and a $p \times q$ matrix $B$,
$$ \operatorname{vec}(AXB) = (B^{\mathsf T} \otimes A) \operatorname{vec} X. $$ {#eq:tp-vec}
:::

::: proof
Both sides are linear in $X$, and the matrices $u w^{\mathsf T}$ span $F^{n \times p}$, so it is enough to take $X = u w^{\mathsf T}$. Then $AXB = (Au)(B^{\mathsf T} w)^{\mathsf T}$, and
$$ \operatorname{vec}(AXB) = B^{\mathsf T} w \otimes Au = (B^{\mathsf T} \otimes A)(w \otimes u) = (B^{\mathsf T} \otimes A) \operatorname{vec} X, $$
by rule 1 of @prop:tp-kronecker-rules for the column vectors $w$ and $u$.
:::

::: figure fig:tp-vec-trick {fig=a2-tp-vec-trick width=1}
(a) The map $\operatorname{vec}$ stacks the columns of $X$. (b) The shapes in @eq:tp-vec for a $3 \times 3$ matrix $A$ and a $2 \times 2$ matrix $B$: the $6 \times 6$ matrix $B^{\mathsf T} \otimes A$ has four blocks $b_{ji} A$, and it acts on the column $\operatorname{vec} X$ of length 6.
:::

The identity also works in the other direction, and this direction saves time. To multiply the $mq \times np$ matrix $B^{\mathsf T} \otimes A$ by a vector $v$, a program does not need to form it. It cuts $v$ into the columns of a matrix $X$ and computes $AXB$.

::: algorithm alg:tp-vec-trick (Product with a Kronecker matrix)
1. let $A$ be $m \times n$, $B$ be $p \times q$ and $v$ have length $np$
2. cut $v$ into $p$ columns of length $n$: the $n \times p$ matrix $X$ with $\operatorname{vec} X = v$
3. compute $Y = (AX)B$
4. return $\operatorname{vec} Y$
:::

```go file=examples/A2/tensor/kron.go region=vectrick
// KronMulVec returns (b^T ⊗ a) v for an m by n matrix a, a p by q
// matrix b and a vector v of length np, without forming the Kronecker
// product. It reads v as vec(x) for an n by p matrix x and returns
// vec(a x b). The two products cost about 2mnp + 2mpq operations,
// against 2mnpq for the product with the full Kronecker matrix.
func KronMulVec(a, b Matrix, v []float64) ([]float64, error) {
    x, err := Unvec(v, cols(a), len(b))
    if err != nil {
        return nil, err
    }
    ax, err := Mul(a, x)
    if err != nil {
        return nil, err
    }
    axb, err := Mul(ax, b)
    if err != nil {
        return nil, err
    }
    return Vec(axb), nil
}
```

For four sizes equal to $n$ the cost drops from $2n^4$ to $4n^3$ operations, and the memory from $n^4$ numbers to $n^2$. The benchmarks of the package compare the two ways for $n = 40$, where the Kronecker matrix has $1600 \times 1600 = 2\,560\,000$ entries. On one core of the AMD EPYC server that ran them, the product with the formed matrix took 28.5 ms and @alg:tp-vec-trick took 0.59 ms, about 48 times less. The count of operations explains a factor $n/2 = 20$. The rest comes from memory: the Kronecker matrix takes about 20 MB, more than the cache of the processor, so the plain product waits for each entry to arrive from the main memory.

## The Sylvester equation

The equation $AX + XB = C$, with $A$ of size $m \times m$, $B$ of size $n \times n$ and the unknown $X$ of size $m \times n$, is the Sylvester equation. It appears in control theory and in the study of the stability of differential equations. By @eq:tp-vec, with $AX = AXI_n$ and $XB = I_m X B$, it is the linear system
$$ (I_n \otimes A + B^{\mathsf T} \otimes I_m) \operatorname{vec} X = \operatorname{vec} C $$ {#eq:tp-sylvester}
of size $mn$.

::: corollary cor:tp-sylvester (When the Sylvester equation has one solution)
Let $A$ and $B$ be complex square matrices. The equation $AX + XB = C$ has exactly one solution $X$ for every $C$ if and only if no eigenvalue $\lambda$ of $A$ and eigenvalue $\mu$ of $B$ satisfy $\lambda + \mu = 0$, that is, if $A$ and $-B$ have no common eigenvalue.
:::

::: proof
The system @eq:tp-sylvester has exactly one solution for every right side if and only if its matrix is invertible, which is when 0 is not an eigenvalue. The matrix $B^{\mathsf T}$ has the same eigenvalues $\mu_k$ as $B$, so by @prop:tp-kronecker-eigen, applied with the factors in the order $B^{\mathsf T}$, $A$, the eigenvalues of $I_n \otimes A + B^{\mathsf T} \otimes I_m$ are the sums $\mu_k + \lambda_i$.
:::

::: check chk:tp-kronecker
1. Compute $\begin{bmatrix} 1 & -1 \end{bmatrix} \otimes \begin{bmatrix} 2 \\ 3 \end{bmatrix}$ and $\begin{bmatrix} 2 \\ 3 \end{bmatrix} \otimes \begin{bmatrix} 1 & -1 \end{bmatrix}$.
2. A $3 \times 3$ matrix $A$ has determinant 2 and a $2 \times 2$ matrix $B$ has determinant 5. Find $\det(A \otimes B)$ and $\operatorname{tr}(I_3 \otimes B)$ if $\operatorname{tr} B = 4$.
3. Write $\operatorname{vec}\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, and the matrix that $AX$ becomes in @eq:tp-vec when $B = I$.
:::
