---
title: Computing by elimination
---

The proof of @thm:det-unique computes a determinant with row operations. It does not need the reduced echelon form. An echelon form is enough, because the determinant of a triangular matrix is the product of its diagonal entries.

::: proposition prop:triangular-det (Triangular matrices)
If $A$ is upper triangular or lower triangular, then $\det A = a_{11} a_{22} \cdots a_{nn}$.
:::

::: proof
Let $A$ be upper triangular. Suppose first that no diagonal entry is 0. Subtract multiples of row $n$ from the rows above it to clear column $n$ above the diagonal. Then use row $n - 1$ to clear column $n - 1$ above the diagonal, and so on up to row 2. These operations do not change the determinant (@prop:axiom-consequences), and they do not change the diagonal, since row $k$ has zeros to the left of $a_{kk}$. The result is the diagonal matrix with $a_{11}, \dots, a_{nn}$ on its diagonal. Take the factor $a_{kk}$ out of each row $k$ by rule 1, and what is left is $\det I = 1$.

Now let $k$ be the last place with $a_{kk} = 0$. Row $k$ has zeros in columns $1$ to $k$. The rows below it have nonzero diagonal entries, and as above they clear the entries of row $k$ in the columns $k + 1, \dots, n$, one column at a time from the left, without changing the determinant. Row $k$ becomes zero, and $\det A = 0$, which is the product of the diagonal entries. For a lower triangular matrix, the same argument runs with the rows above in place of the rows below.
:::

::: lean prop:triangular-det
:::

So $\det \begin{bmatrix} 2 & 7 & -1 \\ 0 & 3 & 5 \\ 0 & 0 & 4 \end{bmatrix} = 2 \cdot 3 \cdot 4 = 24$, and the entries above the diagonal play no part. In particular $\det$ of a diagonal matrix is the product of its diagonal, and the elementary matrices of Chapter 3 have
$$ \det P_{ij} = -1, \qquad \det D_i(c) = c, \qquad \det E_{ij}(c) = 1 . $$ {#eq:det-elementary}
The first is part 2 of @prop:axiom-consequences applied to $I$; the other two are triangular.

## The product of the pivots

Elimination takes a square matrix to an upper triangular matrix $U$ by row exchanges and by adding multiples of rows. Each exchange changes the sign, and the additions change nothing. So the determinant of $A$ is the determinant of $U$ with a sign.

::: theorem thm:det-elimination (Determinants by elimination)
Let row operations take the $n \times n$ matrix $A$ to an upper triangular matrix $U$. Suppose that the operations make $s$ row exchanges and multiply rows by the nonzero numbers $c_1, \dots, c_k$, and that the other operations add multiples of rows. Then
$$ \det A = \frac{(-1)^s}{c_1 c_2 \cdots c_k}\, u_{11} u_{22} \cdots u_{nn} . $$
In particular, if elimination uses only exchanges and additions, then $\det A$ is $(-1)^s$ times the product of the diagonal entries of $U$.
:::

::: proof
By @prop:axiom-consequences and rule 1, each exchange multiplies the determinant by $-1$, each operation $R_i \to c_jR_i$ multiplies it by $c_j$, and each addition multiplies it by 1. So $\det U = (-1)^s c_1 \cdots c_k \det A$. Divide by $(-1)^s c_1 \cdots c_k \neq 0$, and use @prop:triangular-det for $\det U$.
:::

::: lean thm:det-elimination
:::

If $A$ is invertible, the diagonal entries of $U$ are the $n$ [[pivot|pivots]], and the theorem says that the determinant is the product of the pivots, with the sign $(-1)^s$. If $A$ is not invertible, some diagonal entry of $U$ is 0, and $\det A = 0$.

::: example ex:det-elimination (Elimination with no exchange)
Let $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}$. The steps $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 + R_1$ give the rows $(0, -8, -2)$ and $(0, 8, 3)$. Then $R_3 \to R_3 + R_2$ gives $(0, 0, 1)$. The pivots are $2$, $-8$ and $1$, and
$$ \det A = 2 \cdot (-8) \cdot 1 = -16 . $$
:::

::: example ex:det-exchange (Elimination with an exchange)
Let $A = \begin{bmatrix} 0 & 2 & 1 \\ 1 & 1 & 1 \\ 2 & 0 & 3 \end{bmatrix}$. The entry $(1, 1)$ is 0, so exchange rows 1 and 2. Then $R_3 \to R_3 - 2R_1$ gives $(0, -2, 1)$, and $R_3 \to R_3 + R_2$ gives $(0, 0, 2)$. The diagonal is $1, 2, 2$, and one exchange gives the sign $-1$: $\det A = -4$.
:::

The second-difference matrix $K_n$ of @sec:lu has the pivots $2, \tfrac32, \tfrac43, \dots, \tfrac{n+1}{n}$ and needs no exchange. The product telescopes:
$$ \det K_n = \frac{2}{1} \cdot \frac{3}{2} \cdot \frac{4}{3} \cdots \frac{n+1}{n} = n + 1 . $$ {#eq:det-second-difference}
This is the number that @exr:second-difference-lu of Chapter 3 found.

## Elimination as a change of shape

Each addition of a multiple of a row is a shear of the parallelepiped on the rows. It keeps the volume and moves one edge along a line parallel to another edge. A full elimination, first down and then up, turns the parallelepiped into a box whose edges lie along the axes and have the pivots as their lengths. @fig:elimination-volume shows the two steps for a $2 \times 2$ matrix.

::: figure fig:elimination-volume {fig=a1-elimination-volume width=1.0}
Elimination as two shears, for the rows $(2, 1)$ and $(1, 3)$ of a matrix with determinant 5. (a) The parallelogram on the rows. (b) After $R_2 \to R_2 - \tfrac12 R_1$ the second edge is $(0, \tfrac52)$, and the tip moved along a line parallel to the first edge. (c) After $R_1 \to R_1 - \tfrac25 R_2$ the first edge is $(2, 0)$. The rectangle has the sides $2$ and $\tfrac52$, the pivots, and the area $5$ at each step.
:::

## The method and its cost

::: algorithm alg:det-elimination (Determinant by elimination)
1. set $U = A$ and $d = 1$
2. for $k = 1, 2, \dots, n$
3. | choose the row $p \ge k$ with the largest $|u_{pk}|$
4. | if $u_{pk} = 0$, return $0$
5. | if $p \neq k$, exchange rows $p$ and $k$ of $U$ and set $d = -d$
6. | set $d = d \cdot u_{kk}$
7. | for $i = k + 1, \dots, n$, set $R_i \to R_i - (u_{ik}/u_{kk}) R_k$ in $U$
8. return $d$
:::

Step 3 is the partial pivoting of @sec:lu: it picks the largest entry as the pivot to keep round-off small. In Go, with the same steps:

```go file=examples/A1/det/det.go region=pivots
n := len(a)
u := clone(a)
d := 1.0
for k := 0; k < n; k++ {
    p := k // the row with the largest entry in column k
    for i := k + 1; i < n; i++ {
        if math.Abs(u[i][k]) > math.Abs(u[p][k]) {
            p = i
        }
    }
    if u[p][k] == 0 {
        return 0 // no pivot in column k: the matrix is singular
    }
    if p != k {
        u[k], u[p] = u[p], u[k] // a row exchange changes the sign
        d = -d
    }
    d *= u[k][k] // the pivot is a factor of det A
    for i := k + 1; i < n; i++ {
        f := u[i][k] / u[k][k]
        for j := k + 1; j < n; j++ {
            u[i][j] -= f * u[k][j] // adding a multiple of a row changes nothing
        }
    }
}
return d
```

The work is the forward elimination of @prop:elimination-count without the right side: about $\tfrac23 n^3$ operations. For $n = 1000$ this is less than $10^9$ operations, a fraction of a second on a laptop. Every program that computes determinants of large matrices does it this way, or from an $LU$ factorization that it has already computed. If $PA = LU$, then $\det A$ is $\det P = \pm 1$ times the product of the diagonal of $U$.

::: pitfall pit:scaled-rows
If you divide a row by its pivot during elimination, to make the pivot 1, you multiply the determinant by a number. Keep the factor, as in @thm:det-elimination, or do not scale rows at all.
:::

::: pitfall pit:small-det
A small determinant does not mean that a matrix is close to a singular one. The matrix $0.1\, I$ of size 100 has $\det = 10^{-100}$, but it is a harmless multiple of $I$, and its inverse is $10\, I$. A determinant changes with the scale of the matrix, as @pit:det-scalar shows. Chapter 13 measures closeness to a singular matrix with the condition number.
:::

::: check chk:det-elimination
1. Compute $\det \begin{bmatrix} 1 & 2 & 3 \\ 2 & 5 & 7 \\ 1 & 4 & 9 \end{bmatrix}$ by elimination.
2. Elimination on $A$ needs two row exchanges and gives the pivots $3$, $-1$, $2$. Find $\det A$.
3. Why is the determinant of an upper triangular matrix with a zero on its diagonal equal to 0?
:::
