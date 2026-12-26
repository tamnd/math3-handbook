---
title: The characteristic polynomial
---

In @ex:eig-test we tested a number $\lambda$ by asking whether $(A - \lambda I)\mathbf{v} = \mathbf{0}$ has a nonzero solution. Chapter 7 turns this test into one equation. A square matrix has a nonzero null space exactly when it is not invertible, and by @thm:det-invertible exactly when its determinant is 0. So we look for the numbers $\lambda$ that make a determinant vanish. For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$,
$$ \det(\lambda I - A) = \begin{vmatrix} \lambda - 4 & -1 \\ -2 & \lambda - 3 \end{vmatrix} = (\lambda - 4)(\lambda - 3) - 2 = \lambda^2 - 7\lambda + 10 . $$
This is a polynomial in $\lambda$, and it factors as $(\lambda - 5)(\lambda - 2)$. Its roots 5 and 2 are the two eigenvalues we found by trial, and now we know that there are no others.

## The polynomial

::: definition def:characteristic-polynomial (Characteristic polynomial)
Let $A$ be an $n \times n$ matrix. The **characteristic polynomial** of $A$ is
$$ p_A(\lambda) = \det(\lambda I - A) . $$ {#eq:eig-charpoly}
The equation $p_A(\lambda) = 0$ is the [characteristic equation]{.idx} of $A$.
:::

::: lean def:characteristic-polynomial
:::

Many books use $\det(A - \lambda I)$ instead. The two differ by the factor $(-1)^n$, since $A - \lambda I = -(\lambda I - A)$ and $\det(-M) = (-1)^n \det M$ for an $n \times n$ matrix $M$. So they have the same roots. We use $\det(\lambda I - A)$ because its first coefficient is 1, as the next proposition shows, and because Lean and Mathlib use it too.

::: theorem thm:eigenvalue-root (Eigenvalues are roots)
Let $A$ be an $n \times n$ matrix and $\lambda$ a number. Then $\lambda$ is an eigenvalue of $A$ exactly when $p_A(\lambda) = 0$.
:::

::: proof
By @def:eigenvalue, $\lambda$ is an eigenvalue exactly when there is a $\mathbf{v} \neq \mathbf{0}$ with $A\mathbf{v} = \lambda\mathbf{v}$, that is, with $(\lambda I - A)\mathbf{v} = \mathbf{0}$. By @thm:invertible-elementary such a $\mathbf{v}$ exists exactly when $\lambda I - A$ is not invertible. By @thm:det-invertible this holds exactly when $\det(\lambda I - A) = 0$.
:::

::: lean thm:eigenvalue-root
:::

So the search for eigenvalues is the search for the roots of one polynomial. Its simplest coefficient is a number you met in @exr:trace-ab and in Chapter 6.

::: definition def:trace (Trace)
The **trace** of an $n \times n$ matrix $A$ is the sum of its diagonal entries,
$$ \operatorname{tr} A = a_{11} + a_{22} + \dots + a_{nn} . $$
:::

::: lean def:trace
:::

The trace of $\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ is 7, and its determinant is 10. These are the numbers in $\lambda^2 - 7\lambda + 10$. The next proposition says that this is no accident, and it says what the other coefficients are for each $n$. A [principal minor]{.idx} of $A$ of size $k$ is the determinant of the $k \times k$ matrix $A_T$ that keeps the rows and the columns with the numbers in a set $T$ of $k$ indices. For a $3 \times 3$ matrix, the principal minors of size 2 are the minors $M_{11}$, $M_{22}$ and $M_{33}$ of Chapter 7, and the principal minors of size 1 are the diagonal entries.

::: proposition prop:eig-charpoly-coefficients (The coefficients)
Let $A$ be an $n \times n$ matrix. Then
$$ p_A(\lambda) = \lambda^n - s_1 \lambda^{n-1} + s_2 \lambda^{n-2} - \dots + (-1)^n s_n , $$
where $s_k$ is the sum of all principal minors of $A$ of size $k$. In particular $p_A$ has degree $n$ and leading coefficient 1, the coefficient of $\lambda^{n-1}$ is $-\operatorname{tr} A$, and the constant term is $p_A(0) = (-1)^n \det A$.
:::

::: proof
This proof takes some work. On a first reading you can check the cases $n = 2$ and $n = 3$ by hand and come back to it later.

Column $j$ of $\lambda I - A$ is $\lambda\mathbf{e}_j - \mathbf{a}_j$, where $\mathbf{a}_j$ is column $j$ of $A$. The determinant is linear in each column, by the rules of Chapter 7 and @prop:det-transpose. Split each of the $n$ columns into its two parts. This writes $\det(\lambda I - A)$ as a sum of $2^n$ determinants, one for each set $S$ of columns where we take the part $\lambda\mathbf{e}_j$:
$$ \det(\lambda I - A) = \sum_{S} \lambda^{|S|} \det M_S , $$
where $M_S$ has the column $\mathbf{e}_j$ for $j$ in $S$ and the column $-\mathbf{a}_j$ for $j$ not in $S$. Expand $\det M_S$ by cofactors (@prop:cofactor-expansion) along a column $\mathbf{e}_j$ with $j$ in $S$. That column has one nonzero entry, a 1 in row $j$, with the sign $(-1)^{j+j} = 1$. So $\det M_S$ is the determinant of $M_S$ without row $j$ and column $j$. In the smaller matrix, the other columns $\mathbf{e}_i$ with $i$ in $S$ still have their 1 on the diagonal. Repeat for each element of $S$. What is left is the matrix $-A$ with only the rows and columns in the set $T$ of indices not in $S$, so $\det M_S = \det(-A_T) = (-1)^{|T|} \det A_T$. When $T$ is empty, $S$ has all $n$ columns, $M_S = I$, and $\det M_S = 1$. Group the terms by $k = |T|$, so that $|S| = n - k$:
$$ \det(\lambda I - A) = \sum_{k=0}^{n} (-1)^k \Big( \sum_{|T| = k} \det A_T \Big) \lambda^{n-k} , $$
which is the formula. For $k = 1$, the principal minors of size 1 are the diagonal entries, and their sum is $\operatorname{tr} A$. For $k = n$, the only set is $T = \{1, \dots, n\}$, with $\det A_T = \det A$.
:::

::: lean prop:eig-charpoly-coefficients
:::

A polynomial of degree $n$ has at most $n$ roots. With @thm:eigenvalue-root this gives the first count.

::: corollary cor:eig-at-most-n (At most $n$ eigenvalues)
An $n \times n$ matrix has at most $n$ distinct eigenvalues.
:::

::: lean cor:eig-at-most-n
:::

For small matrices the proposition gives the polynomial with a few minors and no expansion of $\det(\lambda I - A)$:
$$ \begin{aligned} n = 2: &\quad p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A , \\ n = 3: &\quad p_A(\lambda) = \lambda^3 - (\operatorname{tr} A)\lambda^2 + (M_{11} + M_{22} + M_{33})\lambda - \det A . \end{aligned} $$ {#eq:eig-charpoly-small}

::: algorithm alg:charpoly-small (Characteristic polynomial of a small matrix)
1. compute $t = \operatorname{tr} A$ and $d = \det A$
2. if $n = 2$, return the coefficients $1, -t, d$
3. if $n = 3$, compute $m = M_{11} + M_{22} + M_{33}$ and return $1, -t, m, -d$
:::

In Go, for a $3 \times 3$ matrix:

```go file=examples/A1/eigen/charpoly.go region=three
t := a[0][0] + a[1][1] + a[2][2]         // the trace
m := a[1][1]*a[2][2] - a[1][2]*a[2][1] + // M11
    a[0][0]*a[2][2] - a[0][2]*a[2][0] + // M22
    a[0][0]*a[1][1] - a[0][1]*a[1][0] // M33
d := a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) -
    a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) +
    a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]) // det A along row 1
return [4]float64{1, -t, m, -d}
```

::: example ex:eig-three-by-three (A $3 \times 3$ matrix)
Let $B = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$. Its trace is 7. The minors are $M_{11} = 3 \cdot 2 - 1 \cdot 1 = 5$, $M_{22} = 2 \cdot 2 - 0 \cdot 0 = 4$ and $M_{33} = 2 \cdot 3 - 1 \cdot 1 = 5$, with the sum 14. Along the first row, $\det B = 2 \cdot 5 - 1 \cdot 2 + 0 = 8$. So
$$ p_B(\lambda) = \lambda^3 - 7\lambda^2 + 14\lambda - 8 . $$
A root that is a whole number divides the constant term 8. Try $\lambda = 1$: $1 - 7 + 14 - 8 = 0$. Divide by $\lambda - 1$ to get $\lambda^2 - 6\lambda + 8 = (\lambda - 2)(\lambda - 4)$. The eigenvalues are 1, 2 and 4. @fig:charpoly-graph shows the graph of $p_B$ and its three crossings of the axis. As checks, $1 + 2 + 4 = 7 = \operatorname{tr} B$ and $1 \cdot 2 \cdot 4 = 8 = \det B$.
:::

::: figure fig:charpoly-graph {fig=a1-charpoly-graph width=0.7}
The graph of $p_B(\lambda) = \lambda^3 - 7\lambda^2 + 14\lambda - 8$ for the matrix $B$ of @ex:eig-three-by-three. It crosses the axis at the eigenvalues 1, 2 and 4, and it meets the vertical axis at $p_B(0) = -\det B = -8$.
:::

The checks at the end of the example are a general fact, which @thm:trace-det-eigenvalues proves for every $n$: the eigenvalues add up to the trace and multiply to the determinant. For $n = 2$ you can see it now. If $p_A(\lambda) = (\lambda - \lambda_1)(\lambda - \lambda_2) = \lambda^2 - (\lambda_1 + \lambda_2)\lambda + \lambda_1\lambda_2$, then comparing with @eq:eig-charpoly-small gives $\lambda_1 + \lambda_2 = \operatorname{tr} A$ and $\lambda_1\lambda_2 = \det A$.

## Triangular matrices

::: proposition prop:eig-triangular (Eigenvalues of a triangular matrix)
The eigenvalues of an upper or lower triangular matrix are its diagonal entries.
:::

::: proof
If $A$ is triangular, so is $\lambda I - A$, with the diagonal entries $\lambda - a_{ii}$. By @prop:triangular-det, $p_A(\lambda) = (\lambda - a_{11})(\lambda - a_{22}) \cdots (\lambda - a_{nn})$, whose roots are $a_{11}, \dots, a_{nn}$. Apply @thm:eigenvalue-root.
:::

::: lean prop:eig-triangular
:::

This is why @pit:eig-row-operations matters. Elimination makes $A$ triangular, and the diagonal of the result is easy to read, but it is the diagonal of another matrix with other eigenvalues.

## The trace and the determinant of a $2 \times 2$ matrix

For $n = 2$ the quadratic formula finds the eigenvalues from $t = \operatorname{tr} A$ and $d = \det A$, with no other entries:
$$ \lambda = \frac{t \pm \sqrt{t^2 - 4d}}{2} . $$ {#eq:eig-quadratic}
The sign of $t^2 - 4d$ sorts the $2 \times 2$ matrices into three kinds. If $t^2 > 4d$, there are two distinct real eigenvalues. If $t^2 = 4d$, there is one real eigenvalue $t/2$, a double root. If $t^2 < 4d$, there is no real eigenvalue, and @sec:complex-eigenvalues finds two complex ones. @fig:trace-det-plane draws each matrix as the point $(t, d)$ of a plane, where the parabola $d = t^2/4$ separates the kinds.

::: figure fig:trace-det-plane {fig=a1-trace-det-plane width=0.75}
The trace-determinant plane. A $2 \times 2$ matrix is the point $(\operatorname{tr} A, \det A)$. Below the parabola $d = t^2/4$ the eigenvalues are real and distinct, on it they are equal, and above it they are complex. The points are the matrix $A$ of this chapter at $(7, 10)$, the projection $P$ at $(1, 0)$, the reflection $R$ at $(0, -1)$, the shear $S$ at $(2, 1)$ on the parabola, and the rotation $Q$ at $(0, 1)$.
:::

## Matrices with the same polynomial

Chapter 6 calls $A$ and $P^{-1}AP$, for an invertible $P$, [[similar-matrices|similar]] (@def:similar), and shows that they are the matrices of one linear map in two bases. They should then have the same eigenvalues, since an eigenvector is a property of the map and not of the basis. The characteristic polynomial confirms this, and it extends @prop:similar-trace.

::: proposition prop:similar-charpoly (One polynomial for $A$ and $P^{-1}AP$)
Let $A$ be an $n \times n$ matrix and $P$ an invertible $n \times n$ matrix. Then $P^{-1}AP$ and $A$ have the same characteristic polynomial. So they have the same eigenvalues, the same trace and the same determinant.
:::

::: proof
Since $P^{-1}(\lambda I)P = \lambda I$, we have $\lambda I - P^{-1}AP = P^{-1}(\lambda I - A)P$. By the product rule @thm:det-product,
$$ \det(\lambda I - P^{-1}AP) = \det P^{-1} \det(\lambda I - A) \det P = \det(\lambda I - A) , $$
because $\det P^{-1} \det P = \det I = 1$. The eigenvalues are the roots (@thm:eigenvalue-root), and the trace and the determinant are coefficients (@prop:eig-charpoly-coefficients).
:::

::: lean prop:similar-charpoly
:::

The converse fails, as in @pit:similar-invariants. The identity $I$ and the shear $S$ both have the polynomial $(\lambda - 1)^2$, but $P^{-1}IP = I$ for every $P$, so no change of basis turns $I$ into $S$.

::: remark rem:eig-no-formula (How programs find eigenvalues)
For $n \le 4$ there are formulas for the roots of a polynomial, and for $n \ge 5$ there are none in general. The trouble comes earlier. A small change of a coefficient of a polynomial can move its roots far, so a program that computes $p_A$ and then its roots loses accuracy. Programs find eigenvalues by iterations that work on the matrix itself, such as the power method of @sec:power-method and the QR algorithm that Chapter 10 prepares [@trefethenbau1997, Lecture 25]. The characteristic polynomial is a tool for proofs and for small matrices by hand.
:::

::: pitfall pit:eig-lambda-diagonal
In $\lambda I - A$ the number $\lambda$ goes only on the diagonal. Writing $\det A - \lambda$ or subtracting $\lambda$ from every entry gives a wrong polynomial. For $\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, the correct matrix is $\begin{bmatrix} \lambda - 4 & -1 \\ -2 & \lambda - 3 \end{bmatrix}$.
:::

::: pitfall pit:eig-sum-product
The eigenvalues of $A + B$ are not the sums of the eigenvalues of $A$ and $B$, and those of $AB$ are not the products. Both $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $\begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ have only the eigenvalue 0, but their sum has the eigenvalues 1 and $-1$. Their product $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ has the eigenvalues 1 and 0, while every product of an eigenvalue of the first by an eigenvalue of the second is 0.
:::

::: check chk:eig-charpoly
1. Find the characteristic polynomial and the eigenvalues of $\begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}$.
2. A $3 \times 3$ matrix has the eigenvalues 1, 1 and 3. Find its trace and its determinant.
3. Without a computation, find the eigenvalues of $\begin{bmatrix} 2 & 7 & 1 \\ 0 & -1 & 4 \\ 0 & 0 & 5 \end{bmatrix}$.
:::
