---
title: A test for unitary similarity
---

Similarity has a complete answer: two matrices are similar exactly when they have the same Jordan form. For unitary similarity we need numbers that see the adjoint as well. The trace of $A^*A$ is one of them (@eq:usim-frobenius-invariant). This section finds all of them.

## Traces of words

A word is a finite product of the letters $s$ and $t$, such as $s^2ts$. We write $w(A, A^*)$ for the matrix that we get when we put $A$ for $s$ and $A^*$ for $t$. So $s^2ts$ gives $A^2A^*A$. The length of a word is its number of letters.

If $B = U^*AU$ with $U$ unitary, then $B^* = U^*A^*U$, and the factors $UU^* = I$ cancel inside each product. So $w(B, B^*) = U^*w(A, A^*)U$, and
$$ \operatorname{tr} w(B, B^*) = \operatorname{tr} w(A, A^*) \quad \text{for every word } w . $$ {#eq:usim-word-traces}
The case $w = ts$ is @eq:usim-frobenius-invariant. The words in $s$ alone give the traces of the powers of $A$, and these decide the eigenvalues. W. Specht proved in 1940 that the traces of all words decide unitary similarity.

::: theorem thm:usim-specht (Specht's theorem) {lean="none: stated here without proof"}
Two matrices $A, B \in M_n$ are unitarily similar if and only if $\operatorname{tr} w(A, A^*) = \operatorname{tr} w(B, B^*)$ for every word $w$.
:::

We do not prove **Specht's theorem**, and no proof in this book uses it. Its proof uses the structure of the algebra of the polynomials in $A$ and $A^*$ [@specht1940; @hornjohnson2013, Chapter 2]. The list of words is infinite, but a finite part of it is enough. C. Pearcy showed in 1962 that the words of length at most $2n^2$ suffice [@pearcy1962]. This is also stated here without proof.

## Two by two matrices

For $n = 2$ three traces are enough, and the proof is short.

::: proposition prop:usim-two-by-two (Unitary similarity of 2 by 2 matrices) {lean="none: Mathlib has no Schur triangular form to reduce a 2 by 2 matrix"}
Two matrices $A, B \in M_2$ are unitarily similar if and only if
$$ \operatorname{tr} A = \operatorname{tr} B, \qquad \operatorname{tr} A^2 = \operatorname{tr} B^2, \qquad \operatorname{tr} A^*A = \operatorname{tr} B^*B . $$
:::

::: proof
The three traces are traces of words, so unitarily similar matrices have equal traces by @eq:usim-word-traces. Conversely, assume that the three traces agree. The eigenvalues $\lambda_1, \lambda_2$ of $A$ have the sum $\operatorname{tr} A$ and the product
$$ \lambda_1\lambda_2 = \tfrac{1}{2}\bigl( (\lambda_1 + \lambda_2)^2 - (\lambda_1^2 + \lambda_2^2) \bigr) = \tfrac{1}{2}\bigl( (\operatorname{tr} A)^2 - \operatorname{tr} A^2 \bigr) . $$
So $A$ and $B$ have the same characteristic polynomial and the same eigenvalues. By the remark after @prop:usim-commuting, both have a Schur form with $\lambda_1$ first:
$$ U^*AU = \begin{pmatrix} \lambda_1 & a \\ 0 & \lambda_2 \end{pmatrix}, \qquad V^*BV = \begin{pmatrix} \lambda_1 & b \\ 0 & \lambda_2 \end{pmatrix} . $$
A diagonal unitary matrix $\operatorname{diag}(1, e^{i\varphi})$ multiplies the corner entry by $e^{i\varphi}$, so we may take $a \ge 0$ and $b \ge 0$. Now @eq:usim-departure gives $a^2 = \operatorname{tr} A^*A - |\lambda_1|^2 - |\lambda_2|^2 = b^2$. So $a = b$, and $A$ and $B$ are unitarily similar to the same matrix.
:::

::: corollary cor:usim-transpose (A 2 by 2 matrix and its transpose) {lean="none: follows from a result with no Lean form here"}
Every $A \in M_2$ is unitarily similar to its transpose $A^{\mathsf T}$.
:::

::: proof
The trace does not change under the transpose, so $\operatorname{tr} A^{\mathsf T} = \operatorname{tr} A$ and $\operatorname{tr} (A^{\mathsf T})^2 = \operatorname{tr} (A^2)^{\mathsf T} = \operatorname{tr} A^2$. The adjoint of $A^{\mathsf T}$ is $\overline{A}$, and
$$ \operatorname{tr} \overline{A}A^{\mathsf T} = \operatorname{tr} (\overline{A}A^{\mathsf T})^{\mathsf T} = \operatorname{tr} AA^* = \operatorname{tr} A^*A . $$
Now apply @prop:usim-two-by-two.
:::

## A three by three matrix and its transpose

Every square matrix is similar to its transpose, since both have the same Jordan form. For unitary similarity this fails already for $n = 3$. Let
$$ A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix} . $$
The permutation that reverses the order of the coordinates takes $A^{\mathsf T}$ to the matrix with the entries $2, 1$ above the diagonal. So the question is whether the weights $1, 2$ and $2, 1$ give unitarily similar matrices.

::: example ex:usim-word-six (One word of length 6)
For $A$ above,
$$ A^*A = \operatorname{diag}(0, 1, 4), \qquad AA^* = \operatorname{diag}(1, 4, 0) . $$
For $A^{\mathsf T}$ the two products change places, since $A$ is real: $(A^{\mathsf T})^*A^{\mathsf T} = AA^{\mathsf T} = \operatorname{diag}(1, 4, 0)$ and $A^{\mathsf T}(A^{\mathsf T})^* = \operatorname{diag}(0, 1, 4)$. Take the word $w = tstsst$, so that $w(A, A^*) = (A^*A)^2 AA^*$. Then
$$ \operatorname{tr} (A^*A)^2AA^* = 0 \cdot 1 + 1 \cdot 4 + 16 \cdot 0 = 4 , $$
$$ \operatorname{tr} w(A^{\mathsf T}, \overline{A}) = 1 \cdot 0 + 16 \cdot 1 + 0 \cdot 4 = 16 . $$
The traces differ, so $A$ and $A^{\mathsf T}$ are not unitarily similar.
:::

Shorter words do not separate the two matrices. A small program computed the traces of all 62 words of length 1 to 5 for both, and they agree in each case. So for $n = 3$ the words of length at most 5 are not enough, while for $n = 2$ the words of length at most 2 are. Pearcy's bound $2n^2$ is $18$ for $n = 3$.

::: check chk:usim-specht
1. Show that $\begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 0 & 3 \end{pmatrix}$ are not unitarily similar.
2. Let $A \in M_2$ be nilpotent. Which single number decides the class of $A$ under unitary similarity?
3. Write the word $w$ with $w(A, A^*) = A^*A^2A^*$, and find its length.
:::
