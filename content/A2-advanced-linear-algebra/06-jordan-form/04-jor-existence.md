---
title: Existence of the Jordan form
---

A chain of $N = T - \lambda$ is a list $v_1, \dots, v_k$ with $N v_1 = 0$ and $N v_j = v_{j-1}$ for $j \geq 2$. In terms of $T$, this reads
$$ T v_1 = \lambda v_1, \qquad T v_j = \lambda v_j + v_{j-1} \quad (2 \leq j \leq k). $$
So on the span of the chain, the matrix of $T$ has $\lambda$ on the diagonal and ones directly above it. These matrices are the pieces of the Jordan form.

::: definition def:jor-block (Jordan block)
Let $\lambda$ be in $F$ and $k \geq 1$. The **Jordan block** $J_k(\lambda)$ is the $k \times k$ matrix with $\lambda$ in each diagonal entry, $1$ in each entry $(i, i+1)$, and $0$ elsewhere:
$$ J_k(\lambda) = \begin{bmatrix} \lambda & 1 & & \\ & \lambda & \ddots & \\ & & \ddots & 1 \\ & & & \lambda \end{bmatrix} = \lambda I_k + N_k. $$
Here $N_k = J_k(0)$ is the nilpotent shift, with $N_k e_1 = 0$ and $N_k e_j = e_{j-1}$.
:::

::: lean def:jor-block
:::

For $k = 1$ the block is the $1 \times 1$ matrix $[\lambda]$. The block $J_k(\lambda)$ has the one eigenvalue $\lambda$, its characteristic polynomial and its minimal polynomial are both $(x - \lambda)^k$, and its eigenspace is the line of $e_1$. So a block with $k \geq 2$ is not diagonalizable.

::: definition def:jor-form (Jordan matrix, Jordan form)
A **Jordan matrix** is a block diagonal matrix
$$ J = \begin{bmatrix} J_{k_1}(\lambda_1) & & \\ & \ddots & \\ & & J_{k_s}(\lambda_s) \end{bmatrix} = J_{k_1}(\lambda_1) \oplus \cdots \oplus J_{k_s}(\lambda_s), $$
in which the $\lambda_i$ need not be distinct. A **Jordan form** of an operator $T$ is a Jordan matrix that is the matrix of $T$ in some basis of $V$. Such a basis is a Jordan basis for $T$. A Jordan form of a square matrix $A$ is a Jordan matrix similar to $A$.
:::

::: lean def:jor-form
:::

@fig:jor-block-shape shows the pattern. The only entries off the diagonal are ones directly above it, and they stop at each border between two blocks.

::: figure fig:jor-block-shape {fig=a2-jor-block-shape width=0.65}
The Jordan matrix $J_3(2) \oplus J_1(2) \oplus J_2(-1) \oplus J_1(-1)$. The diagonal holds the eigenvalues. Each shaded square is one block, and inside a block the entries directly above the diagonal are $1$. All the other entries are $0$.
:::

::: theorem thm:jor-existence (Existence of the Jordan form)
Let $T$ be an operator on a finite-dimensional space $V \neq \{0\}$ over $F$, and let $\chi_T$ split over $F$. Then $T$ has a Jordan form. In each Jordan form of $T$:

1. the diagonal entries are the eigenvalues of $T$, and each $\lambda$ appears as often as its algebraic multiplicity;
2. the number of blocks with eigenvalue $\lambda$ is the geometric multiplicity of $\lambda$;
3. the size of the largest block with eigenvalue $\lambda$ is the exponent of $x - \lambda$ in $m_T$.
:::

::: proof
By @thm:jor-decomposition, $V = G_{\lambda_1} \oplus \dots \oplus G_{\lambda_k}$, and each $G_{\lambda_i}$ is invariant. On $G_{\lambda_i}$ the operator $N_i = T - \lambda_i$ is nilpotent (@prop:jor-generalized-invariant), so $G_{\lambda_i}$ has a chain basis for $N_i$ (@thm:jor-nilpotent-structure). In this basis, the matrix of $N_i$ is a direct sum of shifts $N_{k}$, so the matrix of $T|_{G_{\lambda_i}} = \lambda_i + N_i$ is a direct sum of blocks $J_k(\lambda_i)$. The union of these bases is a basis of $V$, and in it the matrix of $T$ is a Jordan matrix.

Now let $J = J_{k_1}(\mu_1) \oplus \dots \oplus J_{k_s}(\mu_s)$ be any Jordan form of $T$. It is upper triangular, so $\chi_T = \chi_J = \prod_j (x - \mu_j)^{k_j}$, and part 1 follows. For part 2, $J - \lambda I$ is block diagonal, with blocks $J_{k_j}(\mu_j - \lambda)$. A block with $\mu_j \neq \lambda$ is invertible, and a block with $\mu_j = \lambda$ is the shift $N_{k_j}$, whose kernel has dimension $1$. So $\dim \ker (J - \lambda I)$ is the number of blocks with eigenvalue $\lambda$. For part 3, a polynomial $p$ kills $J$ exactly when it kills each block. The minimal polynomial of $J_k(\mu)$ is $(x - \mu)^k$, so $p$ kills $J$ exactly when each $(x - \mu_j)^{k_j}$ divides $p$. The monic $p$ of least degree with this property has, for each $\lambda$, the exponent of the largest block with eigenvalue $\lambda$.
:::

::: lean thm:jor-existence
:::

::: example ex:jor-existence (Two Jordan forms)
For $A$ of @ex:jor-four, the chain basis of @ex:jor-chains is a Jordan basis. With $S = [\, s_1 \mid s_2 \mid s_3 \mid s_4 \,]$, where $s_1 = (1, 0, 1, 2)$, $s_2 = (0, -1, 0, -1)$, $s_3 = e_1$ and $s_4 = e_4$,
$$ S^{-1} A S = J_3(2) \oplus J_1(2) = \begin{bmatrix} 2 & 1 & 0 & 0 \\ 0 & 2 & 1 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 2 \end{bmatrix}. $$
The eigenvalue $2$ has algebraic multiplicity $4$, geometric multiplicity $2$ (two blocks), and exponent $3$ in $m_A$ (the largest block). For $B$ of @ex:jor-three, the chain $(1, 0, 1), e_2$ of $B - 3I$ and the eigenvector $e_3$ give $J_2(3) \oplus J_1(2)$.
:::

The theorem reads $\chi_T$ and $m_T$ off a Jordan form. It also gives the test for diagonalizability of Chapter 5 again: $T$ is diagonalizable exactly when each block has size $1$, that is, when $m_T$ has no repeated root (@thm:minp-diagonalizable). Over $\mathbb{C}$ each characteristic polynomial splits, so we get the form that most books state.

::: corollary cor:jor-complex (Each complex matrix has a Jordan form)
Each square complex matrix $A$ is similar to a Jordan matrix: $A = S J S^{-1}$ for an invertible complex $S$ and a Jordan matrix $J$.
:::

::: lean cor:jor-complex
:::

A Jordan basis is far from unique. In @ex:jor-chains we can replace $e_1$ by $e_1 + e_4$, or by $2 e_1$, and we get another chain of length $3$. The order of the blocks is also free. Section 6.5 proves that the blocks themselves do not change: up to their order, they depend on $T$ only.

::: pitfall pit:jor-ones-position (Ones above or below)
This book puts the ones of $J_k(\lambda)$ above the diagonal. Some books put them below it. The two conventions differ by the reversal of the basis: if $P$ reverses the order of $e_1, \dots, e_k$, then $P^{-1} J_k(\lambda) P$ has the ones below the diagonal. A theorem in one convention holds in the other after this change of basis.
:::

::: check chk:jor-existence
Write a Jordan matrix with $\chi = (x - 1)^3 (x + 2)^2$, $m = (x - 1)^2 (x + 2)$. Is it unique up to the order of the blocks?
:::
