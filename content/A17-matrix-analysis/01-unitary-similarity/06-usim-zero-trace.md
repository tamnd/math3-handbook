---
title: Trace zero
---

The trace is the sum of the diagonal entries, and it does not change under similarity. A unitary similarity can move the diagonal entries far, but it keeps their sum. This section shows how far it can move them: as far as the trace allows. The convexity of the numerical range does the work, and a classical question on commutators has a short answer as a result.

## A zero diagonal

::: proposition prop:usim-zero-diagonal (A constant diagonal) {lean="none: the numerical range of a matrix is not in Mathlib"}
Each $A \in M_n$ is unitarily similar to a matrix whose diagonal entries all equal $(\operatorname{tr} A)/n$. In particular, a matrix with trace $0$ is unitarily similar to a matrix with zero diagonal.
:::

::: proof
Put $\tau = (\operatorname{tr} A)/n$. If $U^*(A - \tau I)U$ has zero diagonal, then $U^*AU = U^*(A - \tau I)U + \tau I$ has the constant diagonal $\tau$. So it is enough to treat a matrix $A$ with trace $0$. We use induction on $n$. For $n = 1$ the matrix is $(0)$.

Let $n \ge 2$ and $\operatorname{tr} A = 0$. The numbers $a_{ii} = \langle e_i, Ae_i \rangle$ lie in $W(A)$, and
$$ 0 = \frac{1}{n} \operatorname{tr} A = \frac{1}{n} \sum_{i=1}^n a_{ii} $$
is a convex combination of them. By @thm:usim-toeplitz-hausdorff, $0 \in W(A)$. So there is a unit vector $x$ with $\langle x, Ax \rangle = 0$. Extend $x$ to an orthonormal basis $x, u_2, \dots, u_n$ (@alg:cip-gram-schmidt), and let $U$ be the unitary matrix with these columns. The $(1,1)$ entry of $U^*AU$ is $\langle x, Ax \rangle = 0$, so
$$ U^*AU = \begin{pmatrix} 0 & b^* \\ c & A' \end{pmatrix} , \qquad A' \in M_{n-1} , $$
and $\operatorname{tr} A' = \operatorname{tr} A - 0 = 0$. By the induction hypothesis there is a unitary $V' \in M_{n-1}$ such that $V'^*A'V'$ has zero diagonal. Let $V = 1 \oplus V'$. Then
$$ V^*U^*AUV = \begin{pmatrix} 0 & b^*V' \\ V'^*c & V'^*A'V' \end{pmatrix} $$
has zero diagonal, and $UV$ is unitary.
:::

The proof is short because the convexity theorem did the hard part. @exr:usim-zero-diagonal-steps gives a second proof that uses only $2 \times 2$ blocks.

## Commutators

The [commutator]{.idx} of $X, Y \in M_n$ is $XY - YX$. Its trace is $0$, since $\operatorname{tr}(XY) = \operatorname{tr}(YX)$. In particular the identity matrix is not a commutator. In quantum mechanics a position $Q$ and a momentum $P$ satisfy $PQ - QP = -i\hbar I$ with a constant $\hbar > 0$, and the trace shows that no pair of matrices can do this. The converse of the trace condition holds as well.

::: theorem thm:usim-commutator (Shoda's theorem) {lean="none: the theorem is not in Mathlib"}
A matrix $A \in M_n$ is a commutator $XY - YX$ of two matrices $X, Y \in M_n$ if and only if $\operatorname{tr} A = 0$. Moreover $X$ can be taken Hermitian.
:::

::: proof
If $A = XY - YX$, then $\operatorname{tr} A = \operatorname{tr}(XY) - \operatorname{tr}(YX) = 0$.

Conversely, let $\operatorname{tr} A = 0$. By @prop:usim-zero-diagonal there is a unitary $U$ such that $B = U^*AU$ has $b_{ii} = 0$ for all $i$. Let $D = \operatorname{diag}(d_1, \dots, d_n)$ with distinct real numbers $d_i$, for example $d_i = i$. Define $Y_0 \in M_n$ by
$$ (Y_0)_{ij} = \frac{b_{ij}}{d_i - d_j} \quad (i \ne j) , \qquad (Y_0)_{ii} = 0 . $$
The $(i,j)$ entry of $DY_0 - Y_0D$ is $d_i(Y_0)_{ij} - (Y_0)_{ij}d_j = (d_i - d_j)(Y_0)_{ij}$. For $i \ne j$ this is $b_{ij}$, and for $i = j$ it is $0 = b_{ii}$. So $B = DY_0 - Y_0D$. Put $X = UDU^*$ and $Y = UY_0U^*$. Then
$$ XY - YX = U(DY_0 - Y_0D)U^* = UBU^* = A , $$
and $X$ is Hermitian, since $D$ is real and diagonal.
:::

The proof needs the zero diagonal: the diagonal entries of $DY_0 - Y_0D$ are always $0$. It needs distinct $d_i$ too, to divide by $d_i - d_j$.

::: example ex:usim-commutator-numbers (A diagonal matrix as a commutator)
Let $A = \operatorname{diag}(1, -1)$. A direct check gives
$$ \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} - \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$
The proof finds another pair. The unit vector $x = \tfrac{1}{\sqrt 2}(1, 1)$ gives $\langle x, Ax \rangle = \tfrac12 - \tfrac12 = 0$. We complete $x$ to the unitary matrix $U$ below, and get $B$:
$$ U = \frac{1}{\sqrt 2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} , \qquad B = U^*AU = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Take $D = \operatorname{diag}(1, 2)$. Then $(Y_0)_{12} = 1/(1 - 2) = -1$ and $(Y_0)_{21} = 1/(2 - 1) = 1$, and
$$ DY_0 - Y_0D = \begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix} - \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = B . $$
Since $U^* = U$, the matrices $X = UDU = \tfrac12 \begin{pmatrix} 3 & -1 \\ -1 & 3 \end{pmatrix}$ and $Y = UY_0U = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ satisfy $XY - YX = A$, and $X$ is Hermitian.
:::

A commutator need not be nilpotent: the matrix $A$ of the example is invertible. But if the commutator $C = XY - YX$ commutes with $X$, then $C$ is nilpotent (@exr:usim-jacobson).

::: check chk:usim-zero-trace
1. Let $N \in M_n$ be nilpotent. Show that $I + N$ is not a commutator.
2. Let $A = \operatorname{diag}(1, 2, -3)$. Find a unit vector $x$ with $\langle x, Ax \rangle = 0$.
3. In the proof of @thm:usim-commutator, why must the numbers $d_1, \dots, d_n$ be distinct?
:::
