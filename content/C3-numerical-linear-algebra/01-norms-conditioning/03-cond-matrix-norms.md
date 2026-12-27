---
title: Matrix norms
---

A2 defined the [[operator-norm|operator norm]] of a square matrix (@def:man-operator-norm) and found the 1, 2 and $\infty$ norms (@prop:man-norm-formulas). The same definition works for an $m \times n$ matrix $A$ with norms on $F^n$ and $F^m$:
$$ \lVert A \rVert = \max_{x \ne 0} \frac{\lVert Ax \rVert}{\lVert x \rVert} . $$ {#eq:cond-operator-norm}
With the $p$-norm on both sides we write $\lVert A \rVert_p$. The formulas of A2 hold for rectangular matrices with the same proofs: $\lVert A \rVert_1$ is the largest column sum of $|A|$, $\lVert A \rVert_\infty$ is the largest row sum, and $\lVert A \rVert_2 = \sigma_1(A)$. Here $|A|$ is the matrix of the moduli $|a_{ij}|$. Since the column sums of $A$ are the row sums of $A^*$, $\lVert A \rVert_1 = \lVert A^* \rVert_\infty$.

The rank-one matrices have a simple operator norm.

::: lemma lem:cond-rank-one (The norm of a rank-one matrix)
Let $a \in F^m$ and $b \in F^n$, with norms on $F^n$ and $F^m$ and the dual norm $\lVert \cdot \rVert_D$ of the norm on $F^n$. Then $\lVert a b^* \rVert = \lVert a \rVert \, \lVert b \rVert_D$.
:::

::: proof
For each $x$, $ab^* x = (b^* x) a$, so $\lVert ab^* x \rVert = |b^* x| \, \lVert a \rVert$. The largest value of $|b^* x|$ over $\lVert x \rVert = 1$ is $\lVert b \rVert_D$ by @def:cond-dual-norm.
:::

::: lean lem:cond-rank-one
:::

For the $\infty$-norm, $\lVert ab^* \rVert_\infty = \lVert a \rVert_\infty \lVert b \rVert_1$, which is also the largest row sum of $|ab^*|$, as it must be.

## Consistent norms

Some useful norms on matrices are not operator norms. What we need of a norm on matrices is the rule for products.

::: definition def:cond-consistent-norm (Consistent norm)
A family of norms, one on the $m \times n$ matrices for each $m$ and $n$, is **consistent** if $\lVert AB \rVert \le \lVert A \rVert \, \lVert B \rVert$ whenever the product $AB$ is defined.
:::

::: lean def:cond-consistent-norm
:::

The operator norms of the $p$-norms are consistent, since $\lVert ABx \rVert_p \le \lVert A \rVert_p \, \lVert B \rVert_p \, \lVert x \rVert_p$. A vector is an $n \times 1$ matrix, so a consistent norm also satisfies $\lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$, where the vector norm is the same family on $n \times 1$ matrices. The Frobenius norm $\lVert A \rVert_F = (\sum_{i,j} |a_{ij}|^2)^{1/2}$ is consistent. Each entry of $AB$ is a row of $A$ times a column of $B$, so by the Cauchy-Schwarz inequality
$$ \lVert AB \rVert_F^2 = \sum_{i,j} \Big| \sum_k a_{ik} b_{kj} \Big|^2 \le \sum_{i,j} \Big( \sum_k |a_{ik}|^2 \Big) \Big( \sum_k |b_{kj}|^2 \Big) = \lVert A \rVert_F^2 \, \lVert B \rVert_F^2 . $$
The Frobenius norm is not an operator norm, since $\lVert I_n \rVert_F = \sqrt n$ while every operator norm has $\lVert I \rVert = 1$.

Non-example: the largest modulus $\lVert A \rVert_{\max} = \max_{i,j} |a_{ij}|$ is a norm on matrices, but it is not consistent. For the $2 \times 2$ matrix $J$ of ones, $J^2 = 2J$, so $\lVert J^2 \rVert_{\max} = 2 > 1 = \lVert J \rVert_{\max}^2$.

## Comparing the norms

All norms on a space of finite dimension are equivalent (@def:equivalent-norms), and for matrices the constants are simple. By @thm:norm-sigma, $\lVert A \rVert_2 = \sigma_1$ and $\lVert A \rVert_F^2 = \sigma_1^2 + \dots + \sigma_r^2$ with $r$ the rank, so
$$ \lVert A \rVert_2 \le \lVert A \rVert_F \le \sqrt r \, \lVert A \rVert_2 . $$ {#eq:cond-two-frobenius}
The 2-norm needs the singular values, while the 1 and $\infty$ norms cost one pass over the entries. The next result bounds the expensive norm by the cheap ones.

::: proposition prop:cond-two-norm-bound (Bounds for the 2-norm) {lean="none: Mathlib has the infinity and 2 operator norms of matrices only as separate instances, with no 1-norm and no comparison between them"}
For an $m \times n$ matrix $A$,
$$ \lVert A \rVert_2^2 \le \lVert A \rVert_1 \, \lVert A \rVert_\infty , \qquad \frac{1}{\sqrt n} \lVert A \rVert_\infty \le \lVert A \rVert_2 \le \sqrt m \, \lVert A \rVert_\infty . $$ {#eq:cond-two-norm-bound}
:::

::: proof
The matrix $A^* A$ is Hermitian and positive semidefinite, and its largest eigenvalue is $\sigma_1^2 = \lVert A \rVert_2^2$. The spectral radius is at most every operator norm (@prop:man-rho-norm). So
$$ \lVert A \rVert_2^2 = \rho(A^* A) \le \lVert A^* A \rVert_\infty \le \lVert A^* \rVert_\infty \, \lVert A \rVert_\infty = \lVert A \rVert_1 \, \lVert A \rVert_\infty . $$
For the other bounds we use $\lVert y \rVert_\infty \le \lVert y \rVert_2 \le \sqrt k \, \lVert y \rVert_\infty$ for $y \in F^k$, from @eq:man-norm-compare. Then
$$ \lVert Ax \rVert_2 \le \sqrt m \, \lVert Ax \rVert_\infty \le \sqrt m \, \lVert A \rVert_\infty \lVert x \rVert_\infty \le \sqrt m \, \lVert A \rVert_\infty \lVert x \rVert_2 , $$
and
$$ \lVert Ax \rVert_\infty \le \lVert Ax \rVert_2 \le \lVert A \rVert_2 \, \lVert x \rVert_2 \le \sqrt n \, \lVert A \rVert_2 \, \lVert x \rVert_\infty . $$
:::

Example: for $A$ with the rows $(1, 2)$ and $(3, 4)$, $\lVert A \rVert_1 = 6$ and $\lVert A \rVert_\infty = 7$, so $\lVert A \rVert_2 \le \sqrt{42} \approx 6.48$. The true value is the square root of the largest eigenvalue of $A^{\mathsf T} A$, which has the rows $(10, 14)$ and $(14, 20)$: $\lVert A \rVert_2 = ((30 + \sqrt{884})/2)^{1/2} \approx 5.4650$.

@fig:cond-ellipse shows two of the norms as pictures. The 2-norm is the longest semi-axis of the image of the unit circle (@prop:ellipse). The $\infty$-norm is the half side of the smallest square about $0$ that holds the image of the unit square.

::: figure fig:cond-ellipse {fig=c3-cond-ellipse width=0.95}
The matrix $A$ with the rows $(1, 0.5)$ and $(0.25, 1)$. (a) $A$ maps the unit circle to an ellipse, and the circle of radius $\lVert A \rVert_2 = \sigma_1 \approx 1.3828$ touches it at the ends of the long axis. (b) $A$ maps the unit square of the $\infty$-norm to a parallelogram. Its corner $A(1, 1) = (1.5, 1.25)$ lies on the square of half side $\lVert A \rVert_\infty = 1.5$.
:::

To compute $\lVert A \rVert_2$ without the full singular value decomposition, apply the power method to $A^* A$. Its largest eigenvalue is $\sigma_1^2$, with the eigenvector $v_1$, the first right singular vector. If the start is not orthogonal to $v_1$ and $\sigma_1 > \sigma_2$, the error falls by the factor $(\sigma_2 / \sigma_1)^2$ in each step.

::: algorithm alg:cond-norm-two (The 2-norm by the power method)
1. $v \leftarrow (1, \dots, 1)/\sqrt n$, $s \leftarrow 0$
2. repeat
3. | $w \leftarrow A^{\mathsf T} (A v)$
4. | $s_{\text{old}} \leftarrow s$, $s \leftarrow \lVert w \rVert_2^{1/2}$, $v \leftarrow w / \lVert w \rVert_2$
5. until $|s - s_{\text{old}}| \le \text{tol} \cdot s$
6. return $\lVert A v \rVert_2$
:::

The returned value $\lVert Av \rVert_2$ with $\lVert v \rVert_2 = 1$ is never larger than $\sigma_1$, so the method gives a lower bound. The function `TwoNorm` of the package `norms` runs it on real matrices. For the matrix of the example above it returns $5.4649857$ in fewer than 20 steps, and the test `TestTwoNorm` checks random matrices against the singular values of a Jacobi method.

```go file=examples/C3/norms/norms.go region=norm-two
n := A.Cols
v = make([]float64, n)
for i := range v {
    v[i] = 1 / math.Sqrt(float64(n)) // a fixed start; a random one avoids a start orthogonal to v₁
}
for steps = 1; steps <= maxit; steps++ {
    w := A.MulTVec(A.MulVec(v)) // w = AᵀA v
    nw := mat.Norm2(w)
    if nw == 0 {
        return 0, v, steps
    }
    for i := range v {
        v[i] = w[i] / nw
    }
    s := math.Sqrt(nw) // ‖AᵀAv‖ ≤ σ₁², with equality at v = v₁
    if math.Abs(s-sigma) <= tol*s {
        return mat.Norm2(A.MulVec(v)), v, steps
    }
    sigma = s
}
```

## Unitarily invariant norms

The 2-norm and the Frobenius norm do not change when $A$ is multiplied by a unitary matrix.

::: definition def:cond-unitarily-invariant (Unitarily invariant norm)
A norm on the $m \times n$ matrices is **unitarily invariant** if $\lVert UAV \rVert = \lVert A \rVert$ for all $A$ and all unitary $U$ of order $m$ and $V$ of order $n$.
:::

::: lean def:cond-unitarily-invariant
:::

If $A = U \Sigma V^*$ is the singular value decomposition (@thm:svd), then $\lVert A \rVert = \lVert \Sigma \rVert$ for a unitarily invariant norm. So such a norm is a function of the singular values and of nothing else. Non-example: the $\infty$-norm is not unitarily invariant. The rotation $Q$ by the angle $\pi/4$ has $\lVert Q \rVert_\infty = \sqrt 2$, while $\lVert I \rVert_\infty = 1$.

::: definition def:cond-schatten (Schatten and Ky Fan norms)
Let $A$ have the singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_\nu \ge 0$, with $\nu = \min(m, n)$. For $1 \le p \le \infty$ the **Schatten $p$-norm** of $A$ is the $p$-norm of the vector of its singular values,
$$ \lVert A \rVert_{S_p} = \Big( \sum_{i=1}^\nu \sigma_i^p \Big)^{1/p} , \qquad \lVert A \rVert_{S_\infty} = \sigma_1 . $$ {#eq:cond-schatten}
For $1 \le k \le \nu$ the **Ky Fan $k$-norm** is the sum of the $k$ largest singular values, $\lVert A \rVert_{(k)} = \sigma_1 + \dots + \sigma_k$.
:::

::: lean def:cond-schatten
:::

The Schatten $\infty$-norm and the Ky Fan 1-norm are the 2-norm. The Schatten 2-norm is the Frobenius norm, by @thm:norm-sigma. The Schatten 1-norm and the Ky Fan $\nu$-norm are the same: the sum of all the singular values, called the nuclear norm or the trace norm. Example: for $A = \operatorname{diag}(3, 2, 1)$ the Schatten norms are $6$, $\sqrt{14} \approx 3.742$ and $3$ for $p = 1, 2, \infty$, and the Ky Fan norms are $3$, $5$ and $6$. @fig:cond-schatten shows the Schatten norm of this matrix for all $p$.

::: figure fig:cond-schatten {fig=c3-cond-schatten width=0.8}
The Schatten norm of the matrix with the singular values $3$, $2$ and $1$, against $1/p$. It rises from the spectral norm $3$ at $1/p = 0$ through the Frobenius norm $\sqrt{14}$ at $1/p = \frac12$ to the nuclear norm $6$ at $1/p = 1$. The dashed lines mark the Ky Fan norms $3$, $5$ and $6$.
:::

It is not obvious that these functions satisfy the triangle inequality. The proof uses an inequality of von Neumann, which we state without proof (@exr:cond-trace-inequality). For $m \times n$ matrices $A$ and $B$ with the singular values $\sigma_i(A)$ and $\sigma_i(B)$,
$$ |\operatorname{tr}(B^* A)| \le \sum_{i=1}^\nu \sigma_i(A) \, \sigma_i(B) . $$ {#eq:cond-trace-inequality}
Let $A = U \Sigma V^*$ and $1/p + 1/p' = 1$. By @eq:cond-trace-inequality and @thm:cond-holder, $|\operatorname{tr}(B^* A)| \le \lVert A \rVert_{S_p} \lVert B \rVert_{S_{p'}}$. For $B = U \operatorname{diag}(y) V^*$, where $y$ gives equality in Hölder's inequality for the vector $(\sigma_1, \dots, \sigma_\nu)$, we get $\operatorname{tr}(B^* A) = \sum_i y_i \sigma_i$, and the bound is reached. So
$$ \lVert A \rVert_{S_p} = \max \{ |\operatorname{tr}(B^* A)| : \lVert B \rVert_{S_{p'}} = 1 \} . $$
This is a maximum of the moduli of linear functions of $A$, so it satisfies the triangle inequality, as in @eq:cond-p-norm-max. In the same way the Ky Fan $k$-norm is the largest value of $|\operatorname{tr}(B^* A)|$ over the matrices $B$ of rank at most $k$ with $\lVert B \rVert_2 \le 1$ [@fan1951]. Both families are unitarily invariant, since $UAV$ has the same singular values as $A$. The test `TestTwoNorm` checks that the Schatten 2-norm computed from the singular values agrees with the Frobenius norm.

::: check chk:cond-matrix-norms
1. Find $\lVert A \rVert_1$, $\lVert A \rVert_\infty$ and $\lVert A \rVert_F$ for $A$ with the rows $(2, -1)$ and $(0, 3)$, and check $\lVert A \rVert_2^2 \le \lVert A \rVert_1 \lVert A \rVert_\infty$.
2. Find $\lVert ab^{\mathsf T} \rVert_1$ for $a = (1, 2)$ and $b = (3, -1)$.
3. A matrix has the singular values $4$ and $3$. Find its Schatten 1, 2 and $\infty$ norms.
:::
