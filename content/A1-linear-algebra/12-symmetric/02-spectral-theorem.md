---
title: The spectral theorem
---

An orthogonal matrix (@def:orthogonal-matrix) is a square matrix $Q$ whose columns are orthonormal. Then $Q^{\mathsf T}Q = I$, so $Q^{-1} = Q^{\mathsf T}$, and $Q$ keeps lengths and dot products: $(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x}^{\mathsf T}Q^{\mathsf T}Q\mathbf{y} = \mathbf{x} \cdot \mathbf{y}$. Its rows are orthonormal too, since $Q^{\mathsf T}$ is the inverse of $Q$ and so $QQ^{\mathsf T} = I$.

::: definition def:spectral-decomposition (Spectral decomposition)
A **spectral decomposition** of a square matrix $A$ is a factorization
$$ A = Q\Lambda Q^{\mathsf T} $$
with $Q$ orthogonal and $\Lambda$ diagonal. The diagonal entries $\lambda_1, \dots, \lambda_n$ of $\Lambda$ are the eigenvalues of $A$, and the columns $\mathbf{q}_1, \dots, \mathbf{q}_n$ of $Q$ are orthonormal eigenvectors: $A\mathbf{q}_k = \lambda_k\mathbf{q}_k$.
:::

::: lean def:spectral-decomposition
:::

The last sentence follows from $AQ = Q\Lambda Q^{\mathsf T}Q = Q\Lambda$: column $k$ of $AQ$ is $A\mathbf{q}_k$, and column $k$ of $Q\Lambda$ is $\lambda_k\mathbf{q}_k$. Conversely, $n$ orthonormal eigenvectors put as the columns of $Q$ give $AQ = Q\Lambda$, and so $A = Q\Lambda Q^{\mathsf T}$. A spectral decomposition is a diagonalization $A = S\Lambda S^{-1}$ of Chapter 8 in which the matrix of eigenvectors is orthogonal, so that its inverse is its transpose.

## The theorem

::: theorem thm:spectral-real (Spectral theorem)
A real square matrix $A$ has a spectral decomposition $A = Q\Lambda Q^{\mathsf T}$ with real $Q$ and $\Lambda$ if and only if $A$ is symmetric.
:::

::: proof
If $A = Q\Lambda Q^{\mathsf T}$, then $A^{\mathsf T} = (Q^{\mathsf T})^{\mathsf T}\Lambda^{\mathsf T}Q^{\mathsf T} = Q\Lambda Q^{\mathsf T} = A$, since a diagonal matrix is its own transpose.

For the converse we use induction on the size $n$. A $1 \times 1$ matrix $[a]$ is $[1][a][1]$. Let $n \ge 2$, and suppose that every real symmetric matrix of size $n - 1$ has a spectral decomposition. Let $A$ be real symmetric of size $n$.

The characteristic polynomial of $A$ has a root, possibly complex, by the fundamental theorem of algebra. By @thm:symmetric-real-eigenvalues this root $\lambda_1$ is real and has a real eigenvector. Divide it by its length to get a unit eigenvector $\mathbf{q}_1$. Extend $\mathbf{q}_1$ to an orthonormal basis $\mathbf{q}_1, \mathbf{w}_2, \dots, \mathbf{w}_n$ of $\mathbb{R}^n$: add $n - 1$ vectors to make a basis, and apply the Gram-Schmidt process of @thm:gram-schmidt, which keeps $\mathbf{q}_1$ as its first vector. Let $Q_1$ be the orthogonal matrix with these columns, and look at $B = Q_1^{\mathsf T}AQ_1$.

The first column of $B$ is $Q_1^{\mathsf T}A\mathbf{q}_1 = \lambda_1 Q_1^{\mathsf T}\mathbf{q}_1 = \lambda_1\mathbf{e}_1$, because the rows of $Q_1^{\mathsf T}$ are the orthonormal columns of $Q_1$. The matrix $B$ is symmetric: $B^{\mathsf T} = Q_1^{\mathsf T}A^{\mathsf T}Q_1 = B$. So its first row is $\lambda_1\mathbf{e}_1^{\mathsf T}$ too, and
$$ Q_1^{\mathsf T}AQ_1 = \begin{bmatrix} \lambda_1 & \mathbf{0}^{\mathsf T} \\ \mathbf{0} & C \end{bmatrix} $$
with a real symmetric matrix $C$ of size $n - 1$. By the induction hypothesis $C = Q_2\Lambda_2Q_2^{\mathsf T}$. Put
$$ Q = Q_1\begin{bmatrix} 1 & \mathbf{0}^{\mathsf T} \\ \mathbf{0} & Q_2 \end{bmatrix}, \qquad \Lambda = \begin{bmatrix} \lambda_1 & \mathbf{0}^{\mathsf T} \\ \mathbf{0} & \Lambda_2 \end{bmatrix} . $$
The block matrix has orthonormal columns, and a product of orthogonal matrices is orthogonal, since $(Q_1P)^{\mathsf T}(Q_1P) = P^{\mathsf T}Q_1^{\mathsf T}Q_1P = I$. Multiplying the blocks gives $Q^{\mathsf T}AQ = \Lambda$, so $A = Q\Lambda Q^{\mathsf T}$.
:::

::: lean thm:spectral-real
:::

The proof finds one eigenvector, splits it off, and repeats on the space orthogonal to it. Symmetry did two jobs: it made the eigenvalue real, and it made the first row of $B$ zero after its first entry, so that the problem of size $n - 1$ is a symmetric problem again.

Here are three consequences. Every symmetric matrix is diagonalizable, even when an eigenvalue repeats. An eigenvalue that is a root of multiplicity $m$ of the characteristic polynomial appears $m$ times on the diagonal of $\Lambda$ and so has $m$ orthonormal eigenvectors among the columns of $Q$. And the eigenspaces for different eigenvalues are orthogonal to each other, by @thm:symmetric-real-eigenvalues. To find $Q$ by hand, take an orthonormal basis of each eigenspace, with the Gram-Schmidt process where the eigenspace has dimension 2 or more.

::: example ex:sym-three-spectral (A spectral decomposition with a repeated eigenvalue)
Continue @ex:sym-three-eigen. The eigenvalue 4 gives $\mathbf{q}_1 = (1, 1, 1)/\sqrt3$. The eigenspace of the eigenvalue 1 is the plane $x_1 + x_2 + x_3 = 0$. Start with $\mathbf{w} = (1, -1, 0)$ in it, and take $\mathbf{q}_2 = (1, -1, 0)/\sqrt2$. A second vector of the plane orthogonal to $\mathbf{q}_2$ satisfies $x_1 + x_2 + x_3 = 0$ and $x_1 - x_2 = 0$, for example $(1, 1, -2)$, so $\mathbf{q}_3 = (1, 1, -2)/\sqrt6$. Then
$$ A = \begin{bmatrix} \tfrac{1}{\sqrt3} & \tfrac{1}{\sqrt2} & \tfrac{1}{\sqrt6} \\ \tfrac{1}{\sqrt3} & -\tfrac{1}{\sqrt2} & \tfrac{1}{\sqrt6} \\ \tfrac{1}{\sqrt3} & 0 & -\tfrac{2}{\sqrt6} \end{bmatrix} \begin{bmatrix} 4 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} \tfrac{1}{\sqrt3} & \tfrac{1}{\sqrt3} & \tfrac{1}{\sqrt3} \\ \tfrac{1}{\sqrt2} & -\tfrac{1}{\sqrt2} & 0 \\ \tfrac{1}{\sqrt6} & \tfrac{1}{\sqrt6} & -\tfrac{2}{\sqrt6} \end{bmatrix} . $$
Any other orthonormal pair in the plane serves as well, so $Q$ is not unique here. For a matrix with $n$ different eigenvalues, $Q$ is unique except for the order of its columns and their signs.
:::

::: pitfall pit:sym-repeated
For a repeated eigenvalue, eigenvectors found by elimination are in general not orthogonal: @ex:sym-three-eigen found $(1, -1, 0)$ and $(1, 0, -1)$, with dot product 1. Orthogonalize inside each eigenspace before you put the vectors into $Q$. Vectors from different eigenspaces need no work; they are orthogonal already.
:::

## A sum of projections

Multiply out $Q\Lambda Q^{\mathsf T}$ by columns times rows. Column $k$ of $Q\Lambda$ is $\lambda_k\mathbf{q}_k$, and row $k$ of $Q^{\mathsf T}$ is $\mathbf{q}_k^{\mathsf T}$.

::: proposition prop:spectral-sum (The spectral sum)
If $A = Q\Lambda Q^{\mathsf T}$ with columns $\mathbf{q}_1, \dots, \mathbf{q}_n$ of $Q$, then
$$ A = \lambda_1\mathbf{q}_1\mathbf{q}_1^{\mathsf T} + \lambda_2\mathbf{q}_2\mathbf{q}_2^{\mathsf T} + \dots + \lambda_n\mathbf{q}_n\mathbf{q}_n^{\mathsf T} , \qquad A\mathbf{x} = \sum_{k=1}^n \lambda_k\, (\mathbf{q}_k \cdot \mathbf{x})\, \mathbf{q}_k . $$ {#eq:spectral-sum}
Each $P_k = \mathbf{q}_k\mathbf{q}_k^{\mathsf T}$ is symmetric, has rank 1, satisfies $P_k^2 = P_k$ and $P_jP_k = 0$ for $j \neq k$, and $P_1 + \dots + P_n = I$.
:::

::: proof
The product of an $n \times n$ matrix with columns $\mathbf{c}_k$ and an $n \times n$ matrix with rows $\mathbf{r}_k^{\mathsf T}$ is $\sum_k \mathbf{c}_k\mathbf{r}_k^{\mathsf T}$, by the column times row form of the product of Chapter 3. With $\mathbf{c}_k = \lambda_k\mathbf{q}_k$ and $\mathbf{r}_k = \mathbf{q}_k$ this is the first formula. Apply it to $\mathbf{x}$, with $\mathbf{q}_k^{\mathsf T}\mathbf{x} = \mathbf{q}_k \cdot \mathbf{x}$, for the second. Next, $P_jP_k = \mathbf{q}_j(\mathbf{q}_j^{\mathsf T}\mathbf{q}_k)\mathbf{q}_k^{\mathsf T}$, and $\mathbf{q}_j^{\mathsf T}\mathbf{q}_k$ is 1 for $j = k$ and 0 otherwise. The sum of the $P_k$ is $QIQ^{\mathsf T} = I$.
:::

::: lean prop:spectral-sum
:::

The matrix $P_k$ sends $\mathbf{x}$ to $(\mathbf{q}_k \cdot \mathbf{x})\mathbf{q}_k$, the orthogonal projection of $\mathbf{x}$ onto the line of $\mathbf{q}_k$ from Chapter 1. So @eq:spectral-sum says how $A$ acts: split $\mathbf{x}$ into its pieces along the eigenvector lines, stretch each piece by its eigenvalue, and add. @fig:spectral-rank-one does this for the matrix $S$ of @fig:symmetric-opening.

::: figure fig:spectral-rank-one {fig=a1-spectral-rank-one width=0.95}
$S\mathbf{x}$ by the spectral sum, for $S = 4\mathbf{q}_1\mathbf{q}_1^{\mathsf T} + 2\mathbf{q}_2\mathbf{q}_2^{\mathsf T}$ and $\mathbf{x} = (1, 0)$. (a) The pieces $\mathbf{p}_1 = (\tfrac12, \tfrac12)$ and $\mathbf{p}_2 = (\tfrac12, -\tfrac12)$ of $\mathbf{x}$ on the two eigenvector lines. (b) They are stretched to $4\mathbf{p}_1 = (2, 2)$ and $2\mathbf{p}_2 = (1, -1)$. (c) Their sum is $S\mathbf{x} = (3, 1)$.
:::

The spectral sum makes functions of $A$ easy. Since $P_jP_k = 0$ and $P_k^2 = P_k$,
$$ A^2 = \sum_k \lambda_k^2 P_k , \qquad A^m = Q\Lambda^mQ^{\mathsf T} = \sum_k \lambda_k^m P_k , $$
and if no eigenvalue is 0, $A^{-1} = \sum_k \lambda_k^{-1}P_k$. When all the eigenvalues are at least 0, the matrix $\sum_k \sqrt{\lambda_k}\, P_k$ is symmetric and its square is $A$. @exr:sym-square-root shows that it is the only such square root with eigenvalues at least 0.

The theorem also gives a fact used in @sec:rayleigh. The sum of the squares of all the entries of a symmetric matrix is the sum of the diagonal entries of $A^{\mathsf T}A = A^2 = Q\Lambda^2Q^{\mathsf T}$. The diagonal entry $i$ of $Q\Lambda^2Q^{\mathsf T}$ is $\sum_k q_{ik}^2\lambda_k^2$, and the sum over $i$ is $\sum_k \lambda_k^2$, because each column of $Q$ has length 1. So
$$ \sum_{i,j} a_{ij}^2 = \lambda_1^2 + \lambda_2^2 + \dots + \lambda_n^2 . $$ {#eq:sym-sum-squares}

::: check chk:sym-spectral
1. Find a spectral decomposition of $\begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$.
2. Write $\begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}$ as a spectral sum. What are the projections $P_1$ and $P_2$?
3. A symmetric matrix has the eigenvalues 2 and $-1$ with the unit eigenvectors $\mathbf{q}_1 = (3, 4)/5$ and $\mathbf{q}_2 = (-4, 3)/5$. Find the matrix.
:::
