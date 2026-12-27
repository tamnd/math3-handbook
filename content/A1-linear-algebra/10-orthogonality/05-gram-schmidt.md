---
title: The Gram-Schmidt process
---

The formulas of the last two sections are short when the basis is orthonormal. But the bases that come up in practice are seldom orthonormal: the columns of a matrix, the monomials $1, x, x^2$, the special solutions of a system. This section turns any basis into an orthonormal basis of the same space, one vector at a time. Each step is a projection: from the next vector, take away its projection on the span of the vectors already made, and scale what is left to length 1.

## The process on three vectors

Take $\mathbf{a}_1 = (1, 1, 0)$, $\mathbf{a}_2 = (1, 0, 1)$ and $\mathbf{a}_3 = (0, 1, 1)$ in $\mathbb{R}^3$. @fig:gram-schmidt-steps shows the three steps.

Step 1. Scale $\mathbf{a}_1$ to length 1: $\mathbf{q}_1 = \mathbf{a}_1 / \sqrt2 = (1, 1, 0)/\sqrt2$.

Step 2. Take away from $\mathbf{a}_2$ its projection on the line of $\mathbf{q}_1$. Since $\mathbf{a}_2 \cdot \mathbf{q}_1 = 1/\sqrt2$,
$$ \mathbf{v}_2 = \mathbf{a}_2 - (\mathbf{a}_2 \cdot \mathbf{q}_1)\mathbf{q}_1 = (1, 0, 1) - (\tfrac12, \tfrac12, 0) = (\tfrac12, -\tfrac12, 1) . $$
Check: $\mathbf{v}_2 \cdot \mathbf{q}_1 = 0$. Then $\lVert \mathbf{v}_2 \rVert = \sqrt{3/2}$ and $\mathbf{q}_2 = \mathbf{v}_2 / \lVert \mathbf{v}_2 \rVert = (1, -1, 2)/\sqrt6$.

Step 3. Take away from $\mathbf{a}_3$ its projection on the plane of $\mathbf{q}_1$ and $\mathbf{q}_2$. Since $\mathbf{a}_3 \cdot \mathbf{q}_1 = 1/\sqrt2$ and $\mathbf{a}_3 \cdot \mathbf{q}_2 = 1/\sqrt6$, the projection is $(\tfrac12, \tfrac12, 0) + \tfrac16(1, -1, 2) = (\tfrac23, \tfrac13, \tfrac13)$, and
$$ \mathbf{v}_3 = (0, 1, 1) - (\tfrac23, \tfrac13, \tfrac13) = (-\tfrac23, \tfrac23, \tfrac23) . $$
Then $\lVert \mathbf{v}_3 \rVert = 2/\sqrt3$ and $\mathbf{q}_3 = (-1, 1, 1)/\sqrt3$. You can check that the three vectors $\mathbf{q}_i$ are orthonormal.

::: figure fig:gram-schmidt-steps {fig=a1-gram-schmidt-steps width=0.95}
The Gram-Schmidt process on $\mathbf{a}_1 = (1, 1, 0)$, $\mathbf{a}_2 = (1, 0, 1)$, $\mathbf{a}_3 = (0, 1, 1)$. (a) The first vector is scaled to length 1. (b) The second loses its projection on the line of $\mathbf{q}_1$, and what is left is orthogonal to $\mathbf{q}_1$. (c) The third loses its projection on the plane of $\mathbf{q}_1$ and $\mathbf{q}_2$, and what is left is orthogonal to the plane.
:::

## The process

::: algorithm alg:gram-schmidt (Gram-Schmidt)
1. input: linearly independent vectors $\mathbf{a}_1, \dots, \mathbf{a}_n$ of an inner product space
2. for $j = 1, \dots, n$:
3. | $\mathbf{v}_j \leftarrow \mathbf{a}_j$
4. | for $i = 1, \dots, j - 1$:
5. | | $r_{ij} \leftarrow \langle \mathbf{a}_j, \mathbf{q}_i \rangle$
6. | | $\mathbf{v}_j \leftarrow \mathbf{v}_j - r_{ij}\mathbf{q}_i$
7. | $r_{jj} \leftarrow \lVert \mathbf{v}_j \rVert$
8. | $\mathbf{q}_j \leftarrow \mathbf{v}_j / r_{jj}$
9. return $\mathbf{q}_1, \dots, \mathbf{q}_n$ and the numbers $r_{ij}$
:::

The steps 3 to 6 compute $\mathbf{v}_j = \mathbf{a}_j - \sum_{i<j} \langle \mathbf{a}_j, \mathbf{q}_i \rangle \mathbf{q}_i$, which is $\mathbf{a}_j$ minus its projection @eq:orth-projection on $\operatorname{span}(\mathbf{q}_1, \dots, \mathbf{q}_{j-1})$. This is the **Gram-Schmidt process**.

::: theorem thm:gram-schmidt (Gram-Schmidt)
Let $\mathbf{a}_1, \dots, \mathbf{a}_n$ be linearly independent vectors of an inner product space. Then each $r_{jj}$ of @alg:gram-schmidt is positive, the vectors $\mathbf{q}_1, \dots, \mathbf{q}_n$ are orthonormal, and
$$ \operatorname{span}(\mathbf{q}_1, \dots, \mathbf{q}_j) = \operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_j) \quad\text{for } j = 1, \dots, n . $$ {#eq:orth-gs-span}
:::

::: proof
We use induction on $j$. Suppose that $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ are orthonormal and that their span $S$ is $\operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_{j-1})$; for $j = 1$ the list is empty and $S = \{\mathbf{0}\}$.

The vector $\mathbf{v}_j$ is not $\mathbf{0}$. Otherwise $\mathbf{a}_j = \sum_{i<j} r_{ij}\mathbf{q}_i$ lies in $S = \operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_{j-1})$, and the $\mathbf{a}$'s are dependent by @prop:independence-criterion. So $r_{jj} = \lVert \mathbf{v}_j \rVert > 0$, and $\mathbf{q}_j$ is a unit vector.

For $k < j$, with only the term $i = k$ left in the sum,
$$ \langle \mathbf{v}_j, \mathbf{q}_k \rangle = \langle \mathbf{a}_j, \mathbf{q}_k \rangle - \sum_{i<j} \langle \mathbf{a}_j, \mathbf{q}_i \rangle \langle \mathbf{q}_i, \mathbf{q}_k \rangle = \langle \mathbf{a}_j, \mathbf{q}_k \rangle - \langle \mathbf{a}_j, \mathbf{q}_k \rangle = 0 . $$
So $\mathbf{q}_j$ is orthogonal to $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$, and $\mathbf{q}_1, \dots, \mathbf{q}_j$ are orthonormal.

For the spans: $\mathbf{q}_j = (\mathbf{a}_j - \sum_{i<j} r_{ij}\mathbf{q}_i)/r_{jj}$ is a combination of $\mathbf{a}_j$ and of vectors of $S$, so it lies in $\operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_j)$. Conversely, $\mathbf{a}_j = r_{1j}\mathbf{q}_1 + \dots + r_{j-1,j}\mathbf{q}_{j-1} + r_{jj}\mathbf{q}_j$ lies in $\operatorname{span}(\mathbf{q}_1, \dots, \mathbf{q}_j)$. Each span contains the vectors of the other, so the two spans are equal.
:::

::: lean thm:gram-schmidt
:::

The proof shows more than the statement: the process can also detect dependence. If the input vectors are dependent, some $\mathbf{v}_j$ is $\mathbf{0}$, and the first such $j$ is the first $\mathbf{a}_j$ that lies in the span of the vectors before it.

::: corollary cor:orth-basis-exists (Orthonormal bases exist)
Each finite-dimensional inner product space $V$ has an orthonormal basis. Each orthonormal list of $V$ extends to an orthonormal basis of $V$.
:::

::: proof
Apply the process to a basis of $V$. By @thm:gram-schmidt the result is an orthonormal list with the same span $V$, so it is an orthonormal basis. For the second claim, let $\mathbf{q}_1, \dots, \mathbf{q}_k$ be orthonormal. By @thm:orthogonal-independent the list is independent, and by @thm:basis-exists it extends to a basis $\mathbf{q}_1, \dots, \mathbf{q}_k, \mathbf{a}_{k+1}, \dots, \mathbf{a}_n$ of $V$. Apply the process. For $j \le k$, the vector $\mathbf{q}_j$ is orthogonal to the ones before it, so $\mathbf{v}_j = \mathbf{q}_j$ and the process keeps it. The result is an orthonormal basis that starts with $\mathbf{q}_1, \dots, \mathbf{q}_k$.
:::

::: lean cor:orth-basis-exists
:::

Now @thm:complement extends from $\mathbb{R}^n$ to each finite-dimensional inner product space.

::: corollary cor:orth-complement-any (Complements in any finite-dimensional space)
Let $W$ be a subspace of a finite-dimensional inner product space $V$. Then each $\mathbf{b}$ in $V$ has an orthogonal projection on $W$, and
$$ V = W \oplus W^{\perp}, \qquad \dim W + \dim W^{\perp} = \dim V, \qquad (W^{\perp})^{\perp} = W . $$
:::

::: proof
The subspace $W$ is finite-dimensional by @prop:subspace-dimension, and the inner product of $V$ is an inner product on $W$. By @cor:orth-basis-exists, $W$ has an orthonormal basis, and @prop:orth-projection-formula gives the projection $\mathbf{p}$ of each $\mathbf{b}$. Then $\mathbf{b} = \mathbf{p} + (\mathbf{b} - \mathbf{p})$ with $\mathbf{p}$ in $W$ and $\mathbf{b} - \mathbf{p}$ in $W^{\perp}$, so $W + W^{\perp} = V$. The sum is direct by @thm:direct-sum-criterion, since $W \cap W^{\perp} = \{\mathbf{0}\}$, and @thm:dimension-of-sum gives $\dim W + \dim W^{\perp} = \dim V$. The last claim follows from the second as in the proof of @thm:complement.
:::

::: lean cor:orth-complement-any
:::

## The factorization $A = QR$

Let the vectors $\mathbf{a}_j$ be the columns of an $m \times n$ matrix $A$, with the dot product. The last line of the proof of @thm:gram-schmidt says that column $j$ of $A$ is a combination of the first $j$ columns $\mathbf{q}_i$:
$$ \mathbf{a}_j = r_{1j}\mathbf{q}_1 + r_{2j}\mathbf{q}_2 + \dots + r_{jj}\mathbf{q}_j . $$
In matrix form, this is $A = QR$, where $Q$ has the columns $\mathbf{q}_j$ and the column $j$ of $R$ holds the weights $r_{1j}, \dots, r_{jj}$ and then zeros, as @fig:qr-columns shows.

::: definition def:qr-factorization (QR factorization)
A **QR factorization** of an $m \times n$ matrix $A$ is a product $A = QR$ in which the $m \times n$ matrix $Q$ has orthonormal columns and the $n \times n$ matrix $R$ is upper triangular.
:::

::: lean def:qr-factorization
:::

::: figure fig:qr-columns {fig=a1-qr-columns width=0.8}
The shapes in $A = QR$ for a $5 \times 3$ matrix. Column 2 of $A$ is $r_{12}\mathbf{q}_1 + r_{22}\mathbf{q}_2$: it uses only the first two columns of $Q$, because the entries of $R$ below the diagonal are 0.
:::

::: theorem thm:qr (QR factorization)
Let $A$ be an $m \times n$ matrix with linearly independent columns. Then there is exactly one factorization $A = QR$ in which $Q$ is an $m \times n$ matrix with orthonormal columns and $R$ is an $n \times n$ upper triangular matrix with positive diagonal entries. The Gram-Schmidt process on the columns of $A$ gives it.
:::

::: proof
@thm:gram-schmidt gives $Q$ with orthonormal columns and the numbers $r_{ij}$ for $i \le j$, with $r_{jj} > 0$, and the equation above gives $A = QR$.

For uniqueness, let $A = QR$ be such a factorization, with columns $\mathbf{q}_j$ of $Q$. We show by induction on $j$ that column $j$ of $Q$ and of $R$ are the ones of the process. Column $j$ of $A = QR$ says $\mathbf{a}_j = \sum_{i \le j} r_{ij}\mathbf{q}_i$. Suppose $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ are the vectors of the process. The dot product with $\mathbf{q}_i$ for $i < j$ gives $r_{ij} = \mathbf{a}_j \cdot \mathbf{q}_i$, the number of step 5. Then $r_{jj}\mathbf{q}_j = \mathbf{a}_j - \sum_{i<j} r_{ij}\mathbf{q}_i = \mathbf{v}_j$. A unit vector $\mathbf{q}_j$ and a number $r_{jj} > 0$ with $r_{jj}\mathbf{q}_j = \mathbf{v}_j$ must be $r_{jj} = \lVert \mathbf{v}_j \rVert$ and $\mathbf{q}_j = \mathbf{v}_j / \lVert \mathbf{v}_j \rVert$.
:::

::: lean thm:qr
:::

::: example ex:orth-qr (The QR factorization of the example)
For the columns $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, 1)$ the numbers of the three steps above give
$$ \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix} = \begin{bmatrix} 1/\sqrt2 & 1/\sqrt6 & -1/\sqrt3 \\ 1/\sqrt2 & -1/\sqrt6 & 1/\sqrt3 \\ 0 & 2/\sqrt6 & 1/\sqrt3 \end{bmatrix} \begin{bmatrix} \sqrt2 & 1/\sqrt2 & 1/\sqrt2 \\ 0 & \sqrt{3/2} & 1/\sqrt6 \\ 0 & 0 & 2/\sqrt3 \end{bmatrix} . $$
Check column 2: $\tfrac{1}{\sqrt2}\mathbf{q}_1 + \sqrt{\tfrac32}\,\mathbf{q}_2 = (\tfrac12, \tfrac12, 0) + (\tfrac12, -\tfrac12, 1) = (1, 0, 1)$. Since $Q^{\mathsf T}Q = I$, you can also get $R$ as $R = Q^{\mathsf T}A$ once you know $Q$.
:::

The factorization gives the projection on $C(A)$ in a form that needs no inverse. By @eq:orth-gs-span the columns of $Q$ span $C(A)$, so the projection matrix is $QQ^{\mathsf T}$. And the normal equations @eq:orth-normal-equations become $R^{\mathsf T}Q^{\mathsf T}QR\hat{\mathbf{x}} = R^{\mathsf T}Q^{\mathsf T}\mathbf{b}$, that is, $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$, a triangular system that back substitution solves. Chapter 11 uses this.

## Gram-Schmidt in Go

The Go function `Classical` of the package `qr` follows @alg:gram-schmidt on the columns of a matrix. It stores the vectors $\mathbf{q}_j$ as the columns of `q` and the numbers $r_{ij}$ in `r`, and it returns the error `ErrDependent` when some $\mathbf{v}_j$ is exactly $\mathbf{0}$.

```go file=examples/A1/qr/gramschmidt.go region=classical
for j := 0; j < n; j++ {
    aj := Column(a, j)
    v := Column(a, j)
    for i := 0; i < j; i++ {
        qi := Column(q, i)
        r[i][j] = Dot(qi, aj) // the coordinate of a_j along q_i
        for k := range v {
            v[k] -= r[i][j] * qi[k]
        }
    }
    r[j][j] = Norm(v) // what is left of a_j is orthogonal to q_1, ..., q_{j-1}
    if r[j][j] == 0 {
        return nil, nil, ErrDependent
    }
    for k := range v {
        q[k][j] = v[k] / r[j][j]
    }
}
```

There is a second way to compute the same numbers. In step 5, take the inner product of $\mathbf{q}_i$ with the vector $\mathbf{v}_j$ as it is at that moment, not with $\mathbf{a}_j$. At that moment $\mathbf{v}_j = \mathbf{a}_j - \sum_{l<i} r_{lj}\mathbf{q}_l$, and each $\mathbf{q}_l$ with $l < i$ is orthogonal to $\mathbf{q}_i$, so $\langle \mathbf{v}_j, \mathbf{q}_i \rangle = \langle \mathbf{a}_j, \mathbf{q}_i \rangle$. In exact arithmetic the two versions give the same $Q$ and $R$. The second is the [modified Gram-Schmidt]{.idx} process, and the function `Modified` changes only the inner loop:

```go file=examples/A1/qr/gramschmidt.go region=modified
r[i][j] = Dot(qi, v) // v, not a_j: the part along q_1, ..., q_{i-1} is gone
for k := range v {
    v[k] -= r[i][j] * qi[k]
}
```

In floating point the two differ. Each computed $\mathbf{q}_i$ is orthogonal to the others only up to round-off. The classical version takes the coordinates of $\mathbf{a}_j$ against all these vectors at once, and the errors in their orthogonality pass into $\mathbf{v}_j$ in full. The modified version takes away each part from the vector that is left, so it removes again the part that an earlier error put back. @fig:loss-of-orthogonality in @sec:householder measures the difference.

::: pitfall pit:orth-gs-order
The result depends on the order of the vectors. The first vector $\mathbf{q}_1$ is always $\mathbf{a}_1 / \lVert \mathbf{a}_1 \rVert$, and the process never changes the direction of the first vector. For $(1, 0, 1)$, $(1, 1, 0)$, $(0, 1, 1)$, the vector $\mathbf{q}_1$ is $(1, 0, 1)/\sqrt2$, which is not one of the $\mathbf{q}_i$ above. Only the spans @eq:orth-gs-span are fixed by the list.
:::

::: pitfall pit:orth-gs-normalize
In step 5 the vectors $\mathbf{q}_i$ must have length 1. If you skip the scaling in step 8 and project on the vectors $\mathbf{v}_i$ instead, you must divide by $\langle \mathbf{v}_i, \mathbf{v}_i \rangle$, as in @prop:orth-coordinates. Without the division the result is not orthogonal.
:::

::: check chk:gram-schmidt
1. Apply the process to $(3, 4)$ and $(1, 0)$ in $\mathbb{R}^2$.
2. Apply the process to $1$ and $x$ with $\langle f, g \rangle = \int_0^1 f g \, dx$.
3. The columns of $A$ are already orthonormal. What are $Q$ and $R$ in $A = QR$?
:::
