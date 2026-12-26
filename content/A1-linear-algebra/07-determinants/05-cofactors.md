---
title: Cofactors
---

Group the $n!$ terms of @eq:det-formula by their factor from row 1. The terms with the factor $a_{11}$ add up to $a_{11}$ times a determinant of size $n - 1$, and so do the terms with $a_{12}$, and so on. For $n = 3$, @eq:det-three regroups as
$$ \det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31}) . $$
Each bracket is the $2 \times 2$ determinant that is left when row 1 and one column are deleted. This turns a large determinant into smaller ones.

::: definition def:minor (Minor)
Let $A$ be an $n \times n$ matrix with $n \ge 2$. The **minor** $M_{ij}$ of $A$ is the determinant of the $(n - 1) \times (n - 1)$ matrix that is left when row $i$ and column $j$ of $A$ are deleted.
:::

::: lean def:minor
:::

::: definition def:cofactor (Cofactor)
The **cofactor** of the entry $(i, j)$ of $A$ is $C_{ij} = (-1)^{i + j} M_{ij}$.
:::

::: lean def:cofactor
:::

The sign $(-1)^{i + j}$ follows a checkerboard, with $+$ on the diagonal:
$$ \begin{bmatrix} + & - & + & \cdots \\ - & + & - & \cdots \\ + & - & + & \cdots \\ \vdots & \vdots & \vdots & \ddots \end{bmatrix} . $$

::: proposition prop:cofactor-expansion (Expansion by cofactors)
Let $A$ be an $n \times n$ matrix with $n \ge 2$. For each row $i$,
$$ \det A = a_{i1}C_{i1} + a_{i2}C_{i2} + \dots + a_{in}C_{in} , $$ {#eq:cofactor-row}
and for each column $j$,
$$ \det A = a_{1j}C_{1j} + a_{2j}C_{2j} + \dots + a_{nj}C_{nj} . $$ {#eq:cofactor-column}
:::

::: proof
Start with row 1. Row 1 is $a_{11}\mathbf{e}_1 + \dots + a_{1n}\mathbf{e}_n$, so by rule 1, $\det A = \sum_j a_{1j} \det B_j$, where $B_j$ is $A$ with row 1 replaced by $\mathbf{e}_j$. In $B_j$, subtract multiples of row 1 from the other rows to clear column $j$ below the 1. This does not change $\det B_j$ (@prop:axiom-consequences). Then move column $j$ to the front by $j - 1$ exchanges of neighbouring columns; by @prop:det-transpose each one changes the sign. The result is the block matrix
$$ \begin{bmatrix} 1 & \mathbf{0} \\ \mathbf{0} & M \end{bmatrix} , $$
where $M$ is $A$ without row 1 and column $j$. As a function of $M$, the determinant of this block matrix satisfies the three rules for size $n - 1$, so by @thm:det-unique it is $\det M = M_{1j}$. So $\det B_j = (-1)^{j-1} M_{1j} = (-1)^{1+j} M_{1j} = C_{1j}$, which proves @eq:cofactor-row for $i = 1$.

For row $i$, move row $i$ to the top by $i - 1$ exchanges of neighbouring rows. The other rows keep their order, so the minors along the new first row are the minors $M_{i1}, \dots, M_{in}$ of $A$, and the sign changes by $(-1)^{i - 1}$. This gives @eq:cofactor-row. The expansion along column $j$ is the expansion of $A^{\mathsf T}$ along row $j$, by @prop:det-transpose.
:::

::: lean prop:cofactor-expansion
:::

@fig:cofactor-expansion shows the expansion of a $3 \times 3$ determinant along its first row. Each entry of the row is multiplied by the determinant of the entries that are not in its row or column.

::: figure fig:cofactor-expansion {fig=a1-cofactor-expansion width=1.0}
Expansion along row 1 of $A = \begin{bmatrix} 2 & 1 & 3 \\ 0 & 4 & 1 \\ 5 & 2 & 0 \end{bmatrix}$. In each panel the deleted row and column are shaded, and the four entries left form the minor. The signs are $+$, $-$, $+$, and $\det A = 2 \cdot (-2) - 1 \cdot (-5) + 3 \cdot (-20) = -59$.
:::

## Choose a row with zeros

The expansion works along any row or column, so choose one with many zeros: each zero entry removes a whole minor. For a triangular matrix, expansion along the first column gives $a_{11}$ times a smaller triangular determinant, which is @prop:triangular-det again.

::: example ex:cofactor-four (A $4 \times 4$ determinant)
Let $A = \begin{bmatrix} 1 & 0 & 2 & 0 \\ 3 & 1 & 0 & 1 \\ 0 & 2 & 1 & 0 \\ 1 & 0 & 0 & 2 \end{bmatrix}$. Row 1 has two zeros, so
$$ \det A = 1 \cdot C_{11} + 2 \cdot C_{13} = \begin{vmatrix} 1 & 0 & 1 \\ 2 & 1 & 0 \\ 0 & 0 & 2 \end{vmatrix} + 2 \begin{vmatrix} 3 & 1 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 2 \end{vmatrix} . $$
The first minor has the row $(0, 0, 2)$, and expansion along it gives $2 \cdot (1 \cdot 1 - 0 \cdot 2) = 2$. The second has the row $(0, 2, 0)$, and expansion along it gives $2 \cdot (3 \cdot 2 - 1 \cdot 1) = 10$. Both signs $(-1)^{3+3}$ and $(-1)^{2+2}$ are $+$. So $\det A = 2 + 2 \cdot 10 = 22$.
:::

Elimination and expansion mix well. Clear a column by row operations, which do not change the determinant, and then expand along that column, where only one entry is left.

## A recursive method

Expansion along the first row, applied again to each minor, is a complete method. It is short to write. Its stop is the matrix of size 0, whose determinant is the empty product 1, so that a $1 \times 1$ matrix $[a]$ gets $a \cdot 1 = a$.

::: algorithm alg:det-cofactor (Determinant by cofactors)
1. if $n = 0$, return $1$
2. set $d = 0$
3. for $j = 1, 2, \dots, n$
4. | let $M$ be $A$ without row 1 and column $j$
5. | set $d = d + (-1)^{1 + j} a_{1j} \cdot \det M$, with $\det M$ by this method
6. return $d$
:::

::: lean alg:det-cofactor
:::

The Go function skips the zero entries of the row, the one cheap gain that the method allows.

```go file=examples/A1/det/cofactor.go region=recursive
n := len(a)
if n == 0 {
    return 1 // the empty product
}
d, sign := 0.0, 1.0
for j := 0; j < n; j++ {
    if a[0][j] != 0 {
        d += sign * a[0][j] * Cofactor(minor(a, j)) // a_1j times C_1j
    }
    sign = -sign // the signs alternate along the row
}
return d
```

The cost is the problem. Let $T(n)$ be the number of multiplications for a full matrix of size $n$. The method makes $n$ calls of size $n - 1$ and $n$ more multiplications, so $T(n) = nT(n - 1) + n$. With $T(0) = 0$, divide by $n!$: $T(n)/n! = T(n-1)/(n-1)! + 1/(n-1)!$, so $T(n)/n! = 1 + \tfrac1{1!} + \dots + \tfrac1{(n-1)!}$, which tends to $e \approx 2.72$. The cost grows like $n!$. For $n = 20$ it is about $6.6 \cdot 10^{18}$ multiplications, centuries of work for a laptop, against about 5000 operations for elimination. The tests in `examples/A1/det` time the method and check that each step from $n$ to $n + 1$ multiplies the time by about $n + 1$. @sec:cramer shows the measured times.

::: pitfall pit:cofactor-sign
The minor $M_{ij}$ has no sign, the cofactor $C_{ij}$ has one. Forgetting the checkerboard sign is the most common error in cofactor expansions. Along row 2 the signs start with $-$.
:::

::: check chk:cofactors
1. Find the minor $M_{23}$ and the cofactor $C_{23}$ of $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$.
2. Compute $\det \begin{bmatrix} 5 & 0 & 0 \\ 1 & 2 & 3 \\ 4 & 0 & 1 \end{bmatrix}$ by expansion along a good row or column.
3. Show that expansion along the first row of a $2 \times 2$ matrix gives $ad - bc$.
:::
