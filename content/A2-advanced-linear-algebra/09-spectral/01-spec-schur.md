---
title: Schur's theorem
---

Chapter 4 put every complex operator in upper triangular form (@thm:inv-triangularization), but the basis it gave can be far from orthonormal. Over an inner product space we want the triangular form in an orthonormal basis. Then the change of basis is a unitary matrix, which keeps lengths and angles. Issai Schur showed in 1909 that we can always have both [@schur1909].

## The theorem

::: definition def:spec-schur-form (Schur form)
Let $A$ be a complex $n \times n$ matrix. A **Schur form** of $A$ is an upper triangular matrix $T$ with $A = QTQ^*$ for a unitary matrix $Q$. The factorization $A = QTQ^*$ is a [Schur decomposition]{.idx} of $A$.
:::

::: lean def:spec-schur-form
:::

The diagonal of a Schur form holds the eigenvalues of $A$, each as often as its algebraic multiplicity, because $T$ is similar to $A$.

::: theorem thm:spec-schur (Schur's theorem)
Let $T$ be an operator on a finite-dimensional complex inner product space $V$. Then $V$ has an orthonormal basis in which the matrix of $T$ is upper triangular. Every complex square matrix has a Schur form.
:::

::: proof
By @thm:inv-triangularization, $V$ has a basis $v_1, \dots, v_n$ in which the matrix of $T$ is upper triangular. This means that each subspace $V_j = \operatorname{span}(v_1, \dots, v_j)$ is invariant under $T$. Apply the Gram-Schmidt process (@alg:cip-gram-schmidt) to $v_1, \dots, v_n$. It gives an orthonormal basis $e_1, \dots, e_n$ with $\operatorname{span}(e_1, \dots, e_j) = V_j$ for each $j$. Then $Te_j$ lies in $TV_j \subseteq V_j$, so $Te_j$ is a combination of $e_1, \dots, e_j$. Thus the matrix of $T$ in the basis $e$ is upper triangular. For a matrix $A$, take $T$ to be the map $x \mapsto Ax$ of $\mathbb{C}^n$, and let $Q$ have the columns $e_1, \dots, e_n$. Then $Q$ is unitary and $Q^*AQ$ is upper triangular.
:::

::: lean thm:spec-schur
:::

The proof uses only the flag $V_1 \subset \dots \subset V_n$ of @def:inv-flag. Gram-Schmidt keeps each subspace of the flag, and an invariant flag gives a triangular matrix in any basis that fits it.

::: example ex:spec-schur-2 (A Schur form of order 2)
Let $A = \begin{pmatrix} 1 & 1 \\ -1 & 3 \end{pmatrix}$. Its characteristic polynomial is $\lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$, and $A - 2I = \begin{pmatrix} -1 & 1 \\ -1 & 1 \end{pmatrix}$ has the eigenvector $(1, 1)$. Put $q_1 = (1, 1)/\sqrt2$ and complete it with $q_2 = (-1, 1)/\sqrt2$. Then $Aq_1 = 2q_1$, $Aq_2 = (0, 4)/\sqrt2$, and
$$ Q^*AQ = \begin{pmatrix} \langle q_1, Aq_1 \rangle & \langle q_1, Aq_2 \rangle \\ \langle q_2, Aq_1 \rangle & \langle q_2, Aq_2 \rangle \end{pmatrix} = \begin{pmatrix} 2 & 2 \\ 0 & 2 \end{pmatrix} . $$
The matrix $A$ is not diagonalizable, but it still has a Schur form.
:::

For a matrix of order 2 this is the whole method: take one unit eigenvector and complete it to an orthonormal basis. For larger matrices, the proof repeats the step. Take a unit eigenvector $q_1$, complete it to a unitary matrix $Q_1$, and get $Q_1^*AQ_1 = \begin{pmatrix} \lambda_1 & * \\ 0 & A_1 \end{pmatrix}$. Then continue with the block $A_1$ of order $n - 1$.

## What the Schur form keeps

A unitary change of basis keeps the Frobenius norm. Since $\lVert A \rVert_F^2 = \operatorname{tr}(A^*A)$ and $(QTQ^*)^*(QTQ^*) = QT^*TQ^*$, the matrices $A$ and $T$ have the same trace of $A^*A$. So
$$ \lVert A \rVert_F^2 = \sum_{j} |\lambda_j|^2 + \sum_{j < k} |t_{jk}|^2 . $$ {#eq:spec-schur-norm}
The diagonal holds the eigenvalues, and the part above the diagonal measures how far $A$ is from a diagonal matrix in an orthonormal basis. @fig:spec-schur shows a random matrix and its Schur form.

::: figure fig:spec-schur {fig=a2-spec-schur width=0.9}
A random complex matrix $A$ of order 6 and its Schur form $T$. The shade of a cell shows the modulus of the entry, on one scale for both. The cells below the diagonal of $T$ are zero, and the diagonal (outlined) holds the eigenvalues, from the largest modulus to the smallest. The sum of the squared moduli is the same in both grids.
:::

The QR algorithm of numerical linear algebra computes Schur forms, and the programs that find eigenvalues use it. C1 studies it. A real matrix with real eigenvalues has a real Schur form with an orthogonal $Q$, by the same proof over $\mathbb{R}$. A real matrix with eigenvalues off the real axis has no real triangular form at all. @sec:spec-real-normal treats this case for normal matrices.

::: check chk:spec-schur
Find a Schur form of $A = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$.
:::
