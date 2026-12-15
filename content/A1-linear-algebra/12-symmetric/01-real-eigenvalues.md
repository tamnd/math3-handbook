---
title: Real eigenvalues and perpendicular eigenvectors
---

Recall from @def:eigenvalue that $\lambda$ is an eigenvalue of the square matrix $A$ when $A\mathbf{x} = \lambda\mathbf{x}$ for some vector $\mathbf{x} \neq \mathbf{0}$, and that the eigenvalues are the roots of the characteristic polynomial $\det(A - \lambda I)$. Two examples show what can go wrong for a matrix that is not symmetric.

The rotation $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ turns every vector by $90^\circ$, so no real vector keeps its direction. Its characteristic polynomial is $\lambda^2 + 1$, with the roots $i$ and $-i$. The matrix $A = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$ has the real eigenvalues 2 and 1, with the eigenvectors $(1, 0)$ and $(-1, 1)$. These two vectors make an angle of $135^\circ$, so the lines that they span cross at $45^\circ$.

Now take the symmetric matrix $S = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Its characteristic polynomial is $(2 - \lambda)^2 - 1 = (\lambda - 3)(\lambda - 1)$. The eigenvalue 3 has the eigenvector $(1, 1)$, and the eigenvalue 1 has the eigenvector $(-1, 1)$. Their dot product is $-1 + 1 = 0$: the eigenvectors are perpendicular. @fig:orthogonal-eigenvectors puts the two cases side by side.

::: figure fig:orthogonal-eigenvectors {fig=a1-orthogonal-eigenvectors width=0.95}
Eigenvector lines of two matrices. (a) For the symmetric $S$ the lines of the eigenvectors $(1, 1)$ and $(-1, 1)$ meet at a right angle. (b) For $A$, which is not symmetric, the lines of $(1, 0)$ and $(-1, 1)$ meet at $45^\circ$.
:::

The two facts of this example hold for every real symmetric matrix. The proof of the first one uses complex numbers, because a priori a root of the characteristic polynomial can be complex.

## Complex vectors

A complex number is $z = a + bi$ with real $a$, $b$ and $i^2 = -1$. Its [conjugate]{.idx} is $\bar z = a - bi$, and $\bar z z = a^2 + b^2 = |z|^2$ is real and at least 0, with $|z|^2 = 0$ only for $z = 0$. The conjugate of a product is the product of the conjugates, and $z$ is real exactly when $\bar z = z$.

A complex vector $\mathbf{x} = (x_1, \dots, x_n)$ has complex entries, and $\bar{\mathbf{x}}$ is the vector of their conjugates. Then
$$ \bar{\mathbf{x}}^{\mathsf T}\mathbf{x} = \bar x_1 x_1 + \dots + \bar x_n x_n = |x_1|^2 + \dots + |x_n|^2 , $$ {#eq:sym-complex-length}
a real number that is positive when $\mathbf{x} \neq \mathbf{0}$. For a real vector it is the squared length $\|\mathbf{x}\|^2$. Elimination works with complex numbers in the same way as with real numbers, so a complex root $\lambda$ of $\det(A - \lambda I)$ has a complex eigenvector $\mathbf{x} \neq \mathbf{0}$ with $A\mathbf{x} = \lambda \mathbf{x}$.

## The two facts

::: theorem thm:symmetric-real-eigenvalues (Eigenvalues and eigenvectors of a symmetric matrix)
Let $A$ be a real symmetric $n \times n$ matrix.

1. Every root of the characteristic polynomial of $A$ is a real number. For each eigenvalue there is a real eigenvector.
2. Eigenvectors for two different eigenvalues are orthogonal: if $A\mathbf{x} = \lambda\mathbf{x}$ and $A\mathbf{y} = \mu\mathbf{y}$ with $\lambda \neq \mu$, then $\mathbf{x} \cdot \mathbf{y} = 0$.
:::

::: proof
1. Let $\lambda$ be a root, and let $\mathbf{x} \neq \mathbf{0}$ be a complex vector with $A\mathbf{x} = \lambda\mathbf{x}$. Take the conjugate of each entry. Since $A$ is real, $A\bar{\mathbf{x}} = \bar\lambda\bar{\mathbf{x}}$. Now compute the number $\bar{\mathbf{x}}^{\mathsf T}A\mathbf{x}$ in two ways. First, $\bar{\mathbf{x}}^{\mathsf T}(A\mathbf{x}) = \lambda\, \bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$. Second, with $A^{\mathsf T} = A$,
$$ \bar{\mathbf{x}}^{\mathsf T}A\mathbf{x} = (A^{\mathsf T}\bar{\mathbf{x}})^{\mathsf T}\mathbf{x} = (A\bar{\mathbf{x}})^{\mathsf T}\mathbf{x} = \bar\lambda\, \bar{\mathbf{x}}^{\mathsf T}\mathbf{x} . $$
So $(\lambda - \bar\lambda)\, \bar{\mathbf{x}}^{\mathsf T}\mathbf{x} = 0$. By @eq:sym-complex-length the second factor is positive, so $\bar\lambda = \lambda$, and $\lambda$ is real. Then $A - \lambda I$ is a real matrix that is singular. Elimination with real numbers finds a real vector $\mathbf{x} \neq \mathbf{0}$ in its null space, and this is a real eigenvector.

2. By @eq:transpose-dot and $A^{\mathsf T} = A$,
$$ \lambda\, (\mathbf{x} \cdot \mathbf{y}) = (A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y}) = \mathbf{x} \cdot (A\mathbf{y}) = \mu\, (\mathbf{x} \cdot \mathbf{y}) . $$
So $(\lambda - \mu)(\mathbf{x} \cdot \mathbf{y}) = 0$, and $\lambda \neq \mu$ gives $\mathbf{x} \cdot \mathbf{y} = 0$.
:::

::: lean thm:symmetric-real-eigenvalues
:::

The proof of part 2 used only the rule $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A\mathbf{y})$. In words: a symmetric matrix can move from one side of a dot product to the other. This one rule is the reason for everything in this chapter.

::: example ex:sym-three-eigen (Eigenvalues of a 3 by 3 symmetric matrix)
Let $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Each row adds up to 4, so $A(1, 1, 1) = 4(1, 1, 1)$, and 4 is an eigenvalue. The matrix $A - I$ has all its entries equal to 1, so it has rank 1, and its null space is the plane $x_1 + x_2 + x_3 = 0$. So 1 is an eigenvalue, and every nonzero vector of that plane is an eigenvector for it. The characteristic polynomial is $(4 - \lambda)(1 - \lambda)^2$, with real roots, as part 1 says. Every vector of the plane is orthogonal to $(1, 1, 1)$, as part 2 says.
:::

The eigenvalue 1 of this example repeats, and the theorem says nothing about two eigenvectors for the same eigenvalue. The vectors $(1, -1, 0)$ and $(1, 0, -1)$ both lie in the plane, and their dot product is 1, so they are not orthogonal. The next section shows that we can always choose orthogonal ones.

::: pitfall pit:sym-real-not-symmetric
Real eigenvalues do not make a matrix symmetric. The matrix $\begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$ has the real eigenvalues 2 and 1, and its eigenvectors are not orthogonal. Symmetry is enough for real eigenvalues; it is not needed. @exr:sym-real-condition finds all the matrices $\begin{bmatrix} 1 & a \\ b & 1 \end{bmatrix}$ with real eigenvalues.
:::

::: check chk:sym-real
1. Find the eigenvalues and eigenvectors of $\begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$ and check that the eigenvectors are orthogonal.
2. Compute $\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$ for $\mathbf{x} = (1 + i, 2i)$.
3. A symmetric $3 \times 3$ matrix has the eigenvectors $(1, 2, 2)$ for $\lambda = 5$ and $(2, a, -1)$ for $\lambda = 2$. Find $a$.
:::
