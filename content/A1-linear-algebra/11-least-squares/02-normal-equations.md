---
title: The normal equations
---

In @ex:lsq-opening we found the residual from a normal vector of the plane $C(A)$. For the four points of @eq:lsq-four-points the column space is a plane in $\mathbb{R}^4$, and its orthogonal complement is a plane too, so there is no single normal vector to use. We need a route that works for any $A$. The residual must be orthogonal to each column of $A$, and these conditions are $n$ linear equations for $\hat{\mathbf{x}}$.

## The equations

The columns of $A$ are the rows of $A^{\mathsf T}$. So for a vector $\mathbf{r}$ of $\mathbb{R}^m$, entry $j$ of $A^{\mathsf T}\mathbf{r}$ is the dot product $\mathbf{a}_j \cdot \mathbf{r}$ of column $j$ with $\mathbf{r}$. Thus $\mathbf{r}$ is orthogonal to each column, and so to all of $C(A)$, exactly when $A^{\mathsf T}\mathbf{r} = \mathbf{0}$. This is $C(A)^{\perp} = N(A^{\mathsf T})$ of @prop:fundamental-orthogonality.

::: theorem thm:normal-equations (The normal equations)
Let $A$ be an $m \times n$ matrix and $\mathbf{b}$ a vector of $\mathbb{R}^m$. A vector $\hat{\mathbf{x}}$ of $\mathbb{R}^n$ is a least squares solution of $A\mathbf{x} = \mathbf{b}$ exactly when
$$ A^{\mathsf T}A\,\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b} . $$ {#eq:lsq-normal-equations}
:::

::: proof
By @prop:lsq-projection, $\hat{\mathbf{x}}$ is a least squares solution exactly when $A\hat{\mathbf{x}}$ is the orthogonal projection $\mathbf{p}$ of $\mathbf{b}$ on $C(A)$. The vector $A\hat{\mathbf{x}}$ always lies in $C(A)$. So by @def:orthogonal-projection and the uniqueness of the projection, $A\hat{\mathbf{x}} = \mathbf{p}$ exactly when $\mathbf{b} - A\hat{\mathbf{x}}$ lies in $C(A)^{\perp}$. By the remark above, this holds exactly when $A^{\mathsf T}(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}$, which is @eq:lsq-normal-equations.
:::

::: lean thm:normal-equations
:::

::: definition def:normal-equations (Normal equations)
For an $m \times n$ matrix $A$ and a vector $\mathbf{b}$ of $\mathbb{R}^m$, the $n \times n$ system $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}\mathbf{b}$ is the system of **normal equations** of $A\mathbf{x} = \mathbf{b}$.
:::

::: lean def:normal-equations
:::

The name says that the residual is normal, that is orthogonal, to the column space. The same equations appeared in @eq:orth-normal-equations as the equations for the coefficients of a projection. To get them from $A\mathbf{x} = \mathbf{b}$, multiply both sides on the left by $A^{\mathsf T}$. The new system is square, and @thm:least-squares-unique below shows that it always has a solution, even when $A\mathbf{x} = \mathbf{b}$ has none.

::: example ex:lsq-normal-opening (The opening example again)
For $A$ with the columns $(1, 1, 0)$ and $(0, 1, 1)$ and $\mathbf{b} = (1, 0, 0)$,
$$ A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{b} = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
The system $2x_1 + x_2 = 1$, $x_1 + 2x_2 = 0$ gives $x_1 = -2x_2$, then $-3x_2 = 1$, so $\hat{\mathbf{x}} = (\tfrac23, -\tfrac13)$, as in @ex:lsq-opening. The residual $\mathbf{r} = (\tfrac13, -\tfrac13, \tfrac13)$ satisfies $A^{\mathsf T}\mathbf{r} = (\tfrac13 - \tfrac13, -\tfrac13 + \tfrac13) = \mathbf{0}$.
:::

::: example ex:lsq-normal-line (Four points)
For the four points of @eq:lsq-four-points,
$$ A^{\mathsf T}A = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{b} = \begin{bmatrix} 1 + 2 + 2 + 4 \\ 0 + 2 + 4 + 12 \end{bmatrix} = \begin{bmatrix} 9 \\ 18 \end{bmatrix} . $$
The entries of $A^{\mathsf T}A$ are $4$ points, $\sum t_i = 6$ and $\sum t_i^2 = 14$. Subtract $\tfrac32$ times the first equation $4c + 6d = 9$ from the second $6c + 14d = 18$ to get $5d = 4.5$. So $d = 0.9$ and $c = (9 - 5.4)/4 = 0.9$, and the best line is $y = 0.9 + 0.9t$. @sec:fitting draws it.
:::

You can also find the normal equations with calculus. The sum of squares $E(\mathbf{x}) = \lVert \mathbf{b} - A\mathbf{x} \rVert^2$ is a polynomial of degree 2 in $x_1, \dots, x_n$, and at its least value each partial derivative is 0. The derivative with respect to $x_j$ is $-2\,\mathbf{a}_j \cdot (\mathbf{b} - A\mathbf{x})$, so the conditions are again $A^{\mathsf T}(\mathbf{b} - A\mathbf{x}) = \mathbf{0}$. Calculus shows that these conditions are necessary. The geometry of @thm:best-approximation shows more: each solution gives the least value, not only a flat point.

## When the solution is unique

The normal equations can have many solutions, as in @ex:lsq-not-unique. Whether they do depends only on the columns of $A$.

::: theorem thm:ata-invertible (The rank of $A^{\mathsf T}A$)
Let $A$ be an $m \times n$ matrix. Then $N(A^{\mathsf T}A) = N(A)$ and $\operatorname{rank}(A^{\mathsf T}A) = \operatorname{rank} A$. The $n \times n$ matrix $A^{\mathsf T}A$ is invertible exactly when the columns of $A$ are linearly independent.
:::

::: proof
If $A\mathbf{x} = \mathbf{0}$, then $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$. If $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$, then
$$ 0 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = (A\mathbf{x})^{\mathsf T}(A\mathbf{x}) = \lVert A\mathbf{x} \rVert^2 , $$
so $A\mathbf{x} = \mathbf{0}$. Thus $N(A^{\mathsf T}A) = N(A)$, as in @prop:orth-gram-invertible. Both matrices have $n$ columns, so by @thm:rank-nullity their ranks are $n$ minus the same nullity. The square matrix $A^{\mathsf T}A$ is invertible exactly when its null space is $\{\mathbf{0}\}$, that is when $N(A) = \{\mathbf{0}\}$, and by @prop:independence-test this says that the columns of $A$ are independent.
:::

::: lean thm:ata-invertible
:::

::: theorem thm:least-squares-unique (The set of least squares solutions)
Let $A$ be an $m \times n$ matrix and $\mathbf{b}$ a vector of $\mathbb{R}^m$. The normal equations always have a solution. If $\hat{\mathbf{x}}$ is one solution, the set of all least squares solutions is $\hat{\mathbf{x}} + N(A)$. If the columns of $A$ are independent, the least squares solution is unique:
$$ \hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}, \qquad A\hat{\mathbf{x}} = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b} = \mathbf{p} . $$
:::

::: proof
By @prop:lsq-projection a least squares solution exists, and by @thm:normal-equations it solves the normal equations. Now let $\hat{\mathbf{x}}$ be one solution. A vector $\mathbf{x}$ is another exactly when $A^{\mathsf T}A(\mathbf{x} - \hat{\mathbf{x}}) = \mathbf{0}$, that is when $\mathbf{x} - \hat{\mathbf{x}}$ lies in $N(A^{\mathsf T}A) = N(A)$ by @thm:ata-invertible. If the columns are independent, $N(A) = \{\mathbf{0}\}$ and $A^{\mathsf T}A$ is invertible, which gives the formula. The last equality is @eq:orth-projection-matrix.
:::

::: lean thm:least-squares-unique
:::

The matrix $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ is the projection matrix of @prop:orth-projection-matrix. The theorem says that the least squares fit $A\hat{\mathbf{x}}$ is $P\mathbf{b}$, and that the residual is $(I - P)\mathbf{b}$.

::: example ex:lsq-normal-dependent (Dependent columns)
In @ex:lsq-not-unique the columns are $(1, 1)$ and $(1, 1)$ and $\mathbf{b} = (1, 3)$. The normal equations are
$$ \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}\mathbf{x} = \begin{bmatrix} 4 \\ 4 \end{bmatrix} , $$
and their solutions are $(2, 0) + s(-1, 1)$ for all $s$. The null space $N(A)$ is the line through $(-1, 1)$, as the theorem says. Among these solutions, the one of least length is $(1, 1)$, since it is orthogonal to $(-1, 1)$. Chapter 13 finds this shortest solution for any $A$ with the singular value decomposition.
:::

::: example ex:lsq-through-origin (A line through the origin)
Fit $y = d\,t$ to points $(t_1, y_1), \dots, (t_m, y_m)$ with not all $t_i$ equal to $0$. Here $A$ is the single column $\mathbf{t} = (t_1, \dots, t_m)$, and the normal equation is the $1 \times 1$ system $(\mathbf{t} \cdot \mathbf{t})\,d = \mathbf{t} \cdot \mathbf{y}$. So
$$ \hat d = \frac{\mathbf{t} \cdot \mathbf{y}}{\mathbf{t} \cdot \mathbf{t}} = \frac{t_1 y_1 + \dots + t_m y_m}{t_1^2 + \dots + t_m^2} , $$
the coefficient of the projection of $\mathbf{y}$ on the line through $\mathbf{t}$. For the four points of @eq:lsq-four-points, $\hat d = 18/14 = 9/7$.
:::

## The volume of a parallelotope

The matrix $A^{\mathsf T}A$ holds the dot products $\mathbf{a}_i \cdot \mathbf{a}_j$ of the columns, so it knows their lengths and angles. It also knows the volume of the box they span. In Chapter 7, $|\det A|$ measured the volume spanned by $n$ vectors of $\mathbb{R}^n$ (@thm:det-volume). For $n$ vectors in $\mathbb{R}^m$ with $m > n$ there is no square matrix, but $A^{\mathsf T}A$ is square.

The $n$-dimensional volume of the parallelotope with the edges $\mathbf{a}_1, \dots, \mathbf{a}_n$ is base times height, again and again. Its 1-dimensional volume is the length $\lVert \mathbf{a}_1 \rVert$. Each new edge $\mathbf{a}_k$ multiplies the volume by its height, the length of the part $\mathbf{v}_k$ of $\mathbf{a}_k$ orthogonal to $\mathbf{a}_1, \dots, \mathbf{a}_{k-1}$. In the Gram-Schmidt process these lengths are the diagonal entries $r_{kk} = \lVert \mathbf{v}_k \rVert$ of $R$ (@thm:gram-schmidt). So the volume is $r_{11} r_{22} \cdots r_{nn}$.

::: proposition prop:lsq-gram-determinant (Volume from $A^{\mathsf T}A$)
Let $A$ be an $m \times n$ matrix with independent columns $\mathbf{a}_1, \dots, \mathbf{a}_n$. Then $\det(A^{\mathsf T}A) > 0$, and $\sqrt{\det(A^{\mathsf T}A)}$ is the $n$-dimensional volume $r_{11} \cdots r_{nn}$ of the parallelotope with the edges $\mathbf{a}_1, \dots, \mathbf{a}_n$. When $m = n$ it is $|\det A|$.
:::

::: proof
Write $A = QR$ as in @thm:qr. The columns of $Q$ are orthonormal, so $Q^{\mathsf T}Q = I$ and
$$ A^{\mathsf T}A = R^{\mathsf T}Q^{\mathsf T}QR = R^{\mathsf T}R . $$
By @thm:det-product and @prop:det-transpose, $\det(A^{\mathsf T}A) = (\det R)^2$. The matrix $R$ is upper triangular, so $\det R = r_{11} \cdots r_{nn} > 0$. When $m = n$, $\det(A^{\mathsf T}A) = \det(A^{\mathsf T})\det A = (\det A)^2$.
:::

::: lean prop:lsq-gram-determinant
:::

For two vectors the determinant is $\lVert \mathbf{a}_1 \rVert^2 \lVert \mathbf{a}_2 \rVert^2 - (\mathbf{a}_1 \cdot \mathbf{a}_2)^2 = \lVert \mathbf{a}_1 \rVert^2 \lVert \mathbf{a}_2 \rVert^2 \sin^2\theta$, the square of the base $\lVert \mathbf{a}_1 \rVert$ times the height $\lVert \mathbf{a}_2 \rVert \sin\theta$.

::: example ex:lsq-area (The area of the opening plane)
For the columns $(1, 1, 0)$ and $(0, 1, 1)$, $\det(A^{\mathsf T}A) = 2 \cdot 2 - 1 \cdot 1 = 3$. So the parallelogram they span has the area $\sqrt3$. The cross product of Chapter 1 agrees: $(1, 1, 0) \times (0, 1, 1) = (1, -1, 1)$ has the length $\sqrt3$. The cross product works only in $\mathbb{R}^3$, but $\sqrt{\det(A^{\mathsf T}A)}$ works in each $\mathbb{R}^m$.
:::

::: pitfall pit:lsq-no-inverse
Do not write $(A^{\mathsf T}A)^{-1} = A^{-1}(A^{\mathsf T})^{-1}$ when $A$ is not square. A non-square matrix has no inverse, and the rule $(BC)^{-1} = C^{-1}B^{-1}$ needs square invertible factors. If you apply it anyway, you get $\hat{\mathbf{x}} = A^{-1}\mathbf{b}$, which means nothing. When $A$ is square and invertible the rule holds, and then $\hat{\mathbf{x}} = A^{-1}\mathbf{b}$ is the ordinary solution with residual $\mathbf{0}$.
:::

::: pitfall pit:lsq-normal-accuracy
The normal equations are right in exact arithmetic, but a computer that forms $A^{\mathsf T}A$ can lose half of its digits. @sec:least-squares-qr shows how this happens and how the QR factorization avoids it.
:::

::: check chk:normal-equations
1. Write the normal equations for $x_1 = 1$, $x_2 = 1$, $x_1 + x_2 = 0$, and solve them.
2. Show that $A^{\mathsf T}A$ is symmetric for each matrix $A$.
3. A $5 \times 3$ matrix $A$ has rank 2. What is the dimension of the set of least squares solutions of $A\mathbf{x} = \mathbf{b}$?
4. Find the area of the parallelogram in $\mathbb{R}^4$ with the edges $(1, 1, 1, 1)$ and $(1, 0, 0, 1)$.
:::
