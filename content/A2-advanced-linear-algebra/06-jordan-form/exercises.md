---
title: Exercises
---

::: exercise exr:jor-small {level=1}
Find the Jordan form of each matrix over $\mathbb{R}$, and a Jordan basis for the first one.
$$ \begin{bmatrix} 1 & 1 \\ -1 & 3 \end{bmatrix}, \quad \begin{bmatrix} 4 & 0 \\ 0 & 4 \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix}. $$
:::

::: exercise exr:jor-three-by-three {level=1}
Find the Jordan form of each matrix from the ranks of the powers of $A - \lambda I$.
$$ \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}, \quad \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & -3 & 3 \end{bmatrix}. $$
:::

::: exercise exr:jor-chain-basis {level=1}
Let $N = \begin{bmatrix} 0 & 1 & 1 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Find a vector $v$ with $N^2 v \neq 0$, write the chain $N^2 v, Nv, v$, and check that the matrix $S$ with these columns gives $S^{-1} N S = J_3(0)$.
:::

::: exercise exr:jor-rank-data {level=2}
1. A nilpotent $8 \times 8$ matrix has $\operatorname{rank} N = 5$, $\operatorname{rank} N^2 = 2$ and $N^3 = 0$. Find its block sizes and its dot diagram.
2. How many similarity classes of complex $6 \times 6$ matrices have $\chi = (x - 1)^4 (x + 1)^2$?
3. How many of them have $m = (x - 1)^2 (x + 1)$?
:::

::: exercise exr:jor-exp {level=2}
Let $A = \begin{bmatrix} 1 & 1 \\ -1 & 3 \end{bmatrix}$. Write $A = 2I + N$, compute $e^{tA}$ with @thm:jor-exp-block, and solve $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x}(0) = (1, 0)$.
:::

::: exercise exr:jor-similar-pairs {level=2}
1. Are $\begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix}$ and $\begin{bmatrix} 2 & 1 & 1 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ similar?
2. Show that each complex square matrix $A$ is similar to $A^{\mathsf{T}}$. Use the ranks of $(A - \lambda I)^k$, or reverse the order of a Jordan basis in one block.
:::

::: exercise exr:jor-commuting-block {level=2}
Let $J = J_n(\lambda)$. Show that the matrices $B$ with $BJ = JB$ are the polynomials in $J$: the upper triangular matrices that are constant along each diagonal. Start with $BN = NB$ for $N = J - \lambda I$, and compare the entries.
:::

::: exercise exr:jor-power-limit {level=2}
Let $J = J_2(0.9)$. Show that $J^m \to 0$, and that the entry $(1, 2)$ of $J^m$ is $m (0.9)^{m-1}$. Find the largest value of this entry over $m \geq 1$, and the values of $m$ that give it.
:::

::: exercise exr:jor-compute-structure {level=2 compute=true}
Let
$$ A = \begin{bmatrix} 0 & 1 & 4 & 2 & -1 & 3 \\ 11 & -4 & 6 & 0 & -4 & 4 \\ 13 & -7 & -1 & -4 & -2 & -2 \\ -13 & 7 & 2 & 5 & 2 & 2 \\ -3 & 2 & 3 & 2 & 0 & 3 \\ -7 & 4 & -1 & 1 & 2 & 0 \end{bmatrix}. $$

1. Find $\chi_A$ with the function `CharPoly` of `examples/A2/minpoly`, and its rational roots.
2. Use @alg:jor-structure, or the function `Structure` of `examples/A2/jordan`, to find the Jordan form of $A$. Give the rank sequences.
3. Find $m_A$ from the block sizes, and check it with `MinPoly`.
:::

::: exercise exr:jor-lean {level=2 lean=true}
In Lean with Mathlib, let `N3 : Matrix (Fin 3) (Fin 3) ℚ` be the nilpotent block $J_3(0)$, written as `!![0, 1, 0; 0, 0, 1; 0, 0, 0]`. Prove that `N3 ^ 3 = 0 ∧ N3 ^ 2 ≠ 0`. This says that the index of nilpotency of $J_3(0)$ is $3$.
:::

::: exercise exr:jor-resonance {level=2}
Let $A = C_2(0, 1)$, the real Jordan block of @def:jor-real-form with $a = 0$ and $b = 1$. Find the eigenvalues of $A$, and show that the solution of $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x}(0) = e_3$ is not bounded. Compare with @fig:jor-real-blocks.
:::

::: exercise exr:jor-nilpotent-partitions {level=3}
Find the number of similarity classes of nilpotent $6 \times 6$ matrices $N$ with $N^3 = 0$. For each class, give the rank of $N$ and of $N^2$.
:::

::: exercise exr:jor-bounded {level=3}
Let $A$ be a complex square matrix. Show that each solution of $\mathbf{x}' = A\mathbf{x}$ is bounded for $t \geq 0$ exactly when each eigenvalue has $\operatorname{Re} \lambda \leq 0$, and each eigenvalue with $\operatorname{Re} \lambda = 0$ has only blocks of size $1$. State and prove the same result for $\mathbf{u}_{k+1} = A \mathbf{u}_k$.
:::

::: exercise exr:jor-exp-form {level=3}
Show that $e^{J_k(\lambda)}$ is similar to $J_k(e^{\lambda})$. Find the Jordan form of $e^A$ from the Jordan form of $A$.
:::

::: exercise exr:jor-cyclic {level=3}
Let $\chi_T$ split. Show that $m_T = \chi_T$ exactly when each eigenvalue of $T$ has one Jordan block. Show that this is also the case exactly when each eigenspace of $T$ has dimension $1$.
:::

::: exercise exr:jor-square-block {level=3}
1. Show that $J_k(0)^2$ has two Jordan blocks, of sizes $\lceil k/2 \rceil$ and $\lfloor k/2 \rfloor$, for $k \geq 2$. Look at the chain $e_k, N e_k, N^2 e_k, \dots$ and split it into even and odd steps.
2. Show that $J_k(\lambda)^2$ is similar to $J_k(\lambda^2)$ for $\lambda \neq 0$.
:::

::: exercise exr:jor-sqrt-nilpotent {level=4 source=hornjohnson1991}
Show that a nilpotent matrix has a square root exactly when its block sizes, with zeros added as needed, can be put into pairs whose two sizes differ by at most $1$. Use @exr:jor-square-block. Which of $J_2(0)$, $J_2(0) \oplus J_1(0)$ and $J_3(0) \oplus J_1(0)$ have a square root?
:::

::: exercise exr:jor-dispute {level=4 source=brechenmacher2007}
For a square matrix $A$ of size $n$, let $D_j$ be the monic gcd of the $j \times j$ minors of $xI - A$, with $D_0 = 1$.

1. For $A = J_k(\lambda)$, show that $D_k = (x - \lambda)^k$ and $D_j = 1$ for $j < k$.
2. For $A = J_2(\lambda) \oplus J_1(\lambda)$ and $A = \lambda I_3$, find $D_1, D_2, D_3$.
3. Show that similar matrices have the same $D_j$. Then the quotients $D_j / D_{j-1}$, the invariant factors of Weierstrass, give a test for similarity that needs no eigenvalues. Chapter 7 proves that the test is complete.
:::
