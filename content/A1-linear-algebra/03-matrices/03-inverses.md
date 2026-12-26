---
title: Inverses
---

The rotation by $90^\circ$ turns the plane a quarter turn. The rotation by $-90^\circ$ turns it back, so the product of the two matrices is $I$. A matrix that can be undone in this way is invertible, and the matrix that undoes it is its inverse.

::: definition def:inverse-matrix (Inverse matrix)
Let $A$ be an $n \times n$ matrix. An $n \times n$ matrix $B$ is an **inverse** of $A$ when
$$ AB = I \quad \text{and} \quad BA = I . $$
If $A$ has an inverse, $A$ is [invertible]{.idx}, and we write the inverse as $A^{-1}$. A square matrix with no inverse is [singular]{.idx}.
:::

::: lean def:inverse-matrix
:::

A matrix has at most one inverse. If $B$ and $C$ are both inverses of $A$, then
$$ B = BI = B(AC) = (BA)C = IC = C , $$
by @prop:product-rules. So the name $A^{-1}$ is fair. @fig:inverse-undo shows a matrix and its inverse, one after the other.

::: figure fig:inverse-undo {fig=a1-inverse-undo width=1.0}
A matrix and its inverse on the grid. (a) The grid and a house before the map. (b) After $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$. (c) After $A^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$, which brings each point back to its place.
:::

## Two by two matrices

For a $2 \times 2$ matrix there is a formula. Let
$$ A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \quad \text{and} \quad C = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}. $$
Multiply them: $AC = CA = (ad - bc) I$. So if $ad - bc \neq 0$, the inverse is $C$ divided by $ad - bc$:
$$ A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}. $$ {#eq:inverse-two}
The number $ad - bc$ is the [[determinant>|determinant]] of $A$, the subject of Chapter 7. If $ad - bc = 0$, then $AC = 0$, and $A$ has no inverse. An inverse $B$ would give $C = (BA)C = B(AC) = 0$, so $a = b = c = d = 0$, and the zero matrix has no inverse.

::: example ex:inverse-two (A two by two inverse)
For $A = \begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$, $ad - bc = 6 - 5 = 1$, so $A^{-1} = \begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$. Check one product: the first row of $AA^{-1}$ is $(2 \cdot 3 + 1 \cdot (-5), \; 2 \cdot (-1) + 1 \cdot 2) = (1, 0)$.
:::

The matrix $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ has $ad - bc = 4 - 4 = 0$. Its second column is twice its first, so it sends every vector to a multiple of $(1, 2)$. It flattens the plane onto a line, and no matrix can bring the plane back from a line. @fig:singular-collapse shows this collapse.

::: figure fig:singular-collapse {fig=a1-singular-collapse width=0.95}
A singular matrix. (a) The grid and three marked points. (b) The matrix $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ sends the whole plane onto the line through $(1, 2)$. The three marked points lie on one line $x + 2y = 2$, and all three go to the same point $(2, 4)$.
:::

## Inverses and systems

If $A$ is invertible, the system $A\mathbf{x} = \mathbf{b}$ has exactly one solution for each $\mathbf{b}$, namely $\mathbf{x} = A^{-1}\mathbf{b}$. It is a solution, because $A(A^{-1}\mathbf{b}) = I\mathbf{b} = \mathbf{b}$. It is the only one, because $A\mathbf{x} = \mathbf{b}$ gives $\mathbf{x} = A^{-1}A\mathbf{x} = A^{-1}\mathbf{b}$. In particular $A\mathbf{x} = \mathbf{0}$ has only the solution $\mathbf{x} = \mathbf{0}$.

The next theorem says that half of the definition is enough for a square matrix. It is not a formal fact about products. It uses the count of @cor:more-unknowns, and it fails for matrices that are not square: the $1 \times 2$ matrix $A = \begin{bmatrix} 1 & 0 \end{bmatrix}$ and the $2 \times 1$ matrix $B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ have $AB = I_1$, but $BA \neq I_2$.

::: theorem thm:one-sided-inverse (A one-sided inverse is an inverse)
Let $A$ and $B$ be $n \times n$ matrices with $AB = I$. Then $BA = I$, so $A$ and $B$ are invertible and $B = A^{-1}$.
:::

::: proof
First, $B\mathbf{x} = \mathbf{0}$ has only the solution $\mathbf{x} = \mathbf{0}$, since $B\mathbf{x} = \mathbf{0}$ gives $\mathbf{x} = I\mathbf{x} = AB\mathbf{x} = \mathbf{0}$. So the homogeneous system $B\mathbf{x} = \mathbf{0}$ has no free variable, and each of the $n$ columns of $B$ has a pivot. A square matrix with $n$ pivots has the reduced echelon form $I$, by @def:reduced-echelon-form. So for each $\mathbf{b}$, the system $B\mathbf{x} = \mathbf{b}$ reduces to $I\mathbf{x} = \mathbf{c}$ and has a solution, by @cor:consistency. Let $\mathbf{c}_j$ solve $B\mathbf{x} = \mathbf{e}_j$, and let $C$ be the matrix with the columns $\mathbf{c}_1, \dots, \mathbf{c}_n$. Then $BC = I$. Now
$$ A = AI = A(BC) = (AB)C = IC = C , $$
so $BA = BC = I$.
:::

::: lean thm:one-sided-inverse
:::

::: proposition prop:inverse-product (Inverse of a product)
If $A$ and $B$ are invertible $n \times n$ matrices, then $AB$ is invertible and
$$ (AB)^{-1} = B^{-1} A^{-1} . $$
:::

::: proof
By @prop:product-rules, $(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = AIA^{-1} = AA^{-1} = I$. By @thm:one-sided-inverse this one product is enough.
:::

::: lean prop:inverse-product
:::

The order turns around, as for socks and shoes: you put on the socks first and the shoes second, and you take off the shoes first. To undo $B$ then $A$, undo $A$ first and $B$ second.

## Inversion by Gauss-Jordan

The proof of @thm:one-sided-inverse is also a method. To find $A^{-1}$, solve the $n$ systems $A\mathbf{x} = \mathbf{e}_j$. All of them have the same matrix $A$, so we reduce them together: write the $n \times 2n$ matrix $[\,A \mid I\,]$ and row-reduce it. If the left half becomes $I$, the right half is $A^{-1}$. If the left half has fewer than $n$ pivots, $A$ is singular.

::: algorithm alg:inverse (Inverse by Gauss-Jordan)
1. form the $n \times 2n$ matrix $[\,A \mid I\,]$
2. row-reduce it with @alg:gauss-jordan
3. if the left half is $I$
4. | return the right half, which is $A^{-1}$
5. else report that $A$ is singular
:::

::: example ex:gauss-jordan-inverse (A three by three inverse)
Let $A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{bmatrix}$. Subtract row 1 from row 2, then row 2 from row 3:
$$ \left[\begin{array}{rrr|rrr} 1 & 1 & 0 & 1 & 0 & 0 \\ 1 & 2 & 1 & 0 & 1 & 0 \\ 0 & 1 & 2 & 0 & 0 & 1 \end{array}\right] \to \left[\begin{array}{rrr|rrr} 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & -1 & 1 & 0 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]. $$
Now clear above the pivots: subtract row 3 from row 2, then row 2 from row 1:
$$ \to \left[\begin{array}{rrr|rrr} 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & -2 & 2 & -1 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right] \to \left[\begin{array}{rrr|rrr} 1 & 0 & 0 & 3 & -2 & 1 \\ 0 & 1 & 0 & -2 & 2 & -1 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]. $$
So $A^{-1} = \begin{bmatrix} 3 & -2 & 1 \\ -2 & 2 & -1 \\ 1 & -1 & 1 \end{bmatrix}$. Check: row 1 of $A$ times column 1 of $A^{-1}$ is $3 - 2 + 0 = 1$, and row 2 of $A$ times column 1 is $3 - 4 + 1 = 0$.
:::

The Go listing uses the function `RREF` of @sec:row-reduction on the matrix $[\,A \mid I\,]$.

```go file=examples/A1/rref/inverse.go region=gaussjordan
n := len(a)
aug := make(Matrix, n) // the n by 2n matrix [a | I]
for i := range a {
    aug[i] = make([]float64, 2*n)
    copy(aug[i], a[i])
    aug[i][n+i] = 1
}
r, pivots := RREF(aug, tol)
if len(pivots) < n || pivots[n-1] != n-1 {
    return nil, ErrSingular // a pivot is missing on the left
}
inv := make(Matrix, n)
for i := range r {
    inv[i] = r[i][n:] // the left half is I, the right half is the inverse
}
return inv, nil
```

The cost is that of row reduction on $n$ rows and $2n$ columns, about $2n^3$ operations, three times the cost of one elimination. To solve one system $A\mathbf{x} = \mathbf{b}$, do not compute $A^{-1}$ and then $A^{-1}\mathbf{b}$: elimination on $[\,A \mid \mathbf{b}\,]$ is cheaper and loses fewer digits. @sec:lu shows how to solve many systems with one elimination.

::: pitfall pit:inverse-sum
The inverse of a sum is not the sum of the inverses. For example $I$ and $-I$ are invertible, but $I + (-I) = 0$ is not. Even when $A + B$ is invertible, $(A + B)^{-1}$ is in general not $A^{-1} + B^{-1}$: for $A = B = I$, the left side is $\tfrac12 I$ and the right side is $2I$.
:::

::: pitfall pit:inverse-order
$(AB)^{-1}$ is $B^{-1}A^{-1}$, not $A^{-1}B^{-1}$. The two agree only when $A^{-1}$ and $B^{-1}$ commute.
:::

::: check chk:inverses
1. Find the inverse of $\begin{bmatrix} 4 & 7 \\ 1 & 2 \end{bmatrix}$ by @eq:inverse-two, and check it.
2. For which numbers $t$ is $\begin{bmatrix} 1 & t \\ t & 4 \end{bmatrix}$ singular?
3. If $A^2 = I$, what is $A^{-1}$? Give a matrix other than $\pm I$ with $A^2 = I$.
:::
