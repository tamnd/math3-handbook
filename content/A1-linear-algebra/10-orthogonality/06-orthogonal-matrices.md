---
title: Orthogonal matrices
---

Turn a sheet of paper on a table, or flip it over. Each point keeps its distance to every other point, and each angle of a figure drawn on it stays the same. In $\mathbb{R}^n$ the linear maps that keep all lengths are given by square matrices whose columns are orthonormal. They are the rotations and the reflections and their products, and they are the matrices that you can apply to data without changing any distance. Their inverse is the transpose, so they cost nothing to undo.

## The definition

::: definition def:orthogonal-matrix (Orthogonal matrix)
An **orthogonal matrix** is a square $n \times n$ matrix $Q$ with $Q^{\mathsf T}Q = I$.
:::

::: lean def:orthogonal-matrix
:::

By @eq:orth-qtq the condition says that the columns of $Q$ are orthonormal, so they form an orthonormal basis of $\mathbb{R}^n$. The name is "orthogonal", although the columns are more: they are orthonormal. The name is old and we keep it.

::: example ex:orth-matrices (Orthogonal matrices)
1. The rotation by the angle $\theta$, $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$. Its columns are unit vectors, and their dot product is $-\cos\theta\sin\theta + \sin\theta\cos\theta = 0$.
2. Each [[permutation-matrix|permutation matrix]]. Its columns are the vectors $\mathbf{e}_1, \dots, \mathbf{e}_n$ in another order.
3. The matrix $\tfrac13\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$. Each column has length $\sqrt{1 + 4 + 4}/3 = 1$, and the dot products of the columns are $(2 + 2 - 4)/9$, $(2 - 4 + 2)/9$ and $(4 - 2 - 2)/9$, all 0.
4. The matrix $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ is not orthogonal. Its columns are orthogonal, but their length is $\sqrt2$. Divided by $\sqrt2$ it is orthogonal.
5. The shear $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ is not orthogonal, since $(1, 0) \cdot (1, 1) = 1$.
:::

## Lengths and angles are kept

::: proposition prop:orthogonal-matrix (Orthogonal matrices keep lengths)
For a square $n \times n$ matrix $Q$ these are equivalent:

1. $Q^{\mathsf T}Q = I$;
2. $QQ^{\mathsf T} = I$, that is, $Q$ is invertible and $Q^{-1} = Q^{\mathsf T}$;
3. $\lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert$ for every $\mathbf{x}$ in $\mathbb{R}^n$;
4. $(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x} \cdot \mathbf{y}$ for all $\mathbf{x}$, $\mathbf{y}$ in $\mathbb{R}^n$.
:::

::: proof
Parts 1 and 2 are equivalent by @thm:one-sided-inverse: for square matrices, $Q^{\mathsf T}Q = I$ makes $Q^{\mathsf T}$ the inverse of $Q$, and then $QQ^{\mathsf T} = I$ too; the converse is the same with $Q^{\mathsf T}$ in place of $Q$.

Part 1 gives part 4 by @eq:transpose-dot: $(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x}^{\mathsf T}Q^{\mathsf T}Q\mathbf{y} = \mathbf{x}^{\mathsf T}\mathbf{y}$. Part 4 with $\mathbf{y} = \mathbf{x}$ gives part 3.

Part 3 gives part 4 by a trick called [polarization]{.idx}. By @prop:orth-pythagoras, $\mathbf{x} \cdot \mathbf{y} = \tfrac12(\lVert \mathbf{x} + \mathbf{y} \rVert^2 - \lVert \mathbf{x} \rVert^2 - \lVert \mathbf{y} \rVert^2)$, so the dot product is known once the lengths are. With part 3 and $Q\mathbf{x} + Q\mathbf{y} = Q(\mathbf{x} + \mathbf{y})$,
$$ (Q\mathbf{x}) \cdot (Q\mathbf{y}) = \tfrac12\left(\lVert Q(\mathbf{x} + \mathbf{y}) \rVert^2 - \lVert Q\mathbf{x} \rVert^2 - \lVert Q\mathbf{y} \rVert^2\right) = \tfrac12\left(\lVert \mathbf{x} + \mathbf{y} \rVert^2 - \lVert \mathbf{x} \rVert^2 - \lVert \mathbf{y} \rVert^2\right) = \mathbf{x} \cdot \mathbf{y} . $$
Part 4 gives part 1: the entry $(i, j)$ of $Q^{\mathsf T}Q$ is $(Q\mathbf{e}_i) \cdot (Q\mathbf{e}_j) = \mathbf{e}_i \cdot \mathbf{e}_j$, which is 1 for $i = j$ and 0 otherwise.
:::

::: lean prop:orthogonal-matrix
:::

By part 4, an orthogonal matrix also keeps angles, since the cosine of an angle is a quotient of a dot product by lengths. By part 2, the rows of an orthogonal matrix are orthonormal too. This is not easy to see from the entries: for the $3 \times 3$ example above, the rows are the columns again, but for a rotation by $30^\circ$ the rows and columns differ, and both are orthonormal.

::: proposition prop:orth-matrix-group (Products, inverses and determinants)
Let $Q$, $Q_1$ and $Q_2$ be orthogonal $n \times n$ matrices. Then $Q_1Q_2$ and $Q^{-1} = Q^{\mathsf T}$ are orthogonal, and $\det Q = 1$ or $\det Q = -1$.
:::

::: proof
$(Q_1Q_2)^{\mathsf T}(Q_1Q_2) = Q_2^{\mathsf T}Q_1^{\mathsf T}Q_1Q_2 = Q_2^{\mathsf T}Q_2 = I$, by @prop:transpose-product. For the inverse, $(Q^{\mathsf T})^{\mathsf T}Q^{\mathsf T} = QQ^{\mathsf T} = I$ by part 2 of @prop:orthogonal-matrix. For the determinant, @thm:det-product and @prop:det-transpose give $1 = \det I = \det(Q^{\mathsf T}Q) = \det Q^{\mathsf T} \det Q = (\det Q)^2$.
:::

::: lean prop:orth-matrix-group
:::

Chapter 7 read $|\det A|$ as the factor by which $A$ scales volumes. An orthogonal matrix keeps lengths and angles, so it keeps the unit cube a unit cube, and the factor is 1. The sign tells whether $Q$ keeps the orientation ($\det Q = 1$) or turns it over ($\det Q = -1$).

## The plane

In the plane there are two kinds, and @fig:orthogonal-maps shows one of each.

::: proposition prop:orth-two-by-two (Orthogonal matrices of size 2)
Each orthogonal $2 \times 2$ matrix is one of
$$ \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \ (\det = 1), \qquad \begin{bmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{bmatrix} \ (\det = -1) $$
for some angle $\theta$. The first is the rotation by $\theta$. The second is the reflection across the line through the origin at the angle $\theta/2$.
:::

::: proof
The first column is a unit vector, so it is $(\cos\theta, \sin\theta)$ for some $\theta$. The second column is a unit vector orthogonal to it. The vectors orthogonal to $(\cos\theta, \sin\theta)$ form a line by @thm:complement, the line through $(-\sin\theta, \cos\theta)$, and the two unit vectors on it are $\pm(-\sin\theta, \cos\theta)$. These give the two matrices, with the determinants $\cos^2\theta + \sin^2\theta = 1$ and $-\cos^2\theta - \sin^2\theta = -1$.

For the second matrix $F$, let $\mathbf{u} = (\cos\frac\theta2, \sin\frac\theta2)$ and $\mathbf{u}' = (-\sin\frac\theta2, \cos\frac\theta2)$. The formulas for the cosine and sine of $\theta - \frac\theta2$ give $F\mathbf{u} = \mathbf{u}$ and $F\mathbf{u}' = -\mathbf{u}'$. So $F$ keeps the line of $\mathbf{u}$ and turns over the line orthogonal to it, which is the reflection across the line of $\mathbf{u}$.
:::

::: lean prop:orth-two-by-two
:::

::: figure fig:orthogonal-maps {fig=a1-orthogonal-maps width=0.95}
The two kinds of orthogonal matrices of size 2. (a) The rotation by $60^\circ$ has determinant 1, and the turned flag points the same way round. (b) The reflection across the dashed line at $30^\circ$, with $\theta = 60^\circ$ in @prop:orth-two-by-two, has determinant $-1$, and the flag points the other way round.
:::

In $\mathbb{R}^3$ an orthogonal matrix with determinant 1 is a rotation about an axis. The axis is a line of vectors with $Q\mathbf{v} = \mathbf{v}$, the eigenvectors with eigenvalue 1 in the language of Chapter 8. Each orthogonal matrix of size $n$ is a product of at most $n$ reflections; @exr:orth-cartan-dieudonne asks you to prove this with the reflections of the next section.

::: example ex:orth-symmetric-reflection (A symmetric orthogonal matrix)
Let $Q = \tfrac13\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$, the matrix of @ex:orth-matrices. It is symmetric, so $Q^{\mathsf T}Q = Q^2 = I$: doing it twice gives the identity, as a reflection does. Indeed, with $\mathbf{u} = (1, -1, -1)/\sqrt3$,
$$ \mathbf{u}\mathbf{u}^{\mathsf T} = \frac13\begin{bmatrix} 1 & -1 & -1 \\ -1 & 1 & 1 \\ -1 & 1 & 1 \end{bmatrix}, \qquad I - 2\mathbf{u}\mathbf{u}^{\mathsf T} = \frac13\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix} = Q . $$
The matrix $\mathbf{u}\mathbf{u}^{\mathsf T}$ is the projection on the line of $\mathbf{u}$ by @eq:orth-line-matrix. So $Q\mathbf{x} = \mathbf{x} - 2(\mathbf{u} \cdot \mathbf{x})\mathbf{u}$ takes away twice the part of $\mathbf{x}$ along $\mathbf{u}$: it is the reflection across the plane $\mathbf{u}^{\perp}$, the plane $x - y - z = 0$. For $\mathbf{x} = (1, 1, 1)$, $Q\mathbf{x} = \tfrac13(5, 1, 1)$. Check the length: $\lVert \mathbf{x} \rVert^2 = 3$ and $\lVert Q\mathbf{x} \rVert^2 = (25 + 1 + 1)/9 = 3$. Check the determinant: by cofactors along the first row, $27\det Q = 1(1 - 4) - 2(2 + 4) + 2(-4 - 2) = -27$, so $\det Q = -1$, as for each reflection.
:::

::: pitfall pit:orth-columns-orthonormal
"Orthogonal columns" is not enough. The matrix $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ has orthogonal columns but $Q^{\mathsf T}Q = 2I$, and it doubles the area and scales lengths by $\sqrt2$. Divide each column by its length first.
:::

::: pitfall pit:orth-det-not-enough
A determinant of $\pm1$ does not make a matrix orthogonal. The shear $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ has determinant 1 and keeps areas, but it stretches $(0, 1)$ to $(1, 1)$, of length $\sqrt2$.
:::

::: pitfall pit:orth-tall-q
If $Q$ is $m \times n$ with orthonormal columns and $m > n$, then $Q^{\mathsf T}Q = I_n$ but $QQ^{\mathsf T} \neq I_m$. The product $QQ^{\mathsf T}$ is the projection matrix on $C(Q)$, and it has rank $n < m$. Such a $Q$ still keeps lengths, $\lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert$, but it is not an orthogonal matrix, since it is not square.
:::

::: check chk:orthogonal-matrices
1. For which numbers $a$ and $b$ is $\begin{bmatrix} a & b \\ \tfrac35 & \tfrac45 \end{bmatrix}$ orthogonal?
2. Let $Q$ be orthogonal. What are $\det Q^{\mathsf T}$, $\det Q^{-1}$ and $\det Q^3$?
3. The orthogonal matrix $Q$ sends $\mathbf{x}$ to $(3, 4, 12)$. What is $\lVert \mathbf{x} \rVert$?
:::
