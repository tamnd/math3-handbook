---
title: Gram-Schmidt in floating point
---

A1 gave the Gram-Schmidt process (@alg:gram-schmidt) as a proof that a QR factorization exists. This section writes its two forms as programs, explains why modified Gram-Schmidt loses orthogonality only in proportion to $\kappa$, and states what is known about each form.

## Three algorithms

In all three, $A = [a_1 \cdots a_n]$ has independent columns, and the output is $Q = [q_1 \cdots q_n]$ and the upper triangular $R$.

::: algorithm alg:qrl-cgs (Classical Gram-Schmidt)
1. for $j = 1, \dots, n$:
2. | $w \leftarrow a_j$
3. | for $i = 1, \dots, j - 1$: $r_{ij} \leftarrow q_i^{\mathsf T} a_j$, $w \leftarrow w - r_{ij} q_i$
4. | $r_{jj} \leftarrow \lVert w \rVert_2$, $q_j \leftarrow w / r_{jj}$
:::

::: algorithm alg:qrl-mgs (Modified Gram-Schmidt)
1. for $j = 1, \dots, n$:
2. | $w \leftarrow a_j$
3. | for $i = 1, \dots, j - 1$: $r_{ij} \leftarrow q_i^{\mathsf T} w$, $w \leftarrow w - r_{ij} q_i$
4. | $r_{jj} \leftarrow \lVert w \rVert_2$, $q_j \leftarrow w / r_{jj}$
:::

The only difference is in line 3: $q_i^{\mathsf T} a_j$ against $q_i^{\mathsf T} w$. The two programs show it in the same way:

```go file=examples/C3/qr/qr.go region=cgs
for j := 0; j < n; j++ {
    a := col(A, j)
    w := append([]float64(nil), a...)
    for i := 0; i < j; i++ {
        r := mat.Dot(col(Q, i), a) // the original column
        R.Set(i, j, r)
        axpy(-r, col(Q, i), w)
    }
    setUnit(Q, R, j, w)
}
```

```go file=examples/C3/qr/qr.go region=mgs
for j := 0; j < n; j++ {
    w := col(A, j)
    for i := 0; i < j; i++ {
        r := mat.Dot(col(Q, i), w) // the updated column
        R.Set(i, j, r)
        axpy(-r, col(Q, i), w)
    }
    setUnit(Q, R, j, w)
}
```

Here `axpy(a, x, y)` replaces $y$ by $y + a x$, and `setUnit` sets $r_{jj}$ and $q_j$ as in line 4. Both cost $2 m n^{2}$ flops, the cost of Householder QR when $m \gg n$. Classical Gram-Schmidt run twice repeats the loop of line 3 on the vector it has produced, and adds the two sets of coefficients:

::: algorithm alg:qrl-cgs2 (Classical Gram-Schmidt run twice)
1. for $j = 1, \dots, n$:
2. | $w \leftarrow a_j$, $r_{ij} \leftarrow 0$ for $i < j$
3. | repeat two times:
4. | | $z \leftarrow w$
5. | | for $i = 1, \dots, j - 1$: $s \leftarrow q_i^{\mathsf T} z$, $r_{ij} \leftarrow r_{ij} + s$, $w \leftarrow w - s q_i$
6. | $r_{jj} \leftarrow \lVert w \rVert_2$, $q_j \leftarrow w / r_{jj}$
:::

It costs $4 m n^{2}$ flops. In exact arithmetic the second pass finds $s = 0$ and changes nothing. In floating point it removes the components along $q_1, \dots, q_{j - 1}$ that the first pass left behind.

## Modified Gram-Schmidt is Householder QR in disguise

The analysis of modified Gram-Schmidt rests on an observation of Björck and Paige [@bjorckpaige1992]. Put an $n \times n$ block of zeros on top of $A$ and run Householder QR on the result.

::: theorem thm:qrl-mgs-householder (Modified Gram-Schmidt as Householder QR)
Let $A \in \mathbb{R}^{m \times n}$ have independent columns, and let @alg:qrl-mgs give $Q = [q_1 \cdots q_n]$ and $R$. Run @alg:qrl-householder-qr, with $\alpha = -\lVert x \rVert_2$ when $x_1 = 0$, on
$$ \tilde{A} = \begin{bmatrix} 0_{n \times n} \\ A \end{bmatrix} \in \mathbb{R}^{(n + m) \times n} . $$ {#eq:qrl-padded}
Then, in exact arithmetic, step $k$ uses $\beta_k = 1$ and the vector $v_k = \begin{bmatrix} e_k \\ q_k \end{bmatrix}$ of length $n + m$, and the triangular factor is $-R$.
:::

::: proof
We show by induction on $k$ that before step $k$ of Householder QR, column $j \ge k$ of the working matrix is
$$ \begin{bmatrix} -r_{1j} , \dots , -r_{k - 1, j} , 0 , \dots , 0 \\ w_j^{(k)} \end{bmatrix} , $$
where the top part has $n$ entries and $w_j^{(k)}$ is the vector $w$ of modified Gram-Schmidt for column $j$ after the $k - 1$ subtractions of $q_1, \dots, q_{k - 1}$. For $k = 1$ this is @eq:qrl-padded, since $w_j^{(1)} = a_j$.

Step $k$ works on the entries of column $k$ from row $k$ down. They are $x = (0, \dots, 0, w_k^{(k)})$, with $n - k + 1$ zeros on top. The vector $w_k^{(k)}$ is the final $w$ of modified Gram-Schmidt for column $k$, so $\lVert x \rVert_2 = r_{kk}$ and $\alpha = -r_{kk}$. The normal is $x - \alpha e_1 = (r_{kk}, 0, \dots, 0, w_k^{(k)})$, and after scaling to first entry 1 it is $(1, 0, \dots, 0, q_k)$. In the coordinates of the whole matrix this is $v_k = (e_k, q_k)$. Its squared norm is $1 + 1 = 2$, so $\beta_k = 2/(v_k^{\mathsf T} v_k) = 1$. The step stores $\alpha = -r_{kk}$ as the diagonal entry.

For a column $j > k$, the reflection $I - v_k v_k^{\mathsf T}$ first computes $v_k^{\mathsf T} c$, where $c$ is the current column. The entry $k$ of the top part of $c$ is 0, so $v_k^{\mathsf T} c = q_k^{\mathsf T} w_j^{(k)}$. This is the coefficient $r_{kj}$ of @alg:qrl-mgs. Then $c - r_{kj} v_k$ has $-r_{kj}$ in entry $k$ of the top, the other entries of the top unchanged, and $w_j^{(k)} - r_{kj} q_k = w_j^{(k + 1)}$ in the bottom. This is the claim for $k + 1$. After $n$ steps the top part of column $j$ holds $-r_{1j}, \dots, -r_{j - 1, j}$ and the diagonal entry $-r_{jj}$, so the triangular factor is $-R$.
:::

The two programs do the same operations on the same numbers. The extra operations of Householder QR are additions of zeros and products by 0 and 1, and these are exact. So the identity holds in floating point as well: `TestMGSPadded` runs `MGS` on $A$ and `HouseholderQR` on @eq:qrl-padded for $\kappa = 10^{2}$, $10^{8}$ and $10^{14}$ and finds $\hat{R}_H = -\hat{R}$, $\hat{\beta}_k = 1$ and lower parts of $\hat{v}_k$ equal to $\hat{q}_k$, all to the last bit.

This explains both halves of the experiment. Householder QR is backward stable, so the $\hat{R}$ of modified Gram-Schmidt is the exact triangular factor of a matrix near $A$ (@thm:qrl-householder-stable applied to @eq:qrl-padded). The orthogonal factor is a different matter. In exact arithmetic the first $n$ columns of the product of the reflections are $\begin{bmatrix} 0 \\ -Q \end{bmatrix}$, because $\tilde{A} = \tilde{Q} \begin{bmatrix} -R \\ 0 \end{bmatrix}$ and the top block of $\tilde{A}$ is zero. In floating point the vectors $\hat{q}_k$ are only the lower parts of the reflection vectors, and nothing forces them to be orthogonal. Björck and Paige compare them with the orthogonal factor of @thm:qrl-householder-stable and bound their loss of orthogonality by a multiple of $u \kappa$ [@bjorckpaige1992].

## What is known

::: theorem thm:qrl-mgs-orthogonality (Loss of orthogonality of Gram-Schmidt)
Let $A \in \mathbb{R}^{m \times n}$ have full column rank and $\kappa = \kappa_2(A)$, and let $c_1$ and $c_2$ denote constants that depend only on $m$ and $n$. Under @eq:bks-model:
1. If $c_1 u \kappa < 1$, modified Gram-Schmidt computes $\hat{Q}$ with $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 \le c_2 u \kappa / (1 - c_1 u \kappa)$ [@bjorck1967; @bjorckpaige1992].
2. If $c_1 u \kappa^{2} < 1$, classical Gram-Schmidt computes $\hat{Q}$ with $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 \le c_2 u \kappa^{2}$ [@giraud2005].
3. If $c_1 u \kappa < 1$, classical Gram-Schmidt run twice computes $\hat{Q}$ with $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 \le c_2 u$ [@giraud2005b].

In all three cases $\hat{Q} \hat{R} = A + \Delta A$ with $\lVert \Delta A \rVert_2 \le c_2 u \lVert A \rVert_2$.
:::

We do not prove the theorem. For part 1 the proof starts from @thm:qrl-mgs-householder, as described above. Parts 2 and 3 use a different argument, by induction over the columns. @fig:qrl-orthogonality shows the three slopes with the numbers of `TestOrthogonality`, for $\kappa = 10$ to $10^{14}$ on $60 \times 12$ matrices:

| $\kappa$ | $10^{2}$ | $10^{4}$ | $10^{6}$ | $10^{8}$ | $10^{10}$ | $10^{12}$ | $10^{14}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| classical | $8.6 \cdot 10^{-14}$ | $1.4 \cdot 10^{-9}$ | $8.7 \cdot 10^{-7}$ | $6.1 \cdot 10^{-3}$ | $1.9$ | $3.5$ | $4.9$ |
| modified | $1.7 \cdot 10^{-14}$ | $1.0 \cdot 10^{-12}$ | $1.7 \cdot 10^{-11}$ | $5.6 \cdot 10^{-9}$ | $2.7 \cdot 10^{-7}$ | $3.8 \cdot 10^{-5}$ | $1.4 \cdot 10^{-2}$ |

Classical Gram-Schmidt follows $u \kappa^{2}$ up to $\kappa = 10^{7}$, where $u \kappa^{2} \approx 10^{-2}$. From $\kappa = 10^{9}$ on its loss is of order 1, and the computed columns are far from orthonormal. Modified Gram-Schmidt follows $u \kappa$ up to the end of the range. The twice-run classical form and Householder QR stay below $9.5 \cdot 10^{-16}$ for every $\kappa$ of the range.

Modified Gram-Schmidt gives a good $\hat{R}$ even when $\hat{Q}$ is far from orthogonal. Björck and Paige use this for least squares: run modified Gram-Schmidt on $[A \; b]$ and take the last column of $\hat{R}$ in place of $\hat{Q}^{\mathsf T} b$. The result is backward stable, like least squares by Householder QR [@bjorckpaige1992]. Using $\hat{Q}^{\mathsf T} b$ with the computed $\hat{Q}$ can give a much larger error when $\hat{Q}$ is far from orthogonal.

::: check chk:qrl-gram-schmidt
1. Where do @alg:qrl-cgs and @alg:qrl-mgs differ, and which one needs all of $a_j$ until the end of the loop?
2. In the proof of @thm:qrl-mgs-householder, why is $\beta_k = 1$?
3. In the table, by what factor does the loss of modified Gram-Schmidt grow when $\kappa$ grows from $10^{2}$ to $10^{8}$?
:::
