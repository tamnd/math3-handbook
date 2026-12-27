---
title: Change of basis
---

One map has many matrices, one for each choice of bases. Some of them are much simpler than others. The map of $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ mixes the two coordinates of the standard basis. In the basis $(1, 1)$, $(1, -1)$ it only stretches each basis vector, and its matrix is diagonal, as @fig:two-bases-one-map shows. This section finds how the matrix changes when the basis changes. Chapter 8 then looks for the basis that makes the matrix simplest.

::: figure fig:two-bases-one-map {fig=a1-two-bases-one-map width=0.95}
One map in two bases. (a) In the standard basis, $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ sends the unit square to a slanted parallelogram. (b) In the basis $\mathbf{v}_1 = (1, 1)$, $\mathbf{v}_2 = (1, -1)$, the same map stretches $\mathbf{v}_1$ by 3 and keeps $\mathbf{v}_2$, so the parallelogram on $\mathbf{v}_1$, $\mathbf{v}_2$ goes to the one on $3\mathbf{v}_1$, $\mathbf{v}_2$. Its matrix in this basis is $\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$.
:::

## The change of basis matrix

Let $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_n)$ and $\mathcal{B}' = (\mathbf{v}'_1, \dots, \mathbf{v}'_n)$ be two bases of $V$. We call $\mathcal{B}$ the old basis and $\mathcal{B}'$ the new basis.

::: definition def:change-of-basis-matrix (Change of basis matrix)
The **change of basis matrix** from $\mathcal{B}$ to $\mathcal{B}'$ is the $n \times n$ matrix $P$ whose column $j$ is $[\mathbf{v}'_j]_{\mathcal{B}}$, the coordinates of the new basis vector $\mathbf{v}'_j$ in the old basis.
:::

::: lean def:change-of-basis-matrix
:::

The columns of $P$ describe the new basis in the old one. Comparing with @def:matrix-of-map, $P$ is the matrix of the identity map $I \colon V \to V$ with $\mathcal{B}'$ in the domain and $\mathcal{B}$ in the target: $P = [I]_{\mathcal{B}\mathcal{B}'}$. This view gives its properties at once.

::: proposition prop:change-of-coordinates (Change of coordinates)
Let $P$ be the change of basis matrix from $\mathcal{B}$ to $\mathcal{B}'$. For each $\mathbf{v}$ in $V$,
$$ [\mathbf{v}]_{\mathcal{B}} = P\,[\mathbf{v}]_{\mathcal{B}'} . $$ {#eq:change-of-coordinates}
The matrix $P$ is invertible, and $P^{-1}$ is the change of basis matrix from $\mathcal{B}'$ to $\mathcal{B}$. So $[\mathbf{v}]_{\mathcal{B}'} = P^{-1}[\mathbf{v}]_{\mathcal{B}}$.
:::

::: proof
@eq:matrix-coordinates for the identity map gives $[\mathbf{v}]_{\mathcal{B}} = [I]_{\mathcal{B}\mathcal{B}'}[\mathbf{v}]_{\mathcal{B}'}$, which is @eq:change-of-coordinates. Let $Q = [I]_{\mathcal{B}'\mathcal{B}}$ be the change of basis matrix back. By @thm:composition-matrix, $PQ = [I \circ I]_{\mathcal{B}\mathcal{B}} = [I]_{\mathcal{B}}$. Its column $j$ is $[\mathbf{v}_j]_{\mathcal{B}} = \mathbf{e}_j$, so $PQ$ is the identity matrix. By @thm:one-sided-inverse, $P$ is invertible with $P^{-1} = Q$.
:::

::: lean prop:change-of-coordinates
:::

The direction of the formula is easy to get wrong. The matrix $P$ is built from the new vectors written in the old basis, and it turns new coordinates into old ones. To go from old coordinates to new ones, we need $P^{-1}$.

In $\mathbb{R}^n$ with the standard basis as the old basis, the coordinates of a vector are its entries, so $P$ has the new basis vectors themselves as columns. Then @eq:change-of-coordinates is $\mathbf{x} = P[\mathbf{x}]_{\mathcal{B}'}$, the formula @eq:coordinates-inverse of Chapter 5.

## The new matrix of an operator

Now let $T \colon V \to V$ be an operator. It has the matrix $A = [T]_{\mathcal{B}}$ in the old basis and the matrix $A' = [T]_{\mathcal{B}'}$ in the new one.

::: theorem thm:change-of-basis (Change of basis)
Let $P$ be the change of basis matrix from $\mathcal{B}$ to $\mathcal{B}'$, and let $T$ be an operator on $V$. Then
$$ [T]_{\mathcal{B}'} = P^{-1}\,[T]_{\mathcal{B}}\,P . $$ {#eq:change-of-basis}
:::

::: proof
Write $T = I \circ T \circ I$ and take the bases $\mathcal{B}'$, $\mathcal{B}$, $\mathcal{B}$, $\mathcal{B}'$ along the way. By @thm:composition-matrix,
$$ [T]_{\mathcal{B}'\mathcal{B}'} = [I]_{\mathcal{B}'\mathcal{B}}\,[T]_{\mathcal{B}\mathcal{B}}\,[I]_{\mathcal{B}\mathcal{B}'} = P^{-1}\,[T]_{\mathcal{B}}\,P , $$
since $[I]_{\mathcal{B}\mathcal{B}'} = P$ and $[I]_{\mathcal{B}'\mathcal{B}} = P^{-1}$ by @prop:change-of-coordinates.
:::

Read @eq:change-of-basis from right to left, as the steps that it makes with a coordinate vector $[\mathbf{v}]_{\mathcal{B}'}$. First $P$ turns the new coordinates into old ones. Then $A$ applies $T$ in the old coordinates. Last $P^{-1}$ turns the result back into new coordinates. @fig:similarity-diagram draws these steps as two paths around a square. Both paths give $[T\mathbf{v}]_{\mathcal{B}'}$.

::: figure fig:similarity-diagram {fig=a1-similarity-diagram width=0.7}
Two paths from $[\mathbf{v}]_{\mathcal{B}'}$ to $[T\mathbf{v}]_{\mathcal{B}'}$. Along the bottom, the new matrix $A' = [T]_{\mathcal{B}'}$ acts at once. The other path goes up by $P$ to the old coordinates, across by $A = [T]_{\mathcal{B}}$, and down by $P^{-1}$. Both paths give the same result, so $A' = P^{-1}AP$.
:::

::: example ex:diagonal-basis (A diagonal matrix)
Take $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ on $\mathbb{R}^2$ and the new basis $\mathbf{v}_1 = (1, 1)$, $\mathbf{v}_2 = (1, -1)$. Then
$$ P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad P^{-1} = \frac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad P^{-1}AP = \frac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 3 & 1 \\ 3 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} . $$
The middle product $AP$ has the columns $A\mathbf{v}_1 = 3\mathbf{v}_1$ and $A\mathbf{v}_2 = \mathbf{v}_2$. This is @fig:two-bases-one-map in numbers.
:::

The theorem is often used the other way: a map is easy to describe in a basis adapted to it, and @eq:change-of-basis gives its standard matrix as $A = PA'P^{-1}$.

::: example ex:reflection-matrix (A reflection)
Find the standard matrix of the reflection $T$ of the plane across the line $y = 2x$. In the basis $\mathbf{u}_1 = (1, 2)$ along the line and $\mathbf{u}_2 = (-2, 1)$ across it, $T\mathbf{u}_1 = \mathbf{u}_1$ and $T\mathbf{u}_2 = -\mathbf{u}_2$. So $[T]_{\mathcal{B}'}$ is the diagonal matrix with the entries $1$ and $-1$. With $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$ and $P^{-1} = \frac15\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$,
$$ A = P\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}P^{-1} = \begin{bmatrix} 1 & 2 \\ 2 & -1 \end{bmatrix}\cdot\frac15\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix} = \frac15\begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix} . $$
As a test, $A(1, 2) = \frac15(5, 10) = (1, 2)$, and $A^2 = I$, as a reflection done twice must give.
:::

For a map $T \colon V \to W$ between two spaces, each space has its own change of basis. If $P$ changes the basis of $V$ and $Q$ the basis of $W$, the same proof gives $[T]_{\mathcal{C}'\mathcal{B}'} = Q^{-1}\,[T]_{\mathcal{C}\mathcal{B}}\,P$. With two free choices, each linear map of rank $r$ has a matrix with $r$ ones on the diagonal and zeros elsewhere, as @exr:rank-normal-form shows. Operators are harder, because one basis must serve on both sides.

## Similar matrices

The matrices of one operator in different bases are tied by @eq:change-of-basis. This relation has a name.

::: definition def:similar (Similar matrices)
Two $n \times n$ matrices $A$ and $B$ are **similar** if there is an invertible $n \times n$ matrix $P$ with $B = P^{-1}AP$.
:::

::: lean def:similar
:::

So the matrices of one operator in two bases are similar. The converse holds too: if $B = P^{-1}AP$, then the columns of $P$ are a basis $\mathcal{B}'$ of $\mathbb{R}^n$ by @thm:invertible-matrix, and $B$ is the matrix of the map of $A$ in that basis. Similar matrices are the matrices of one operator, seen in different bases.

::: proposition prop:similar-equivalence (Similarity is an equivalence)
Each square matrix is similar to itself. If $A$ is similar to $B$, then $B$ is similar to $A$. If $A$ is similar to $B$ and $B$ is similar to $C$, then $A$ is similar to $C$.
:::

::: proof
First, $A = I^{-1}AI$. Second, if $B = P^{-1}AP$, then $A = PBP^{-1} = (P^{-1})^{-1}B\,P^{-1}$, with the invertible matrix $P^{-1}$. Third, if $B = P^{-1}AP$ and $C = Q^{-1}BQ$, then $C = Q^{-1}P^{-1}APQ = (PQ)^{-1}A(PQ)$, and $PQ$ is invertible.
:::

::: lean prop:similar-equivalence
:::

Since a property of the operator does not depend on the basis, it must be shared by all its matrices. The next proposition finds two such numbers. Chapter 7 adds the determinant, by its product rule, and Chapter 8 adds the eigenvalues.

::: proposition prop:similar-trace (Invariants of similarity)
Similar matrices have the same trace and the same rank.
:::

::: proof
Let $B = P^{-1}AP$. By @exr:trace-ab of Chapter 3, $\operatorname{tr}(XY) = \operatorname{tr}(YX)$ for square matrices $X$ and $Y$. With $X = P^{-1}A$ and $Y = P$ this gives $\operatorname{tr} B = \operatorname{tr}(PP^{-1}A) = \operatorname{tr} A$. For the rank, the map of $P$ is surjective, so the vectors $AP\mathbf{x}$ are all the vectors $A\mathbf{y}$, and $\operatorname{im}(AP) = \operatorname{im} A$. The map of $P^{-1}$ is injective. Restricted to the subspace $\operatorname{im} A$ it has the kernel $\{\mathbf{0}\}$, so by @thm:rank-nullity-maps its image $\operatorname{im} B$ has the same dimension as $\operatorname{im} A$.
:::

::: lean prop:similar-trace
:::

So the trace of an operator on a space of finite dimension is well defined: take the trace of its matrix in any basis. The same holds for the rank, which is $\dim \operatorname{im} T$ in any case.

::: pitfall pit:similar-invariants
Equal trace and equal rank do not make two matrices similar. The identity $I$ and $N = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ both have the trace 2 and the rank 2. But the only matrix similar to $I$ is $P^{-1}IP = I$ itself, and $N \neq I$. So $N$ is not similar to $I$.
:::

::: pitfall pit:direction-of-p
Books differ in the direction of $P$. In this book the columns of $P$ are the new basis vectors in the old coordinates, and $[T]_{\mathcal{B}'} = P^{-1}[T]_{\mathcal{B}}P$. If you take $P$ with the old vectors in the new coordinates, you get $P[T]_{\mathcal{B}}P^{-1}$. Check one column before you use a formula from another source.
:::

The Lean library of this book defines the change of basis matrix by its columns and proves that it is Mathlib's `Basis.toMatrix`. The change of basis theorem then follows from Mathlib's `basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix`. The library also proves @prop:similar-equivalence and @prop:similar-trace directly from the definition of similar matrices.

::: lean thm:change-of-basis
:::

::: check chk:change-of-basis
1. Find the change of basis matrix from the standard basis of $\mathbb{R}^2$ to the basis $(2, 1)$, $(1, 1)$, and find the new coordinates of $(3, 4)$.
2. The operator $T$ has the matrix $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ in the standard basis. Find its matrix in the basis $(1, 0)$, $(1, 1)$.
3. Can $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$ and $\begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$ be similar?
:::
