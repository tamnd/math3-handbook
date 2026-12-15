---
title: Solutions
---

## Check yourself

::: answer chk:jor-generalized
$A - 5I = E_{12}$ has rank $1$ and $(A - 5I)^2 = 0$. So $r_0 = 3$, $r_1 = 1$ and $r_2 = 0$. The eigenspace is $\ker (A - 5I)$, the plane spanned by $e_1$ and $e_3$. The generalized eigenspace is $\ker (A - 5I)^2 = F^3$.
:::

::: answer chk:jor-decomposition
$\chi_A = (x - 1)^2 (x - 4)$. $(A - I)^2 = \operatorname{diag}(0, 0, 9)$, so $G_1$ is the plane spanned by $e_1$ and $e_2$. $A - 4I$ is invertible on that plane and kills $e_3$, so $G_4$ is the line of $e_3$. Thus $(1, 1, 1) = (1, 1, 0) + (0, 0, 1)$.
:::

::: answer chk:jor-nilpotent
The rank sequence is $6, 3, 1, 0$. By @prop:jor-dot-rows the rows of the dot diagram have $6 - 3 = 3$, $3 - 1 = 2$ and $1 - 0 = 1$ dots. The columns have $3$, $2$ and $1$ dots, so the chains have lengths $3$, $2$ and $1$.
:::

::: answer chk:jor-existence
$J_2(1) \oplus J_1(1) \oplus J_1(-2) \oplus J_1(-2)$. It is unique up to the order of the blocks. For $\lambda = 1$ the sizes add to $3$ and the largest is $2$, so they are $2, 1$. For $\lambda = -2$ the sizes add to $2$ and the largest is $1$, so they are $1, 1$.
:::

::: answer chk:jor-uniqueness
Yes. For both matrices $A - I$ has rank $1$ and $(A - I)^2 = 0$, so both rank sequences are $3, 1, 0$. Both are similar to $J_2(1) \oplus J_1(1)$ by @thm:jor-similarity.
:::

::: answer chk:jor-computing
By @prop:jor-perturbation each eigenvalue has absolute value $(10^{-8})^{1/4} = 10^{-2}$. The change to $N_4$ has size $10^{-8}$, and the eigenvalues move from $0$ by $10^{-2}$, a million times more.
:::

::: answer chk:jor-functions
$J_2(\lambda)^{10} = \begin{bmatrix} \lambda^{10} & 10 \lambda^9 \\ 0 & \lambda^{10} \end{bmatrix}$ and $e^{t J_2(0)} = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$. The system is not stable, because the eigenvalue $0$ does not have a negative real part. The solutions $(x_1(0) + t x_2(0), x_2(0))$ are not bounded when $x_2(0) \neq 0$.
:::

## Exercises

::: solution exr:jor-small
1. $\chi = x^2 - 4x + 4 = (x - 2)^2$ and $A \neq 2I$, so the Jordan form is $J_2(2)$. With $N = A - 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix}$ and $v = e_1$, the chain is $Nv = (-1, -1)$, $v = (1, 0)$. Then $S = \begin{bmatrix} -1 & 1 \\ -1 & 0 \end{bmatrix}$ gives $S^{-1} A S = J_2(2)$.
2. The matrix is $J_1(4) \oplus J_1(4)$ already.
3. $\chi = x^2 - 3x + 2 = (x - 1)(x - 2)$ has distinct roots, so the Jordan form is $\operatorname{diag}(1, 2)$.
:::

::: solution exr:jor-three-by-three
1. $A - 2I = E_{12}$ has rank $1$ and square $0$. The rank sequence $3, 1, 0$ gives $J_2(2) \oplus J_1(2)$.
2. $A - I$ has rank $2$, $(A - I)^2 = E_{13}$ has rank $1$, and $(A - I)^3 = 0$. One block: $J_3(1)$.
3. This is the companion matrix of $x^3 - 3x^2 + 3x - 1 = (x - 1)^3$. The first two rows of $A - I$ are independent, and the third row is $-1$ times the first plus $2$ times the second. So $\operatorname{rank}(A - I) = 2$, and there is one block: $J_3(1)$.
:::

::: solution exr:jor-chain-basis
Take $v = e_3$. Then $Nv = (1, 1, 0)$ and $N^2 v = (1, 0, 0) \neq 0$. With $S = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, $N$ sends the first column to $0$, the second to the first and the third to the second. That is $NS = S J_3(0)$.
:::

::: solution exr:jor-rank-data
1. The rank sequence is $8, 5, 2, 0$. The rows of the dot diagram have $3$, $3$ and $2$ dots, so the columns have $3$, $3$ and $2$ dots: $J_3(0) \oplus J_3(0) \oplus J_2(0)$.
2. A class is a choice of a partition of $4$ for $\lambda = 1$ and a partition of $2$ for $\lambda = -1$. There are $5 \cdot 2 = 10$ classes.
3. The partitions of $4$ with largest part $2$ are $2 + 2$ and $2 + 1 + 1$. The partition of $2$ with largest part $1$ is $1 + 1$. So there are $2$ classes.
:::

::: solution exr:jor-exp
$N = A - 2I = \begin{bmatrix} -1 & 1 \\ -1 & 1 \end{bmatrix}$ has $N^2 = 0$, and $2I$ commutes with $N$. So $e^{tA} = e^{2t}(I + tN) = e^{2t} \begin{bmatrix} 1 - t & t \\ -t & 1 + t \end{bmatrix}$. The solution is the first column: $\mathbf{x}(t) = e^{2t} (1 - t, -t)$.
:::

::: solution exr:jor-similar-pairs
1. No. The first is $J_3(2)$. For the second, $A - 2I$ has rank $1$, so it has two blocks: $J_2(2) \oplus J_1(2)$.
2. $\chi_{A^{\mathsf{T}}} = \chi_A$, and $(A^{\mathsf{T}} - \lambda I)^k = ((A - \lambda I)^k)^{\mathsf{T}}$ has the same rank as $(A - \lambda I)^k$. By @thm:jor-similarity, $A^{\mathsf{T}}$ is similar to $A$. In one block, the reversed basis $e_k, \dots, e_1$ turns $J_k(\lambda)$ into $J_k(\lambda)^{\mathsf{T}}$.
:::

::: solution exr:jor-commuting-block
$BJ = JB$ exactly when $BN = NB$. Since $N e_j = e_{j-1}$, the entry $(i, j)$ of $NB$ is $b_{i+1, j}$, and that of $BN$ is $b_{i, j-1}$, with $b_{n+1, j} = 0$ and $b_{i, 0} = 0$. So $b_{i+1, j} = b_{i, j-1}$: $B$ is constant along each diagonal. For $j = 1$ this gives $b_{i+1, 1} = 0$, so the diagonals below the main diagonal are $0$. Then $B = c_0 I + c_1 N + \dots + c_{n-1} N^{n-1}$, a polynomial in $N = J - \lambda I$ and so in $J$. Each polynomial in $J$ commutes with $J$.
:::

::: solution exr:jor-power-limit
By @prop:jor-power, $J^m = \begin{bmatrix} 0.9^m & m (0.9)^{m-1} \\ 0 & 0.9^m \end{bmatrix}$, and $m (0.9)^{m-1} \to 0$, so $J^m \to 0$. Let $a_m = m (0.9)^{m-1}$. Then $a_{m+1} / a_m = 0.9 (m + 1)/m$, which is at least $1$ exactly when $m \leq 9$. So $a_m$ grows up to $m = 9$, $a_{10} = a_9$, and then $a_m$ falls. The largest value is $a_9 = a_{10} = 9 (0.9)^8 \approx 3.87$.
:::

::: solution exr:jor-compute-structure
1. $\chi_A = x^6 - 6x^4 + 4x^3 + 9x^2 - 12x + 4 = (x - 1)^4 (x + 2)^2$. The rational roots are $1$ and $-2$.
2. For $\lambda = 1$ the rank sequence is $6, 4, 3, 2, 2$, so there are $2$ blocks, $1$ of size at least $2$, and $1$ of size at least $3$: sizes $3, 1$. For $\lambda = -2$ it is $6, 5, 4, 4$: one block of size $2$. The Jordan form is $J_3(1) \oplus J_1(1) \oplus J_2(-2)$.
3. $m_A = (x - 1)^3 (x + 2)^2 = x^5 + x^4 - 5x^3 - x^2 + 8x - 4$.
:::

::: solution exr:jor-lean
Prove the two parts separately. For $N^3 = 0$, compare the matrices entry by entry. For $N^2 \neq 0$, assume $N^2 = 0$ and read the entry $(0, 2)$, which is $1$:

```lean
open Matrix

def N3 : Matrix (Fin 3) (Fin 3) ℚ := !![0, 1, 0; 0, 0, 1; 0, 0, 0]

example : N3 ^ 3 = 0 ∧ N3 ^ 2 ≠ 0 := by
  refine ⟨?_, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [N3, pow_succ, Matrix.mul_apply, Fin.sum_univ_three]
  · intro h
    have := congrFun (congrFun h 0) 2
    simp [N3, pow_succ, Matrix.mul_apply, Fin.sum_univ_three] at this
```

Lean counts the rows and columns from $0$, so the entry $(0, 2)$ is the entry $(1, 3)$ of the book.
:::

::: solution exr:jor-resonance
By @thm:jor-real, $C_2(0, 1)$ has the eigenvalues $i$ and $-i$, each with one Jordan block of size $2$. Write $\mathbf{x} = (\mathbf{u}, \mathbf{w})$ with $\mathbf{u}, \mathbf{w}$ in $\mathbb{R}^2$, and let $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. The system is $\mathbf{w}' = R \mathbf{w}$ and $\mathbf{u}' = R\mathbf{u} + \mathbf{w}$. With $\mathbf{w}(0) = e_1$ and $\mathbf{u}(0) = 0$, the solution is $\mathbf{w}(t) = (\cos t, \sin t)$ and $\mathbf{u}(t) = t (\cos t, \sin t)$. So $|\mathbf{u}(t)| = t$, which is not bounded. In @fig:jor-real-blocks the factor $e^{at}$ with $a < 0$ stops this growth. With $a = 0$ the spiral grows without end.
:::

::: hint exr:jor-nilpotent-partitions
The classes are the partitions of $6$ with parts at most $3$, by @cor:jor-nilpotent-classes. There are $7$. For sizes $k_i$, $\operatorname{rank} N = 6 - (\text{number of blocks})$ and $\operatorname{rank} N^2 = \sum_i \max(k_i - 2, 0)$. The pairs are: $3 + 3$: $(4, 2)$. $3 + 2 + 1$: $(3, 1)$. $3 + 1 + 1 + 1$: $(2, 1)$. $2 + 2 + 2$: $(3, 0)$. $2 + 2 + 1 + 1$: $(2, 0)$. $2 + 1 + 1 + 1 + 1$: $(1, 0)$. $1 + \dots + 1$: $(0, 0)$.
:::

::: hint exr:jor-bounded
Write $A = SJS^{-1}$. Then $e^{tA} = S e^{tJ} S^{-1}$, and each solution is bounded exactly when $e^{tA}$ is bounded. By @thm:jor-exp-block the entries of $e^{t J_k(\lambda)}$ are $t^j e^{\lambda t} / j!$ for $j < k$. Each is bounded for $t \geq 0$ exactly when $\operatorname{Re} \lambda < 0$, or $\operatorname{Re} \lambda = 0$ and $k = 1$. For the iteration, use @prop:jor-power: the condition is $|\lambda| \leq 1$, with blocks of size $1$ when $|\lambda| = 1$.
:::

::: hint exr:jor-exp-form
$e^{J_k(\lambda)} = e^{\lambda} e^{N}$, and $e^N - I = N U$ with $U = I + N/2! + N^2/3! + \dots$ invertible and commuting with $N$. So $(e^N - I)^j$ has the same rank $k - j$ as $N^j$, and $e^{J_k(\lambda)} - e^{\lambda} I$ has the rank sequence of one block. For $A = S J S^{-1}$, $e^A = S e^J S^{-1}$ is similar to the sum of the blocks $J_{k_i}(e^{\lambda_i})$. Two eigenvalues of $A$ can have the same exponential, and then their blocks belong to one eigenvalue of $e^A$.
:::

::: hint exr:jor-cyclic
By @thm:jor-existence, the exponent of $x - \lambda$ in $m_T$ is the largest block for $\lambda$, and in $\chi_T$ it is the sum of the block sizes for $\lambda$. They are equal exactly when there is one block. The number of blocks for $\lambda$ is $\dim \ker(T - \lambda)$.
:::

::: hint exr:jor-square-block
1. $N^2 e_j = e_{j-2}$. The vectors $e_1, e_3, e_5, \dots$ form one chain for $N^2$, and $e_2, e_4, \dots$ form another. They have $\lceil k/2 \rceil$ and $\lfloor k/2 \rfloor$ vectors. 2. $J^2 - \lambda^2 I = N (2\lambda I + N)$, and $2\lambda I + N$ is invertible and commutes with $N$. So the rank sequence of $J^2 - \lambda^2 I$ is the rank sequence of $N$.
:::

::: hint exr:jor-sqrt-nilpotent
If $B^2 = N$ with $N$ nilpotent, then $B$ is nilpotent. Let $B$ have block sizes $k_i$. By @exr:jor-square-block, $B^2$ has the blocks $\lceil k_i/2 \rceil$ and $\lfloor k_i/2 \rfloor$, a pair that differs by at most $1$. Conversely, a pair of sizes $a$ and $a$ or $a + 1$ and $a$ is the square of $J_{2a}(0)$ or $J_{2a+1}(0)$. $J_2(0)$ has no square root. $J_2(0) \oplus J_1(0)$ is the square of $J_3(0)$. $J_3(0) \oplus J_1(0)$ has no square root. Horn and Johnson give this criterion and more [@hornjohnson1991, Section 6.4].
:::

::: hint exr:jor-dispute
1. $xI - J_k(\lambda)$ is upper triangular with determinant $(x - \lambda)^k$. Delete the first column and the last row: the minor is triangular with $-1$ on its diagonal, so $D_{k-1} = 1$, and $D_j$ divides $D_{j+1}$. 2. For $J_2(\lambda) \oplus J_1(\lambda)$: $D_1 = 1$, $D_2 = x - \lambda$, $D_3 = (x - \lambda)^3$. For $\lambda I_3$: $D_j = (x - \lambda)^j$. 3. The minors of $P M Q$ are sums of products of minors of $P$, $M$ and $Q$ (the Cauchy-Binet formula). So $D_j(M)$ divides $D_j(PMQ)$, and the converse holds with $P^{-1}$ and $Q^{-1}$. This test was the root of the dispute of 1874 between Jordan and Kronecker [@brechenmacher2007].
:::
